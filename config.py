import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENWEATHER_API_KEY")
if not API_KEY:
    raise EnvironmentError("OPENWEATHER_API_KEY is not set. Add it to your .env file.")

BASE_URL = "https://api.openweathermap.org/data/2.5/forecast"
