def test_stadtname_ist_berlin(wetterdaten_berlin):
    assert wetterdaten_berlin["name"] == "Berlin"
