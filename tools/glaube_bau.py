"""Erzeugt die Smartphone-Seiten des ILS-Auftrags „Glauben einschätzen – Ressource oder Belastung? (TEAM)“ (glaube/…).

ETH, 2. Ausbildungsjahr, ca. 45 Minuten: 3 Übungen + Abschlussquiz, keine ILS-Challenge.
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
ANZAHL = 3


def js(daten):
    return json.dumps(daten, ensure_ascii=False, indent=1)


def uebung(nr, titel, pool, ziehen, schreiben=None):
    cfg = {"mount": "#app", "ils": "glaube", "schritt": str(nr), "abschnitt": I.ABSCHNITT[nr], "ziehen": ziehen}
    inhalt = "const POOL = " + js(pool) + ";\n"
    if schreiben:
        inhalt += "const SCHREIBEN = " + js(schreiben) + ";\n"
    inhalt += ("ILSLern.uebung(Object.assign(" + json.dumps(cfg, ensure_ascii=False) + ", { pool: POOL"
               + (", schreiben: SCHREIBEN" if schreiben else "") + " }));")
    pfad = ROOT / f"glaube/{nr}"
    pfad.mkdir(parents=True, exist_ok=True)
    seite(pfad / "index.html", titel, f"{KICKER} · Übung {nr} von {ANZAHL}", inhalt, "../../", V)


def main():
    (ROOT / "glaube").mkdir(exist_ok=True)
    seite(ROOT / "glaube/index.html", "ILS-Auftrag: Glauben einschätzen",
          "Karoline-Breitinger-Schule · 3BFP2 · ETH · Glaube – Ressource oder Belastung?",
          "ILSKonto.uebersicht({ mount: '#app', ils: 'glaube' });", "../", V)
    uebung(1, "Übung 1: Die TEAM-Fragen", I.UEBUNG1, 6)
    uebung(2, "Übung 2: Glauben einschätzen", I.UEBUNG2, 6)
    uebung(3, "Übung 3: ZP-Training", I.UEBUNG3, 5, I.SCHREIBEN3)
    cfg = {"mount": "#app", "ils": "glaube", "schritt": "quiz", "abschluss": True,
           "abschnitt": "alle Abschnitte des Arbeitsblatts", "ziehen": 8, "fehlerMax": 2, "pauseSek": 30,
           "intro": "Neuer Fall: <strong>Frau Hoffmann</strong> (84) lebt im Pflegeheim. Sie ist evangelisch und hat eine Herzschwäche. "
                    "Sie dürfen höchstens 2 Fehler machen."}
    inhalt = "const POOL = " + js(I.ABSCHLUSS) + ";\nILSLern.uebung(Object.assign(" + json.dumps(cfg, ensure_ascii=False) + ", { pool: POOL }));"
    (ROOT / "glaube/abschluss").mkdir(exist_ok=True)
    seite(ROOT / "glaube/abschluss/index.html", "Abschlussquiz: Glauben einschätzen", f"{KICKER} · Abschluss", inhalt, "../../", V)
    print("Seiten erzeugt.")


if __name__ == "__main__":
    main()
