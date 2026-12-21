"""Erzeugt die Smartphone-Seiten des ILS-Auftrags „Glaube als Ressource oder Belastung“ (glaube/…).

ETH, 2. Ausbildungsjahr, nur 3BFP2/1. Fassung 3 (21.12.2026): Die SuS lesen den Fachtext auf dem Blatt (tools/ab_glaube.py),
am Handy gibt es nur das Lesequiz: 10 von 20 Fragen (aus jeder Gruppe eine), zufällige Reihenfolge, höchstens 2 Fehler.
Aufruf: python3 tools/glaube_bau.py <version>   (oder über tools/alles_bauen.py)
"""
import json
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from seite_lern import seite  # noqa: E402
import glaube_inhalt as I  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
V = sys.argv[1] if len(sys.argv) > 1 else "1"
KICKER = "ILS Glaube"


def js(daten):
    return json.dumps(daten, ensure_ascii=False, indent=1)


def main():
    (ROOT / "glaube").mkdir(exist_ok=True)
    seite(ROOT / "glaube/index.html", "ILS-Auftrag: Glaube als Ressource oder Belastung",
          "Karoline-Breitinger-Schule · 3BFP2 · ETH · Glaube – Ressource oder Belastung?",
          "ILSKonto.uebersicht({ mount: '#app', ils: 'glaube' });", "../", V)

    # Übung 1 (Fall-Check) gibt es seit Fassung 3 nicht mehr
    if (ROOT / "glaube/1").exists():
        shutil.rmtree(ROOT / "glaube/1")

    gruppen = len({a["gruppe"] for a in I.ABSCHLUSS})
    cfg = {"mount": "#app", "ils": "glaube", "schritt": "quiz", "abschluss": True, "mischen": True,
           "abschnitt": I.LESEN, "ziehen": gruppen, "fehlerMax": 2, "pauseSek": 90,
           "intro": f"{gruppen} Fragen zum Fachtext auf Ihrem Blatt. Sie dürfen höchstens 2 Fehler machen. "
                    "Beim dritten Fehler lesen Sie den Text noch einmal und bekommen neue Fragen."}
    inhalt = "const POOL = " + js(I.ABSCHLUSS) + ";\nILSLern.uebung(Object.assign(" + json.dumps(cfg, ensure_ascii=False) + ", { pool: POOL }));"
    (ROOT / "glaube/abschluss").mkdir(exist_ok=True)
    seite(ROOT / "glaube/abschluss/index.html", "Lesequiz: Glaube als Ressource oder Belastung", f"{KICKER} · Lesequiz",
          inhalt, "../../", V)
    print("Seiten erzeugt.")


if __name__ == "__main__":
    main()
