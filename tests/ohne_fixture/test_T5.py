import os
import requests
from dotenv import load_dotenv


load_dotenv()
API_KEY = os.getenv("API_KEY")

URL = "https://api.openweathermap.org/data/2.5/weather"


def test_falscher_api_key_liefert_401():
    antwort = requests.get(
        URL, params={"q": "Berlin", "appid": "falscher_key_123", "units": "metric"}
    )
    assert antwort.status_code == 401
