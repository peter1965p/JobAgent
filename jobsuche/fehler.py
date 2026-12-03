"""Verständliche Meldung, wenn statt JSON etwas Leeres oder eine Webseite ankommt."""

import json
import traceback
from datetime import datetime
from pathlib import Path

from . import config


def json_meldung(fehler: json.JSONDecodeError) -> str:
    """Nennt die Stelle im Programm und schreibt sie nach daten/fehler.log. Der gelesene Inhalt wird nie mitgeschrieben."""
    eigene = Path(__file__).parent
    spur = [f for f in traceback.extract_tb(fehler.__traceback__) if Path(f.filename).is_relative_to(eigene)]
    weg = " → ".join(f"{Path(f.filename).name}:{f.lineno} {f.name}" for f in spur) or "unbekannte Stelle"
    ort = f"{Path(spur[-1].filename).name}:{spur[-1].lineno}" if spur else "unbekannte Stelle"
    art = "eine leere Antwort" if not fehler.doc.strip() else "eine Webseite" if fehler.doc.lstrip().startswith("<") else "unlesbaren Text"
    try:
        config.DATEN.mkdir(parents=True, exist_ok=True)
        with (config.DATEN / "fehler.log").open("a", encoding="utf-8") as datei:
            datei.write(f"{datetime.now().isoformat(timespec='seconds')} JSON: {art} ({weg})\n")
    except OSError:
        pass
    return f"Statt Daten kam {art} zurück ({ort}). Bitte gleich noch einmal versuchen; Details in daten/fehler.log."
