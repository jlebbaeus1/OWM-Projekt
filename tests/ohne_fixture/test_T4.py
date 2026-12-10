import os
import requests
from dotenv import load_dotenv


load_dotenv()
API_KEY = os.getenv("API_KEY")

URL = "https://api.openweathermap.org/data/2.5/weather"


def test_ungueltige_stadt_liefert_404():
    antwort = requests.get(
        URL, params={"q": "Xyzabcd", "appid": API_KEY, "units": "metric"}
    )
    assert antwort.status_code == 404
