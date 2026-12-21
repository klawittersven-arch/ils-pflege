"""Fachtext (ein DIN-A4-Blatt, Vorder- und Rückseite) für den ILS-Auftrag „Glaube als Ressource oder Belastung“.

ETH, 2. Ausbildungsjahr, nur 3BFP2/1. Pflicht, relevant für die mündliche Zwischenprüfung.
Fassung 3 (21.12.2026) nach Svens Rückmeldung: ein tiefgehender Fachtext mindestens auf Pflegias-Niveau (Fachsprache,
keine vereinfachte Sprache) mit Randspalte für Worterklärungen, am Ende der Kasten für die Zwischenprüfung (TEAM) und
unten auf Seite 2 der QR-Code zum Lesequiz (glaube_inhalt.py).
Grundlage: Dossier „Glaube als Ressource oder Belastung“ und Nachrecherche 21.12.2026:
Pflegias B1 S. 80–82 (Prinzipienethik), 396–399, 412–419, 432–435 (Autonomie, Fürsorge), 468–469 (Coping), 794–795
(Spiritualität nach DGP, spirituelle Begleitung), 803 (Rituale); B2 S. 102, 228–231, 862–865; Merkt u. a. 2014, Modul 8;
Antonovsky (Salutogenese); Pargament u. a. 2000/2004 (positives und negatives religiöses Coping); Frick/Weber/Borasio (SPIR);
Pflege-Charta Art. 7; ICN-Ethikkodex 2021; ETH-Fragenkatalog der mündlichen ZP 2026/27 (TEAM).
Aufruf: python3 tools/ab_glaube.py → arbeitsblatt/ILS_Glauben_einschaetzen_AB.docx (+ .pdf)
"""
import os
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from docx_bau import Doc  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
BASE = "https://klawittersven-arch.github.io/ils-pflege/glaube/"
KURZ = "klawittersven-arch.github.io/ils-pflege/glaube/"
FRIST = "Sonntag, 17. Januar 2027"
BUILD = ROOT / "tools/build_glaube"
PNG = BUILD / "png"
VORLAGE = ROOT / "tools/vorlage"
AUS = ROOT / "arbeitsblatt"

GROESSE = float(os.environ.get("GLAUBE_GROESSE", "9.5"))   # Fließtext
RAND = 8                                                  # Randspalte
W_TEXT, W_RAND = 7850, 1950
EINZUG = '<w:ind w:left="230" w:hanging="170"/>'

QR_JS = r"""
const fs = require('fs'), path = require('path');
global.window = {};
eval(fs.readFileSync(process.argv[2], 'utf8'));
const sharp = require('sharp');
(async () => {
  for (const paar of process.argv.slice(4)) {
    const [url, name] = paar.split('|');
    const svg = window.ILSQR.svg(url);
    await sharp(Buffer.from(svg), { density: 600 }).resize(600, 600, { kernel: 'nearest' }).png().toFile(path.join(process.argv[3], name));
  }
})();
"""

EINLEITUNG = ("Eine schwere Erkrankung erschüttert nicht nur den Körper. Sie wirft existenzielle Fragen auf: „Warum gerade ich?“, „Welchen Sinn hat mein Leben jetzt noch?“, „Was kommt nach dem Tod?“. Viele "
              "Menschen suchen Antworten in ihrem Glauben. Pflegefachpersonen müssen deshalb verstehen, wie Glaube die "
              "Krankheitsbewältigung beeinflusst – stärkend oder belastend.")

