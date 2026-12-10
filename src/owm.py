import os
import requests
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("API_KEY")
URL = "https://api.openweathermap.org/data/2.5/weather"


def hole_wetter(stadt, api_key=API_KEY, einheit="metric"):
    params = {"q": stadt, "appid": api_key, "units": einheit}
    return requests.get(URL, params=params)
