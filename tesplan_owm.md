# Projekt: OWM testen mit Pytest

## Aufgabe
1. Plan erstellen
2. URL, statisch, "Freifall"
3. was testen?
   - Strukur
   - Readme
   - Markdown
   - Credentials
   - Logging
   - OWM Test schreiben
4. eigenes neues Github Repo für sich selbst erstellen, danach das Projekt pushen, jede Stunde (auch als Projekt für Bewerbung nützlich)


### Testplan

**Testobjekt:** OpenWeatherMap-API, aktuelles Wetter
**Ziel:** Prüfen, ob die API bei gültigen Anfragen korrekte Daten liefert und bei ungültigen Anfragen sinnvolle Fehlermeldungen zurückgibt.
**Scope:** API-Key, Stadtsuche, Einheiten
**Werkzeuge**: Python, VS Code, pytest
**Testfälle**: siehe Tabelle
**Risiken:** API-Key ungültig, Limit für Anfragen erreicht, Plausibilitätsbereich erkennt falsche Einheit nicht in jedem Fall

**Testfälle:**

| Nr.  	| Klasse  	| Testfall                                                              	| Expected Result                                                   	|
|------	|---------	|-----------------------------------------------------------------------	|-------------------------------------------------------------------	|
| T1   	| positiv 	| Gültige Stadt (Berlin) abfragen                                       	| Statuscode 200                                                    	|
| T2   	| positiv 	| Antwort enthält den Stadnamen                                         	| name == "Berlin"                                                  	|
| T3   	| positiv 	| Antwort enthält wichtige Felder                                       	| main, weather, wind sind vorhanden                                	|
| T4   	| negativ 	| Unbekannte Stadt (z.B. "Xyzdkfsljdf)                                  	| Statuscode 404                                                    	|
| T5   	| negativ 	| Falscher API-Key                                                      	| Statuscode 401                                                    	|
| T6 a+b  	| negativ 	| Ohne Stadtnamen abfragen                                              	| Statuscode 400                                                    	|
| T7   	| positiv 	| Einheiten sind metrisch mit Temperatur in<br>einem plausiblen Bereich 	| units=metric<br>Temperatur zwischen -50 und 50 Grad               	|
| T8   	| positiv 	| Datentypen überprüfen                                                 	| name ist ein Text ("str"), <br>main["temp"] ist eine Zahl ("int") 	|

