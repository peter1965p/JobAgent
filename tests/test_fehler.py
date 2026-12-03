import json

from jobsuche import config
from jobsuche.fehler import json_meldung


def test_json_meldung_ohne_inhalt(tmp_path, monkeypatch):
    monkeypatch.setattr(config, "DATEN", tmp_path)
    for roh, art in (("", "leere Antwort"), ("<html>geheim</html>", "Webseite"), ("geheim", "unlesbaren Text")):
        try:
            json.loads(roh)
        except json.JSONDecodeError as fehler:
            meldung = json_meldung(fehler)
        assert art in meldung and "Expecting" not in meldung
    assert "geheim" not in (tmp_path / "fehler.log").read_text()
