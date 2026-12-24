"""Smoke tests for the three Streamlit workflows. Run with python test_app.py."""
from pathlib import Path

from streamlit.testing.v1 import AppTest


def test_app():
    app = AppTest.from_file(str(Path(__file__).with_name("app.py")), default_timeout=60).run()
    assert not app.exception, app.exception.values
    app.switch_page("pages/Recherche.py").run()
    app.selectbox[0].select("Attaquant")
    app.button[0].click().run()
    assert not app.exception, app.exception.values
    players = app.dataframe[0].value
    assert len(players) and players.eur_value.between(0, 20, inclusive="right").all()
    assert players.potential.is_monotonic_decreasing
    app.number_input[0].set_value(0.0)
    app.button[0].click().run()
    assert app.warning and not app.dataframe

    app.switch_page("pages/Similaires.py").run()
    app.button[0].click().run()
    assert not app.exception, app.exception.values
    top = app.dataframe[0].value.iloc[0]
    assert top["name"] == "K. Volland" and top.eur_value == 19
    app.number_input[0].set_value(0.0)
    app.button[0].click().run()
    assert app.info and not app.dataframe

    app.switch_page("pages/Evaluation.py").run()
    app.button[0].click().run()
    assert not app.exception, app.exception.values
    assert any("Attaquant" in h.proto.body and "38,29 M€" in h.proto.body for h in app.get("html"))
    next(s for s in app.slider if s.label == "Potentiel").set_value(80)
    app.button[0].click().run()
    assert app.error and not app.exception


if __name__ == "__main__":
    test_app()
    print("OK: Recherche, Similaires, Evaluation")
