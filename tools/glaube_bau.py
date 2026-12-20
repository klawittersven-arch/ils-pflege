"""Erzeugt die Smartphone-Seiten des ILS-Auftrags „Glauben einschätzen – Ressource oder Belastung?“ (glaube/…).

ETH, 2. Ausbildungsjahr, ca. 35 Minuten: Fachtext auf dem AB, am Handy Fall-Check (mit freiwilligem ZP-Training)
und Abschlussquiz mit 12 Fragen in zufälliger Reihenfolge; keine ILS-Challenge.
Aufruf: python3 tools/glaube_bau.py <version>   (oder über tools/alles_bauen.py)
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from seite_lern import seite  # noqa: E402
import glaube_inhalt as I  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
V = sys.argv[1] if len(sys.argv) > 1 else "1"
KICKER = "ILS Glauben einschätzen"


def js(daten):
    return json.dumps(daten, ensure_ascii=False, indent=1)


def main():
    (ROOT / "glaube").mkdir(exist_ok=True)
    seite(ROOT / "glaube/index.html", "ILS-Auftrag: Glauben einschätzen",
          "Karoline-Breitinger-Schule · 3BFP2 · ETH · Glaube – Ressource oder Belastung?",
          "ILSKonto.uebersicht({ mount: '#app', ils: 'glaube' });", "../", V)

    cfg = {"mount": "#app", "ils": "glaube", "schritt": "1", "abschnitt": I.ABSCHNITT[1], "ziehen": len(I.UEBUNG1)}
    inhalt = ("const POOL = " + js(I.UEBUNG1) + ";\nconst SCHREIBEN = " + js(I.SCHREIBEN1) + ";\n"
              "ILSLern.uebung(Object.assign(" + json.dumps(cfg, ensure_ascii=False) + ", { pool: POOL, schreiben: SCHREIBEN }));")
    (ROOT / "glaube/1").mkdir(exist_ok=True)
    seite(ROOT / "glaube/1/index.html", "Fall-Check: Herr Kowalski", f"{KICKER} · Fall-Check", inhalt, "../../", V)

    cfg = {"mount": "#app", "ils": "glaube", "schritt": "quiz", "abschluss": True, "mischen": True,
           "abschnitt": "den Fachtext auf Seite 2 und 3", "ziehen": len(I.ABSCHLUSS), "fehlerMax": 3, "pauseSek": 30,
           "intro": "12 Fragen zum ganzen Fachtext – jede mit einem kurzen neuen Fall. Sie dürfen höchstens 3 Fehler machen."}
    inhalt = "const POOL = " + js(I.ABSCHLUSS) + ";\nILSLern.uebung(Object.assign(" + json.dumps(cfg, ensure_ascii=False) + ", { pool: POOL }));"
    (ROOT / "glaube/abschluss").mkdir(exist_ok=True)
    seite(ROOT / "glaube/abschluss/index.html", "Quiz: Glauben einschätzen", f"{KICKER} · Quiz", inhalt, "../../", V)
    print("Seiten erzeugt.")


if __name__ == "__main__":
    main()
