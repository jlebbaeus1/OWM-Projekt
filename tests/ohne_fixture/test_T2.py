import os
import requests
from dotenv import load_dotenv


load_dotenv()
API_KEY = os.getenv("API_KEY")

URL = "https://api.openweathermap.org/data/2.5/weather"


def test_stadtname_ist_berlin():
    antwort = requests.get(
        URL, params={"q": "Berlin", "appid": API_KEY, "units": "metric"}
    )
    daten = antwort.json()
    assert daten["name"] == "Berlin"