# (Überschrift, [Absatz | ("liste", [Punkte])], [(Begriff, Erklärung)] für die Randspalte)
ABSCHNITTE = [
    ("1  Religion, Religiosität und Spiritualität", [
        "**Religion** bezeichnet ein von einer Gemeinschaft getragenes System aus Glaubensinhalten, Ritualen und Regeln, z. B. "
        "Christentum, Islam oder Judentum. **Religiosität** meint, wie ein einzelner Mensch seinen Glauben tatsächlich lebt – die "
        "Konfession im Stammblatt sagt darüber wenig aus. **Spiritualität** ist der weiteste Begriff: Die Deutsche Gesellschaft für "
        "Palliativmedizin (DGP) versteht darunter eine Dimension des menschlichen Lebens, die bewusst oder unbewusst und auch "
        "unabhängig von institutioneller Religion besteht. Sie umfasst Sinnsuche, Transzendenzerfahrungen, existenzielle Fragen, "
        "persönliche Werte sowie religiöse Vorstellungen und Praktiken.",
        "Daraus folgt: **Jeder Mensch hat spirituelle Bedürfnisse** – auch wer keiner Religion angehört. In der Palliative Care stehen "
        "sie gleichrangig neben physischen, psychischen und sozialen Bedürfnissen. Cicely Saunders, Begründerin der modernen "
        "Hospizbewegung, prägte dafür den Begriff **„Total Pain“**: Leiden hat immer auch eine spirituelle Dimension.",
    ], [("Konfession", "Glaubensrichtung, z. B. katholisch, sunnitisch"),
        ("Transzendenz", "das die Erfahrung Übersteigende, z. B. Gott"),
        ("existenziell", "das ganze Dasein betreffend"),
        ("Palliative Care", "Versorgung Schwerstkranker und Sterbender")]),

    ("2  Glaube als Ressource", [
        "**Ressourcen** sind alle vorhandenen oder aktivierbaren Kräfte, die helfen, gesund zu bleiben oder wieder gesund zu werden. "
        "**Innere Ressourcen** sind Fähigkeiten und Grundhaltungen wie Hoffnung oder Selbstvertrauen, **äußere Ressourcen** stammen aus "
        "Umwelt und sozialem Umfeld. Glaube kann beides sein: Gottvertrauen und Gebet wirken von innen, Gemeinde und Seelsorge von außen.",
        "Aaron Antonovsky fragte in seinem Modell der **Salutogenese** nicht „Was macht krank?“, sondern „Was hält gesund?“. Zentral ist "
        "das **Kohärenzgefühl** mit den Komponenten **Verstehbarkeit**, **Handhabbarkeit** und **Sinnhaftigkeit**, die er für die wichtigste hielt. Zu den "
        "**generalisierten Widerstandsressourcen** zählte er neben materiellen und sozialen Faktoren auch Weltanschauung und Religion. "
        "Ein Glaube, der dem Leiden einen Sinn gibt, stärkt vor allem die Sinnhaftigkeit. Meta-Analysen zeigen einen schwachen positiven "
        "Zusammenhang zwischen Religiosität bzw. Spiritualität und psychischer Gesundheit – im Durchschnitt, nicht bei jedem Menschen.",
    ], [("Salutogenese", "lat. salus = Gesundheit; Entstehung und Erhaltung von Gesundheit"),
        ("Kohärenz", "Zusammenhang, Stimmigkeit"),
        ("Meta-Analyse", "Studie, die viele Einzelstudien statistisch zusammenfasst")]),

    ("3  Religiöses Coping", [
        "Nach dem **transaktionalen Stressmodell** von Richard Lazarus entsteht Stress, wenn ein Mensch ein Ereignis als bedrohlich bewertet "
        "(**primäre Bewertung**) und seine Bewältigungsmöglichkeiten als unzureichend einschätzt (**sekundäre Bewertung**). Das folgende "
        "**Coping** setzt auf drei Ebenen an: **Einstellung**, **Gefühle** und **Verhalten**. Religiöses Coping erfasst alle drei: Es "
        "verändert die Bewertung („Ich bin in Gottes Hand“), lindert Angst durch Trost und zeigt sich im Verhalten (Gebet, Rituale).",
        "Der Religionspsychologe Kenneth **Pargament** unterscheidet **positives** und **negatives religiöses Coping**. Positiv sind etwa "
        "die wohlwollende religiöse Neudeutung der Situation, die Suche nach spiritueller Unterstützung, die Zusammenarbeit mit Gott "
        "(„Ich tue meinen Teil, Gott hilft mir“) und die Verbundenheit mit anderen Gläubigen. Negativ sind die Deutung der Krankheit als "
        "**Strafe Gottes**, das Gefühl, von Gott verlassen zu sein, und Konflikte mit der Glaubensgemeinschaft; ungünstig ist auch, alles "
        "passiv Gott zu überlassen. In Studien mit schwer kranken Patienten sagte negatives religiöses Coping eine Verschlechterung der "
        "Gesundheit voraus. Die **Klage** („Warum lässt Gott das zu?“) ist dagegen kein Glaubensverlust: Schon die Klagepsalmen der Bibel "
        "tragen Verzweiflung vor Gott – Klage kann **adaptiv** sein.",
    ], [("transaktional", "Stress entsteht im Wechselspiel zwischen Person und Situation"),
        ("Coping", "engl. to cope = bewältigen"),
        ("adaptiv", "angepasst, hilfreich (Gegenteil: maladaptiv)"),
        ("Psalm", "Gebet oder Lied der Bibel, z. B. Psalm 22")]),

    ("4  Wie Menschen Krankheit deuten", [
        "Neben der medizinischen Beschreibung (**Disease**) hat jeder Mensch eine **subjektive Krankheitstheorie** (**Illness**). "
        "Religiöse Deutungen sind häufig: Krankheit als **Prüfung**, **Strafe**, **Schicksal**, **Wille Gottes** oder **Aufgabe**. Sie "
        "beeinflussen das Gesundheitsverhalten: Wer sich bestraft fühlt, fügt sich eher und sucht weniger Hilfe; wer eine Aufgabe sieht, "
        "schöpft Kraft. Prallen religiöse Deutung und schulmedizinisches Denken unvermittelt aufeinander, sinkt oft die **Adhärenz**.",
        "Dahinter steht die **Theodizee-Frage**: Wie kann ein guter Gott Leid zulassen? Die Religionen selbst weisen die Deutung als Strafe "
        "überwiegend zurück. Im Neuen Testament widerspricht Jesus der Annahme, Blindheit sei Folge von Sünde. Im Islam gilt Krankheit als "
        "**Prüfung**, nicht als göttlicher Zorn; Gläubige sollen um Heilung bitten und medizinische Hilfe annehmen. Erlebt sich ein Mensch "
        "als bestraft, entspricht das daher oft nicht der Lehre seiner Religion – ein Gespräch mit der Seelsorge kann entlasten.",
    ], [("Adhärenz", "Therapietreue: Der Mensch hält die gemeinsam vereinbarte Behandlung ein"),
        ("Theodizee", "griech. theos = Gott, dike = Gerechtigkeit"),
        ("Neues Testament", "zweiter Teil der Bibel (hier: Johannes 9)")]),

    ("5  Wenn Glaube belastet", [
        "Glaube ist **ambivalent**: Dieselbe Religion kann Halt geben oder Angst machen. Belastend wird er vor allem durch ein "
        "**strafendes Gottesbild**, das Angst, Schuld und Scham erzeugt, durch **spirituellen Schmerz** (spiritual distress), wenn sich "
        "ein Mensch von Gott verlassen fühlt und Sinn und Hoffnung zerbrechen, durch **Druck** von Familie oder Gemeinde und wenn "
        "Überzeugungen zur **Ablehnung einer notwendigen Behandlung** führen.",
        "Bekannt ist die Ablehnung von Bluttransfusionen durch Zeugen Jehovas. Ein einwilligungsfähiger Erwachsener darf "
        "jede Behandlung ablehnen, auch eine lebensrettende; eine Transfusion gegen seinen Willen wäre Körperverletzung. Hier stehen die "
        "Prinzipien **Recht auf Autonomie** und **Fürsorge** nach Beauchamp und Childress in Spannung; schlägt Fürsorge in Bevormundung um, "
        "spricht man von **Paternalismus**. Bei Kindern kann das Familiengericht eine notwendige Behandlung ermöglichen.",
        "Häufiger ist jedoch das Gegenteil: Die großen Religionen **schützen die Gesundheit**. Im Judentum hat die Erhaltung des Lebens "
        "Vorrang vor fast allen Geboten; Judentum, katholische Kirche und Islam befreien Kranke vom Fasten; kranke Muslime dürfen im Sitzen oder Liegen beten. "
        "Nach dem **relationalen Autonomieverständnis** ist auch nicht fremdbestimmt, wer bewusst gemeinsam mit der Familie entscheidet – "
        "problematisch ist Druck gegen den eigenen Willen.",
    ], [("ambivalent", "zwiespältig, doppelwertig"),
        ("einwilligungsfähig", "kann Bedeutung und Tragweite einer Entscheidung erfassen"),
        ("Paternalismus", "lat. pater = Vater; Bevormundung „zum Wohl“ des anderen"),
        ("relational", "auf Beziehungen bezogen")]),

    ("6  Pflegerisches Handeln: Spiritual Care", [
        "**Spiritual Care** ist Aufgabe aller Gesundheitsberufe, nicht allein der Seelsorge. Das Prinzip der Schadensvermeidung umfasst "
        "auch den spirituellen Bereich; der **ICN-Ethikkodex** verpflichtet zur Achtung spiritueller Überzeugungen, und nach **Artikel 7 "
        "der Pflege-Charta** hat jeder pflegebedürftige Mensch das Recht, seine Religion auszuüben. Madeleine Leininger zählt im Sunrise-Modell der "
        "transkulturellen Pflege religiöse und spirituelle Faktoren zu den Einflüssen auf Gesundheit. Kulturbezogene Checklisten bergen "
        "aber die Gefahr der **Stereotypisierung**: Aus der Konfession folgt nicht, wie ein Mensch glaubt – individuell erfragen statt zuschreiben.",
        ("liste", [
            "**Erfassen:** in Pflegeanamnese, Biografie und SIS (Themenfeld „Leben in sozialen Beziehungen“). Eine Struktur bietet die "
            "spirituelle Anamnese **SPIR** nach Frick, Weber und Borasio: **S**piritualität („Würden Sie sich als gläubig bezeichnen?“), "
            "**P**latz in einer Gemeinschaft, **I**ntegration ins Krankheitserleben, **R**olle der Behandelnden („Wie sollen wir damit umgehen?“).",
            "**Haltung:** offen und wertschätzend; nicht missionieren – auch in kirchlichen Einrichtungen dürfen christliche Werte niemandem "
            "aufgezwungen werden; Mehrdeutiges aushalten (Ambiguitätstoleranz). Begleiten heißt zuhören und Fragen mit aushalten, nicht Antworten geben.",
            "**Stärken:** Rituale ermöglichen (Gebet, Segen, Beichte, Krankensalbung, Koranrezitation) – sie geben wie ein Geländer "
            "Halt, Struktur und Orientierung; religiöse Gegenstände in Reichweite, Ruhezeiten und Gottesdienst einplanen.",
            "**Bei Belastung:** zuhören, nicht abwerten, Seelsorgerin, Pfarrer oder Imam einbeziehen; droht durch Therapieverzicht Schaden, "
            "die Ärztin informieren und die Einwilligungsfähigkeit beachten.",
        ]),
    ], [("ICN", "International Council of Nurses, Weltbund der Pflegefachpersonen"),
        ("transkulturell", "über Kulturgrenzen hinweg"),
        ("Stereotyp", "vereinfachtes, verallgemeinerndes Bild einer Gruppe"),
        ("SIS", "Strukturierte Informationssammlung"),
        ("Ambiguitätstoleranz", "lat. ambiguitas = Mehrdeutigkeit")]),
]

