# OpenWeatherMap API-Tests mit pytest

Automatisierte Tests für den Endpunkt **Current Weather** der [OpenWeatherMap-API](https://openweathermap.org/api), geschrieben mit Python und pytest. Das Projekt ist im Rahmen meiner Weiterbildung zur Softwaretesterin entstanden.

Die Aufgabenstellung, den Testumfang und alle Testfälle im Detail findest du im [Testplan](testplan_owm.md).

## Testfälle im Überblick

| Nr. | Testfall | Erwartetes Ergebnis | Art |
|---|---|---|---|
| T1 | Gültige Stadt (Berlin) abfragen | Statuscode 200 | Positivtest |
| T2 | Stadtname in der Antwort prüfen | `name` ist „Berlin“ | Positivtest |
| T3 | Wichtige Felder vorhanden | `main`, `weather`, `wind` existieren | Positivtest |
| T4 | Unbekannte Stadt abfragen | Statuscode 404 | Negativtest |
| T5 | Ungültiger API-Key | Statuscode 401 | Negativtest |
| T6a | Parameter `q` fehlt | Statuscode 400 | Negativtest |
| T6b | Parameter `q` ist leer | Statuscode 400 | Negativtest |
| T7 | Temperatur plausibel (`units=metric`) | zwischen -50 und 50 °C | Positivtest |
| T8 | Datentypen korrekt | `name` ist Text, `temp` ist Zahl, `weather` ist Liste | Positivtest |

## Projektstruktur

```
├── src/
│   └── owm.py              # Funktion hole_wetter() für die API-Anfrage
├── tests/
│   ├── conftest.py         # Fixture wetterdaten_berlin
│   ├── ohne_fixture/       # erste Version der Tests
│   └── mit_fixture/        # überarbeitete Version mit Fixture
├── .env.example            # Vorlage für den API-Key
├── pytest.ini
├── requirements.txt
└── testplan_owm.md
```

## Installation

1. Repository klonen und in den Projektordner wechseln.
2. Virtuelle Umgebung anlegen und aktivieren (Windows/PowerShell):
   ```
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```
3. Abhängigkeiten installieren:
   ```
   pip install -r requirements.txt
   ```
4. Einen kostenlosen API-Key auf [openweathermap.org](https://openweathermap.org) erstellen, die Datei `.env.example` in `.env` umbenennen und den Key dort eintragen.

## Tests ausführen

Alle Tests:
```
python -m pytest -v
```

Testbericht als HTML (`report.html`):
```
python -m pytest --html=report.html --self-contained-html
```

Coverage-Bericht als HTML (Ordner `htmlcov`, Startseite `index.html`):
```
python -m pytest --cov=src --cov-report=html
```

## Erkenntnisse

- **Einheiten:** Ohne `units=metric` liefert die API Kelvin. Ein Tippfehler im Parameter wird von der API stillschweigend ignoriert – T7 hat genau diesen Fehler aufgedeckt.
- **Grenzen der Plausibilitätsprüfung:** T7 erkennt Fahrenheit nicht in jedem Fall, da z. B. 39 °F ebenfalls im Bereich -50 bis 50 liegen.
- **Coverage richtig lesen:** 100 % sind nur aussagekräftig, wenn tatsächlich Code gemessen wird. Deshalb liegt die API-Anfrage in `src/owm.py` und wird von den Tests aufgerufen.

## Verwendete Tools

Python · pytest · requests · python-dotenv · pytest-cov · pytest-html
