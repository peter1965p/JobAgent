import httpx
import pytest

from jobsuche import quellen


def _client(antworten):
    folge = iter(antworten)
    return httpx.Client(transport=httpx.MockTransport(lambda _: next(folge)))


def test_webseite_statt_daten_fragt_den_naechsten_server(monkeypatch):
    monkeypatch.setattr(quellen, "OVERPASS", ("https://a.test", "https://b.test"))
    client = _client([httpx.Response(200, text="<html>zu viel los</html>"), httpx.Response(200, json={"elements": [{"id": 1}]})])
    assert quellen._frage_overpass("x", client) == [{"id": 1}]


def test_alle_ueberlastet_meldet_verstaendlich(monkeypatch):
    monkeypatch.setattr(quellen, "OVERPASS", ("https://a.test",))
    monkeypatch.setattr(quellen, "OVERPASS_PAUSE", 0)
    with pytest.raises(quellen.SucheFehler, match="Server überlastet"):
        quellen._frage_overpass("x", _client([httpx.Response(200, text="<html>")] * 2))
