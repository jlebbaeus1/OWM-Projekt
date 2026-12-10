def test_datentypen_sind_korrekt(wetterdaten_berlin):

    temperatur = wetterdaten_berlin["main"]["temp"]

    assert isinstance(wetterdaten_berlin["name"], str)
    assert isinstance(temperatur, (int, float))
    assert isinstance(wetterdaten_berlin["weather"], list)
