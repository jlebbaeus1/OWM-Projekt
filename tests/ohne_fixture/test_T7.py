import os
import requests
from dotenv import load_dotenv


load_dotenv()
API_KEY = os.getenv("API_KEY")

URL = "https://api.openweathermap.org/data/2.5/weather"


def test_temperatur_mit_plausiblem_bereich():
    antwort = requests.get(
        URL, params={"q": "Berlin", "appid": API_KEY, "units": "metric"}
    )
    daten = antwort.json()

    temperatur = daten["main"]["temp"]

    assert -50 <= temperatur <= 50