TEAM = [("T – Trost", "Gibt er Trost und Kraft?"), ("E – Entscheidung", "Entscheidet der Mensch selbst?"),
        ("A – Angst", "Macht er Angst oder Schuld?"), ("M – Medizin", "Passt er zur medizinischen Behandlung?")]


def qr_codes(teile):
    PNG.mkdir(parents=True, exist_ok=True)
    skript = BUILD / "qr.cjs"
    skript.write_text(QR_JS, encoding="utf-8")
    namen = {t: f"qr-{t.strip('/').replace('/', '-') or 'start'}.png" for t in teile}
    umgebung = dict(os.environ, NODE_PATH=os.environ.get("NODE_PATH", "/opt/npm-tools/node_modules"))
    subprocess.run(["node", str(skript), str(ROOT / "assets/qr.js"), str(PNG)] + [f"{BASE}{t}|{n}" for t, n in namen.items()],
                   check=True, env=umgebung)
    return {t: PNG / n for t, n in namen.items()}


def text_zelle(d, titel, teile):
    x = d.p_xml(titel, size=11, bold=True, before=30, after=20, color="1F3864")
    for t in teile:
        if isinstance(t, tuple):
            for punkt in t[1]:
                x += f'<w:p>{d.ppr(0, 20, ind=EINZUG, align="both")}{d.runs("▪ ", GROESSE, color="1F3864")}{d.runs(punkt, GROESSE)}</w:p>'
        else:
            x += d.p_xml(t, size=GROESSE, after=40, align="both")
    return x


