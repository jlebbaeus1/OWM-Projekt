from src.owm import hole_wetter


def test_ungueltige_stadt_liefert_404():

    antwort = hole_wetter("Xyzabcd")

    assert antwort.status_code == 404
