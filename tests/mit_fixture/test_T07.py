def test_temperatur_mit_plausiblem_bereich(wetterdaten_berlin):

    temperatur = wetterdaten_berlin["main"]["temp"]

    assert -50 <= temperatur <= 50
