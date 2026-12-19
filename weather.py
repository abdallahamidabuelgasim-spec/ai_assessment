import requests
import speech_to_text


def weather(query: str = "patna") -> str:
    # 1. Geocode the city name
    geo = requests.get(
        "https://geocoding-api.open-meteo.com/v1/search",
        params={"name": query, "count": 1},
        timeout=10,
    ).json()

    results = geo.get("results") or []
    if not results:
        return f"Could not find location '{query}'."

    loc = results[0]
    lat, lon = loc["latitude"], loc["longitude"]

    # 2. Fetch current weather
    wx = requests.get(
        "https://api.open-meteo.com/v1/forecast",
        params={
            "latitude": lat,
            "longitude": lon,
            "current": "temperature_2m,weather_code",
        },
        timeout=10,
    ).json()

    current = wx.get("current") or {}
    temp = current.get("temperature_2m")
    code = current.get("weather_code")
    if temp is None:
        return f"Weather data unavailable for {loc.get('name', query)}."

    return f"{temp} °C (code {code})"