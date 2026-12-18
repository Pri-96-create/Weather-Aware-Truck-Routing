
import hashlib
import json
from datetime import datetime, timezone

import requests
from django.core.cache import cache

OPEN_METEO_URL = "https://api.open-meteo.com/v1/forecast"


def get_weather_for_checkpoints(checkpoints):
    if not checkpoints:
        return []

    latitudes = ",".join(
        str(checkpoint["latitude"]) for checkpoint in checkpoints
    )
    longitudes = ",".join(
        str(checkpoint["longitude"]) for checkpoint in checkpoints
    )

    params = {
        "latitude": latitudes,
        "longitude": longitudes,
        "hourly": "temperature_2m,wind_speed_10m,rain,snowfall,weather_code",
        "wind_speed_unit": "mph",
        "precipitation_unit": "inch",
        "timezone": "UTC",
        "forecast_days": 16
    }

    cache_data = {
        "latitude": latitudes,
        "longitude": longitudes,
        "params": params
    }

    cache_hash = hashlib.sha256(
        json.dumps(cache_data, sort_keys=True).encode()
    ).hexdigest()

    cache_key = f"open_meteo:{cache_hash}"

    data = cache.get(cache_key)

    if data is None:
        try:
            response = requests.get(
                OPEN_METEO_URL,
                params=params,
                timeout=(5, 15)
            )
            response.raise_for_status()
            data = response.json()

            # Cache successful weather response for 30 minutes
            cache.set(cache_key, data, timeout=1800)

        except requests.RequestException as error:
            raise Exception(f"Weather service unavailable: {error}")

    if isinstance(data, dict):
        data = [data]

    if len(data) != len(checkpoints):
        raise ValueError("Weather data count does not match checkpoints.")

    results = []

    for checkpoint, location_data in zip(checkpoints, data):
        target_time = datetime.fromisoformat(
            checkpoint["estimated_arrival"].replace("Z", "+00:00")
        )

        if target_time.tzinfo is None:
            target_time = target_time.replace(tzinfo=timezone.utc)

        target_time = target_time.astimezone(timezone.utc)

        hourly = location_data.get("hourly", {})
        times = hourly.get("time", [])

        if not times:
            raise ValueError("Weather forecast unavailable.")

        forecast_times = [
            datetime.fromisoformat(t).replace(tzinfo=timezone.utc)
            for t in times
        ]

        target_hour = target_time.replace(
            minute=0, second=0, microsecond=0
        )

        closest_index = min(
            range(len(forecast_times)),
            key=lambda i: abs(forecast_times[i] - target_hour)
        )

        def get_value(key):
            values = hourly.get(key, [])
            return (
                values[closest_index]
                if closest_index < len(values)
                else None
            )

        snow_cm = get_value("snowfall")

        results.append({
            "forecast_time": times[closest_index],
            "temperature_c": get_value("temperature_2m"),
            "wind_mph": get_value("wind_speed_10m"),
            "rain_inches_per_hour": get_value("rain"),
            "snow_inches_per_hour": (
                round(snow_cm / 2.54, 3)
                if snow_cm is not None else None
            ),
            "weather_code": get_value("weather_code")
        })

    return results
