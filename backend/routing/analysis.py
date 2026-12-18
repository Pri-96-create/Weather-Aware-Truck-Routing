
from routing.checkpoints import generate_checkpoints
from weather.services import get_weather_for_checkpoints
from risk_engine.services import calculate_checkpoint_risk

def analyze_route_weather(
    route,
    departure_time,
    load_weight_lb,
    interval_miles=25
):
    geometry = route.get("geometry", {})
    coordinates = geometry.get("coordinates", [])

    route_distance_km = route.get("distance_km", 0)
    duration_minutes = route.get("duration_minutes", 0)

    checkpoints = generate_checkpoints(
        coordinates=coordinates,
        route_distance_km=route_distance_km,
        duration_minutes=duration_minutes,
        departure_time=departure_time,
        interval_miles=interval_miles
    )

    try:
        weather_results = get_weather_for_checkpoints(checkpoints)
        weather_errors = [None] * len(checkpoints)

    except Exception as error:
        weather_results = [None] * len(checkpoints)
        weather_errors = [str(error)] * len(checkpoints)

    for checkpoint, weather, error in zip(
        checkpoints, weather_results, weather_errors
    ):
        checkpoint["weather"] = weather
        checkpoint["weather_error"] = error

        checkpoint["risk"] = calculate_checkpoint_risk(
            weather=weather,
            load_weight_lb=load_weight_lb
        )

    return {
        "route_id": route.get("route_id"),
        "distance_km": route_distance_km,
        "duration_minutes": duration_minutes,
        "geometry": geometry,
        "checkpoint_count": len(checkpoints),
        "checkpoints": checkpoints
    }