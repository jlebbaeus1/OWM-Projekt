import os
import requests
from dotenv import load_dotenv


load_dotenv()
API_KEY = os.getenv("API_KEY")

URL = "https://api.openweathermap.org/data/2.5/weather"


def test_wichtige_felder_vorhanden():
    antwort = requests.get(
        URL, params={"q": "Berlin", "appid": API_KEY, "units": "metric"}
    )
    daten = antwort.json()

    vorhandene_felder = ["main", "weather", "wind"]

    for feld in vorhandene_felder:
        assert feld in daten
