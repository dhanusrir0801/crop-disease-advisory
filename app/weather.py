"""Weather from Open-Meteo (free, no API key) + simple farming rules."""
import json
import urllib.parse
import urllib.request

GEO_URL = "https://geocoding-api.open-meteo.com/v1/search"
FORECAST_URL = "https://api.open-meteo.com/v1/forecast"


def _get(url, params):
    with urllib.request.urlopen(url + "?" + urllib.parse.urlencode(params), timeout=8) as r:
        return json.load(r)


def get_weather(place):
    """Return weather for a place name, or None if the place is not found."""
    geo = _get(GEO_URL, {"name": place, "count": 1, "countryCode": "IN"})
    if not geo.get("results"):
        return None
    found = geo["results"][0]
    data = _get(FORECAST_URL, {
        "latitude": found["latitude"], "longitude": found["longitude"],
        "current": "temperature_2m,relative_humidity_2m,precipitation",
        "daily": "temperature_2m_max,temperature_2m_min,precipitation_sum,precipitation_probability_max",
        "timezone": "Asia/Kolkata", "forecast_days": 5,
    })
    d = data["daily"]
    days = [{"date": d["time"][i], "tmax": d["temperature_2m_max"][i], "tmin": d["temperature_2m_min"][i],
             "rain": d["precipitation_sum"][i] or 0, "prob": d["precipitation_probability_max"][i] or 0}
            for i in range(len(d["time"]))]
    name = ", ".join(x for x in (found["name"], found.get("admin1")) if x)
    return {"place": name, "current": data["current"], "days": days}


def advice(w):
    """Return (alerts, tips) for tomato. These are simple rules, not official warnings."""
    alerts, tips = [], []
    days, now = w["days"], w["current"]
    next2 = days[:2]
    if any(x["prob"] >= 80 or x["rain"] >= 30 for x in days):
        alerts.append("Heavy rain is possible in the next 5 days.")
    if any(x["tmax"] >= 38 for x in days):
        alerts.append("Very hot weather (38 °C or more) is expected.")
    if any(x["prob"] >= 60 or x["rain"] >= 10 for x in next2):
        tips.append("Rain is likely in the next 2 days. Delay irrigation and spraying, and check that water drains out of the field.")
    if now["relative_humidity_2m"] >= 85:
        tips.append("Humidity is high. Fungal diseases such as late blight and leaf mold spread easily in humid, cool weather. Check your leaves every day.")
    if any(x["tmax"] >= 35 for x in days):
        tips.append("Hot days ahead. Irrigate early morning or evening, and watch for spider mites on the underside of leaves.")
    if sum(x["rain"] for x in days) < 1 and max(x["tmax"] for x in days) >= 30:
        tips.append("No rain is expected for 5 days. Check soil moisture and irrigate if the top soil is dry.")
    if not tips:
        tips.append("Weather looks normal. Continue regular crop care and field checks.")
    return alerts, tips
