import os
import requests
from dotenv import load_dotenv


load_dotenv()
API_KEY = os.getenv("API_KEY")

URL = "https://api.openweathermap.org/data/2.5/weather"


def test_ohne_stadtnamen_abfragen_liefert_400():
    antwort = requests.get(URL, params={"q": "", "appid": API_KEY, "units": "metric"})
    assert antwort.status_code == 400
