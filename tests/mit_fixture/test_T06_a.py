from src.owm import hole_wetter


def test_ohne_stadtnamen_abfragen_liefert_400():

    antwort = hole_wetter(None)

    assert antwort.status_code == 400
