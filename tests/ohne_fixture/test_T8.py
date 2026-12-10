import os
import requests
from dotenv import load_dotenv


load_dotenv()
API_KEY = os.getenv("API_KEY")

URL = "https://api.openweathermap.org/data/2.5/weather"


def test_datentypen_sind_korrekt():
    antwort = requests.get(
        URL, params={"q": "Berlin", "appid": API_KEY, "units": "metric"}
    )
    daten = antwort.json()

    temperatur = daten["main"]["temp"]

    assert isinstance(daten["name"], str)
    assert isinstance(temperatur, (int, float))
    assert isinstance(daten["weather"], list)
