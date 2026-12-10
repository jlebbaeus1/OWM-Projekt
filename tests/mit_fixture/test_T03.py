def test_wichtige_felder_vorhanden(wetterdaten_berlin):

    vorhandene_felder = ["main", "weather", "wind"]

    for feld in vorhandene_felder:
        assert feld in wetterdaten_berlin
