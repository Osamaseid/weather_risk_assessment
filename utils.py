import requests
from config import API_KEY, BASE_URL


def fetch_weather(lat, lon):
    if not isinstance(lat, (int, float)) or not isinstance(lon, (int, float)):
        print(f"  [ERROR] Invalid coordinates: lat={lat}, lon={lon}")
        return None
    try:
        response = requests.get(
            BASE_URL,
            params={"lat": lat, "lon": lon, "appid": API_KEY, "units": "imperial"},
            timeout=10
        )
        response.raise_for_status()
        return response.json()
    except requests.exceptions.Timeout:
        print("  [ERROR] Request timed out.")
        return None
    except requests.exceptions.RequestException as e:
        print(f"  [ERROR] API Error: {e}")
        return None


def assess_weather(data):
    """
    Evaluates the next 24 hours (8 x 3-hour slots) and returns:
      - status : CLEAR | CAUTION | CANCEL | ERROR
      - details: dict with peak values for rain probability, wind, and cloud cover
    """
    if not data:
        return "ERROR", {}

    forecasts = data.get("list", [])[:8]
    if not forecasts:
        return "ERROR", {}

    peak = {"pop": 0.0, "wind": 0.0, "clouds": 0}
    for entry in forecasts:
        peak["pop"]    = max(peak["pop"],    entry.get("pop", 0) * 100)
        peak["wind"]   = max(peak["wind"],   entry.get("wind", {}).get("speed", 0))
        peak["clouds"] = max(peak["clouds"], entry.get("clouds", {}).get("all", 0))

    if peak["pop"] > 30 or peak["wind"] > 15:
        status = "CANCEL"
    elif peak["clouds"] > 70:
        status = "CAUTION"
    else:
        status = "CLEAR"

    return status, peak