def rand_zelle(d, eintraege):
    x = d.p_xml("", size=4, before=120)
    for begriff, erklaerung in eintraege:
        x += d.p_xml(f"**{begriff}**", size=RAND, after=0, color="1F3864")
        x += d.p_xml(erklaerung, size=RAND, after=60, color="404040")
    return x


def build():
    qr = qr_codes([""])
    d = Doc(VORLAGE / "ab_vorlage_kbs.docx", BUILD / "docx")
    d.header_replace = {
        "3BFP2 | KB I | Lo / ": "3BFP2/1 | ETH | ",
        "Themenblock I – Thema: Diabetes mellitus · Regelkreis &amp; sicheres Handeln": "Themenblock 2 – Krise und Glaube · ILS-Fachtext",
    }
    d.add(d.p_xml("Glaube als Ressource oder Belastung – religiöse Krankheitsbewältigung",
                  size=14.5, bold=True, after=30, keep=True))
    d.add(d.p_xml(EINLEITUNG, size=GROESSE, italic=True, after=40, align="both"))

    rand_rahmen = '<w:left w:val="single" w:sz="6" w:space="0" w:color="8EAADB"/>'
    reihen = ["".join([d.cell(text_zelle(d, titel, teile), W_TEXT, margins=(0, 0, 0, 160)),
                       d.cell(rand_zelle(d, rand), W_RAND, fill="F2F5FA", borders=rand_rahmen, margins=(0, 120, 0, 80))])
              for titel, teile, rand in ABSCHNITTE]
    d.add(d.table_xml(reihen, [W_TEXT, W_RAND], "FFFFFF", 0, cant_split=False))

    # ---------------- Kasten Zwischenprüfung (TEAM)
    w = [2395] * 4
    zeile = "".join(d.cell(d.p_xml(f"**{a}:** {b}", size=9.5), w[i], "FFFFFF") for i, (a, b) in enumerate(TEAM))
    kasten = (d.p_xml("❗ Für die mündliche Zwischenprüfung: Ob Glaube eher Ressource oder Belastung ist, prüfen Sie mit vier Fragen (TEAM):",
                      bold=True, size=10, after=40, keep=True)
              + d.table_xml([zeile], w, "E3B48F", 4)
              + d.p_xml("Antworten Sie mit **Urteil + passender Frage + Begründung aus dem Fall**, z. B.: „Für Herrn L. ist der Glaube eher "
                        "eine Ressource. Er gibt ihm Trost und Kraft (T): Nach dem Rosenkranz schläft er ruhig ein.“ Ohne Religion fragen "
                        "Sie: „Was gibt Ihnen Trost und Kraft?“", size=GROESSE, before=40, after=0, align="both"))
    d.add(d.p_xml("", size=2, after=0))
    d.add(d.table_xml([d.cell(kasten, 9800, "FFF4E8")], [9800], "B4572A", 8, cant_split=True))
    d.add(d.p_xml("", size=4, after=0))

    # ---------------- QR-Kasten unten auf Seite 2
    links = f'<w:p>{d.ppr(0, 0, align="center")}{d.image_run(qr[""], 1.9, descr=KURZ)}</w:p>'
    rechts = (d.p_xml("📱 Pflicht: Lesequiz zu diesem Text", bold=True, size=10.5, after=30)
              + d.p_xml(f"Bis **{FRIST}**: QR-Code scannen, anmelden (Klasse, Name, Geburtstag), 10 Fragen zum Text beantworten – "
                        "**höchstens 2 Fehler**, sonst Lesepause und neue Fragen. Ihre Lehrkraft sieht in der App, wer fertig ist.",
                        size=9.5, after=20, align="both")
              + d.p_xml(KURZ, size=8, color="595959", after=30)
              + d.p_xml("Quellen: Pflegias Bd. 1 und 2 (Cornelsen); Antonovsky (1997); Pargament u. a. (2000, 2004); Frick, Weber, Borasio "
                        "(SPIR); DGP; Pflege-Charta; ICN-Ethikkodex (2021); Merkt u. a. (2014); Arbeitsbuch Pflege (Europa-Lehrmittel 2025); "
                        "Prüfung Pflegefachperson – mündlich und praktisch (Elsevier).", size=6, color="7F7F7F"))
    d.add(d.table_xml(["".join([d.cell(links, 1450, "FFFFFF", "center"), d.cell(rechts, 8350, "FDECEA", "center")])],
                      [1450, 8350], "C00000", 8))


    fuss = d.work / "word/footer1.xml"
    fuss.write_text(fuss.read_text(encoding="utf-8").replace("KB I · Regelkreis &amp; sicheres Handeln · Seite ",
                                                             "ILS Glaube – Fachtext · Seite "), encoding="utf-8")
    AUS.mkdir(exist_ok=True)
    out = d.save(AUS / "ILS_Glauben_einschaetzen_AB.docx")
    print("geschrieben:", out)
    subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", str(AUS), str(out)], check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=180)
    print("PDF:", out.with_suffix(".pdf"))


if __name__ == "__main__":
    build()
