
import requests
import time
from datetime import datetime, timezone

OPEN_METEO_URL = "https://api.open-meteo.com/v1/forecast"


def get_weather_for_checkpoints(checkpoints):
    if not checkpoints:
        return []

    latitudes = []
    longitudes = []

    for checkpoint in checkpoints:
        latitudes.append(str(checkpoint["latitude"]))
        longitudes.append(str(checkpoint["longitude"]))

    params = {
        "latitude": ",".join(latitudes),
        "longitude": ",".join(longitudes),
        "hourly": "temperature_2m,wind_speed_10m,rain,snowfall,weather_code",
        "wind_speed_unit": "mph",
        "precipitation_unit": "inch",
        "timezone": "UTC",
        "forecast_days": 16
    }

    response = None

    for attempt in range(3):
        try:
            response = requests.get(
                OPEN_METEO_URL,
                params=params,
                timeout=60
            )
            response.raise_for_status()
            break

        except requests.RequestException:
            if attempt == 2:
                raise

            time.sleep(5 * (attempt + 1))

    data = response.json()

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
            datetime.fromisoformat(t.replace("Z", "+00:00")).replace(
                tzinfo=timezone.utc
            )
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
