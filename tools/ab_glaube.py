"""Arbeitsblatt (Fachtext + QR-Codes + freiwilliges ZP-Training) für den ILS-Auftrag „Glauben einschätzen – Ressource oder Belastung?“.

ETH, 2. Ausbildungsjahr, ca. 35 Minuten, Pflicht und relevant für die mündliche Zwischenprüfung.
Neufassung 20.12.2026 nach Svens Rückmeldung: erst ein Fachtext (höchstens zwei Seiten), dann am Handy
ein Fall-Check (TEAM) und ein Quiz mit 12 Fragen zum ganzen Text. Das ZP-Training ist freiwillig.
Grundlage: Dossier „Glaube als Ressource oder Belastung“ (Pflegias B1 S. 396–399, 412–419, 468–469, 794–795, 803;
B2 S. 228–231, 752–753, 862–865; Landeslehrplan CE 04–08; BW-Examen; Merkt u. a. 2014, Modul 8) und der
ETH-Fragenkatalog der mündlichen ZP 2026/27 (R4–R8).
Aufruf: python3 tools/ab_glaube.py → arbeitsblatt/ILS_Glauben_einschaetzen_AB.docx (+ .pdf)
QR-Codes entstehen ohne Internet mit assets/qr.js (Node) und werden mit sharp in PNG umgewandelt.
"""
import os
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from docx_bau import Doc, TABLE_W  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
BASE = "https://klawittersven-arch.github.io/ils-pflege/glaube/"
KURZ = "klawittersven-arch.github.io/ils-pflege/glaube/"
MAIL = "Sven.Klawitter@Karoline-Breitinger-Schule.de"
FRIST = "Sonntag, 17. Januar 2027"
BUILD = ROOT / "tools/build_glaube"
PNG = BUILD / "png"
VORLAGE = ROOT / "tools/vorlage"
AUS = ROOT / "arbeitsblatt"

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


def qr_codes(teile):
    """Erzeugt für jeden Teil der Adresse einen QR-Code (PNG) und gibt die Pfade zurück."""
    PNG.mkdir(parents=True, exist_ok=True)
    skript = BUILD / "qr.cjs"
    skript.write_text(QR_JS, encoding="utf-8")
    namen = {t: f"qr-{t.strip('/').replace('/', '-') or 'start'}.png" for t in teile}
    umgebung = dict(os.environ, NODE_PATH=os.environ.get("NODE_PATH", "/opt/npm-tools/node_modules"))
    subprocess.run(["node", str(skript), str(ROOT / "assets/qr.js"), str(PNG)] + [f"{BASE}{t}|{n}" for t, n in namen.items()],
                   check=True, env=umgebung)
    return {t: PNG / n for t, n in namen.items()}


def schreiblinien(d, zeilen):
    """Schreibplatz wie in Svens AB: lange Unterstriche in 16 pt, einfacher Zeilenabstand, ein Absatz.
    Je Zeile 56 Unterstriche (Calibri 16 pt ≈ 446 pt von 453 pt Satzbreite), getrennt durch ein Leerzeichen –
    so bricht der Absatz in Word und in LibreOffice an derselben Stelle um."""
    # direkt als Lauf (d.runs würde „__…__“ als Kursiv-Markierung lesen)
    return f'<w:p>{d.ppr(60, 60)}{d._run(" ".join(["_" * 56] * zeilen), 16, False, False, "000000")}</w:p>'


def fachtext(d):
    """Der Fachtext (Seite 2–3). Einfache Sprache, Sie-Form, Fachbegriffe nach Pflegias."""
    d.h1("Fachtext: Glaube in der Pflege – Kraftquelle oder Last?", page_break=True)
    d.p("Was hilft Ihnen, wenn es Ihnen richtig schlecht geht? Manche sagen: meine Familie. Andere sagen: Musik, Sport "
        "oder ein Spaziergang. Viele Menschen sagen auch: **mein Glaube**. Pflegefachpersonen wollen wissen, was einem "
        "Menschen hilft – und ob ihm sein Glaube hilft oder schadet.", after=60)

    d.h2("1  Glaube als Ressource", before=100)
    d.p("**Ressourcen** sind alle Kräfte, die einem Menschen helfen, gesund zu bleiben oder wieder gesund zu werden. "
        "**Innere Ressourcen** liegen im Menschen selbst, z. B. Hoffnung, Mut oder Vertrauen. **Äußere Ressourcen** kommen "
        "aus seinem Umfeld, z. B. Familie, Freunde oder die Hausärztin. Der Glaube kann beides sein: Das Vertrauen auf Gott "
        "ist eine innere Ressource. Die Gemeinde und der Besuch von Pfarrerin oder Imam sind äußere Ressourcen. "
        "Pflegefachpersonen erfassen Ressourcen in der Pflegeanamnese und nutzen sie in der Pflegeplanung.", after=60)

    d.h2("2  Hilfe oder Last? Die drei Ebenen der Bewältigung", before=100)
    d.p("Wer krank wird, muss mit der Krankheit fertig werden. Das Fachwort dafür ist **Bewältigung** (Coping). "
        "Sie geschieht auf drei Ebenen: Einstellung, Gefühle und Verhalten. Auf jeder Ebene kann der Glaube helfen – oder belasten:", after=60, keep=True)
    w = [1700, 3680, 3680]
    kopf = "".join(d.cell(d.p_xml(t, bold=True, size=10, keep=True), b, f) for t, b, f in
                   zip(["Ebene", "So hilft der Glaube 💪", "So belastet der Glaube ⚠️"], w, ["D9E2F3", "E2F0D9", "FDECEA"]))
    zeilen = [
        ("Einstellung (Denken)", "Der Mensch deutet seine Lage hoffnungsvoll: „Gott ist bei mir. Ich bin nicht allein.“",
         "Er deutet seine Krankheit als **Strafe Gottes**. Diese Deutung beeinflusst, ob er Hilfe und Behandlung annimmt."),
        ("Gefühle (Fühlen)", "Er findet **Trost**, Ruhe, Geborgenheit und Hoffnung.",
         "Er hat **Angst** vor Gott oder starke **Schuldgefühle**."),
        ("Verhalten (Handeln)", "Er betet, zündet eine Kerze an, hört einen Gottesdienst oder bekommt Besuch aus seiner Gemeinde.",
         "Er lässt Medikamente weg, weil er nur auf Gott vertraut. Oder er tut etwas nur, weil Familie oder Gemeinde **Druck** machen."),
    ]
    reihen = [kopf] + ["".join([d.cell(d.p_xml(a, bold=True, size=10), w[0], "FFFFFF", "center"),
                                d.cell(d.p_xml(b, size=10), w[1], "FFFFFF", "center"),
                                d.cell(d.p_xml(c, size=10), w[2], "FFFFFF", "center")]) for a, b, c in zeilen]
    d.add(d.table_xml(reihen, w, "8EAADB", 6, header_row=True))
    d.p("Rituale wie Gebet, Segen oder eine Kerze geben Halt – wie ein Geländer an der Treppe. Wie Beten auf Körper und "
        "Seele wirkt und welche Gottesbilder Angst machen können, wissen Sie schon aus dem ersten Ausbildungsjahr.",
        size=10, before=60, after=60)

    d.h2("3  Glaube und Medizin – meistens kein Widerspruch", before=100)
    d.p("Die großen Religionen schützen die Gesundheit. Im **Judentum** geht das Leben vor: Gebote dürfen ausgesetzt werden, "
        "wenn es medizinisch nötig ist. Im **Islam**, im Judentum und in der **katholischen Kirche** müssen kranke Menschen "
        "nicht fasten. Muslime dürfen im Liegen beten, wenn sie nicht aufstehen können. Will ein Mensch trotzdem etwas tun, das seiner "
        "Gesundheit schadet, beraten Pflegende ihn, informieren die Ärztin und bieten auf Wunsch ein Gespräch mit Pfarrerin "
        "oder Imam an. Die Entscheidung trifft der Mensch selbst.", after=60)

    d.h2("4  Genau hinschauen", before=100)
    d.add(d.list_xml([
        "**Nicht vom Etikett ausgehen:** „Katholisch“ im Stammblatt sagt nicht, was ein Mensch glaubt und braucht. Fragen Sie nach.",
        "**Klagen ist erlaubt:** „Warum gerade ich?“ – so fragen auch gläubige Menschen. Schon die Bibel kennt Klagegebete. "
        "Eine Belastung ist es erst, wenn Angst und Schuld bleiben.",
        "**Mitentscheiden ist kein Druck:** Wer seine Familie bewusst mitentscheiden lässt, hat selbst entschieden. "
        "Druck ist es, wenn andere gegen seinen Willen bestimmen.",
        "**Oft ist es beides:** Der Glaube kann trösten und zugleich Angst machen. Prüfen Sie deshalb alle vier Fragen (Abschnitt 7).",
    ], "bullet"))

    d.h2("5  Was Pflegende tun", before=140)
    d.add(d.list_xml([
        "**Haltung:** offen und wertschätzend – egal, ob Sie selbst glauben. Sie drängen niemandem Ihre Meinung auf.",
        "**Erfassen:** Konfession, Gewohnheiten und Wünsche in Pflegeanamnese, Biografie und SIS (Themenfeld „Leben in "
        "sozialen Beziehungen“). Fragen Sie z. B.: „Was gibt Ihnen Kraft?“ oder „Welche Rituale sind Ihnen wichtig?“",
        "**Stärken:** Ruhe und Zeit zum Beten einplanen, religiöse Gegenstände in Reichweite legen (z. B. Kreuz, Rosenkranz, "
        "Koran), Seelsorge oder Imam anbieten, den Gottesdienst ermöglichen.",
        "**Bei Belastung:** zuhören und aushalten, den Glauben nicht abwerten, nicht streiten, Seelsorge anbieten, im Team "
        "besprechen. Ist die Gesundheit in Gefahr, informieren Sie die Ärztin.",
        "**Recht:** Nach der Pflege-Charta (Artikel 7) darf jeder pflegebedürftige Mensch seine Religion ausüben.",
    ], "bullet"))

    d.h2("6  Und Menschen ohne Religion?", before=140)
    d.p("Auch wer nicht religiös ist, sucht Sinn und Halt. Man nennt das **Spiritualität**. Fragen Sie: „Was gibt Ihnen "
        "Trost und Kraft?“ Das können z. B. die Familie, Musik, die Natur oder ein Haustier sein – auch das sind Ressourcen.",
        after=60)

    d.h2("7  Das Werkzeug: die vier Fragen (TEAM)", before=100)
    d.p("Mit vier Fragen schätzen Pflegefachpersonen ein, ob der Glaube eher eine **Ressource** oder eine **Belastung** ist. "
        "Das Merkwort heißt **TEAM**:", after=60, keep=True)
    w2 = [2500, 3280, 3280]
    kopf = "".join(d.cell(d.p_xml(t, bold=True, size=10, keep=True), b, f) for t, b, f in
                   zip(["Die Frage", "Ressource, wenn …", "Belastung, wenn …"], w2, ["D9E2F3", "E2F0D9", "FDECEA"]))
    team = [
        ("T – Trost", "Gibt er Trost und Kraft?", "er beruhigt und Hoffnung gibt", "er keinen Halt mehr gibt"),
        ("E – Entscheidung", "Entscheidet der Mensch selbst?", "er den Glauben frei lebt", "andere gegen seinen Willen Druck machen"),
        ("A – Angst", "Macht er Angst oder Schuld?", "er Angst nimmt, z. B. vor dem Sterben", "er Angst vor Strafe oder Schuldgefühle macht"),
        ("M – Medizin", "Passt er zur medizinischen Behandlung?", "Glaube und Behandlung zusammenpassen",
         "er von Medikamenten oder der Ärztin abhält"),
    ]
    reihen = [kopf] + ["".join([d.cell(d.p_xml(f"**{a}**: {b}", size=10), w2[0], "FFFFFF", "center"),
                                d.cell(d.p_xml(c, size=10), w2[1], "FFFFFF", "center"),
                                d.cell(d.p_xml(e, size=10), w2[2], "FFFFFF", "center")]) for a, b, c, e in team]
    d.add(d.table_xml(reihen, w2, "8EAADB", 6, header_row=True))
    d.p("Vier der acht Prüffragen aus „Heilmittel oder Rauschgift?“ stecken darin: Zweck (T), Abhängigkeit (E), "
        "Nebenwirkungen (A), Wechselwirkungen (M).", size=9, color="404040", before=40, after=60)
    zp = (d.p_xml("❗ So antworten Sie in der mündlichen Zwischenprüfung", bold=True, after=20, keep=True)
          + d.p_xml("Die Prüferin sagt nicht „TEAM“. Sie fragt z. B.: „Beurteilen Sie mit einer der vier Fragen, ob der Glaube für "
                    "Frau … eine Ressource oder eine Belastung ist.“ Volle Punkte: **Urteil** + **passende Frage** + **Begründung aus dem Fall**.",
                    size=10, after=20, keep=True)
          + d.p_xml("__Beispiel:__ „Für Herrn L. ist der Glaube eher eine **Ressource**. Er gibt ihm **Trost und Kraft (T)**: "
                    "Nach dem Rosenkranz schläft er ruhig ein.“", size=10, after=0))
    d.box(zp, fill="FFF4E8", border_color="B4572A", border_sz=8)
    d.p("**Wortspeicher:** Ressource = Kraftquelle · bewältigen = mit etwas fertig werden · Seelsorge = Begleitung durch "
        "Pfarrerin, Pfarrer, Imam oder Seelsorgerin · abwerten = schlechtmachen · Spiritualität = Suche nach Sinn und Halt",
        size=9, before=60)


def build():
    qr = qr_codes(["", "1/", "abschluss/"])
    d = Doc(VORLAGE / "ab_vorlage_kbs.docx", BUILD / "docx")
    d.header_replace = {
        "3BFP2 | KB I | Lo / ": "3BFP2 | ETH | ",
        "Themenblock I – Thema: Diabetes mellitus · Regelkreis &amp; sicheres Handeln": "Themenblock 2 – Krise und Glaube · ILS Glauben einschätzen",
    }

    # ================================================================ Seite 1: Start
    d.h1("ILS-Auftrag: Glauben einschätzen – Ressource oder Belastung?")
    wichtig = (d.p_xml("❗ Wichtig: Dieser ILS-Auftrag ist Pflicht.", bold=True, size=12, after=40, keep=True)
               + d.p_xml(f"Die Inhalte kommen in der **mündlichen Zwischenprüfung** dran. Bitte bearbeiten Sie den Auftrag "
                         f"bis **{FRIST}**. Ihre Lehrkraft sieht in der App, wer fertig ist.", after=0))
    d.box(wichtig, fill="FDECEA", border_color="C00000", border_sz=12)
    d.box(
        d.p_xml("So bearbeiten Sie diesen ILS-Auftrag (ca. 35 Minuten)", bold=True, after=60)
        + d.list_xml([
            "Scannen Sie den QR-Code **Start** und melden Sie sich an: Klasse antippen, Namen antippen, Geburtstag. "
            "Haben Sie sich schon bei einem anderen ILS angemeldet, sind Sie auf dem gleichen Handy noch angemeldet.",
            "Lesen Sie den **Fachtext** (Seite 2 und 3) gründlich. Markieren Sie, was Ihnen wichtig ist.",
            "Machen Sie am Handy den **Fall-Check**: Sie prüfen einen Fall mit den vier Fragen.",
            "Zum Schluss machen Sie das **Quiz** mit 12 Fragen zum ganzen Fachtext. "
            "Es wird erst freigeschaltet, wenn der Fall-Check erledigt ist.",
            "**Freiwillig:** Im ZP-Training (Seite 4) schreiben Sie eine Prüfungsantwort selbst.",
        ], "decimal")
        + d.p_xml("**Erst lesen, dann tippen:** Bei zu vielen Fehlern gibt es eine Lesepause und neue Aufgaben. "
                  "Ihr Zwischenstand bleibt gespeichert, auch wenn Sie das Handy weglegen.", size=10, before=60)
    )
    d.qr_task(qr[""], "Start: Anmelden und Übersicht", ["Hier sehen Sie auch jederzeit, was Sie schon erledigt haben."], KURZ)
    d.qr_task(qr["1/"], "Fall-Check: Herr Kowalski",
              ["Nach dem Lesen: ein Fall, Schritt für Schritt mit den vier Fragen geprüft (ca. 10 Minuten)."], f"{KURZ}1/")
    d.qr_task(qr["abschluss/"], "Quiz: 12 Fragen zum Fachtext",
              ["Höchstens 3 Fehler. Wird freigeschaltet, wenn der Fall-Check erledigt ist."], f"{KURZ}abschluss/")
    d.p("**Lernziele:** Nach diesem ILS-Auftrag können Sie …", after=40, keep=True)
    d.bullets([
        "erklären, wie der Glaube einem Menschen helfen und wie er ihn belasten kann,",
        "mit den vier Fragen (TEAM) beurteilen, ob der Glaube eher eine Ressource oder eine Belastung ist,",
        "beschreiben, was Pflegende tun – wenn der Glaube hilft und wenn er belastet.",
    ])

    # ================================================================ Seite 2–3: Fachtext
    fachtext(d)

    # ================================================================ Seite 4: freiwillig
    d.h1("Freiwillig: ZP-Training", page_break=True)
    kasten = (f'<w:p>{d.ppr(0, 40, keep=True)}{d.image_run(VORLAGE / "icon_stift.png", 0.55)}{d.runs("  ZP-Training (freiwillig)", bold=True)}</w:p>'
              + d.p_xml("Die Prüferin fragt: „Beurteilen Sie mit einer der vier Fragen, ob der Glaube für Frau / Herrn … eher eine "
                        "Ressource oder eine Belastung ist.“", after=40, keep=True)
              + d.p_xml("Denken Sie an einen Menschen aus Ihrem Praxiseinsatz (nur mit Anfangsbuchstaben, z. B. Frau M.). "
                        "**Beurteilen Sie** mit einer der vier Fragen, ob der Glaube für ihn eher eine **Ressource** oder eine "
                        "**Belastung** ist. Begründen Sie mit einem Beispiel aus seinem Alltag. "
                        "(Keine Religion? Was gibt ihm Trost und Kraft?)", after=40, keep=True)
              + d.p_xml("Schreiben Sie 2–3 Sätze. Am Ende des Fall-Checks können Sie am Handy mit einer Musterantwort vergleichen.",
                        size=9, color="404040", after=0, keep=True))
    d.add(d.table_xml([d.cell(kasten, TABLE_W, "FFF4E8")], [TABLE_W], "B4572A", 8, cant_split=True))
    d.add(schreiblinien(d, 20))
    d.p(f"**Rückmeldung gewünscht?** Schicken Sie ein Foto Ihrer Antwort an **{MAIL}** "
        f"mit dem Betreff **„ILS Glaube“** (freiwillig).", size=10, before=80)
    d.p("**Tipp:** In der Zwischenprüfung fragt die Prüferin nach dem Menschen aus Ihrer **praktischen Prüfung**. "
        "Achten Sie dort auch darauf, welche Rolle der Glaube für ihn spielt.", size=10)

    fuss = d.work / "word/footer1.xml"
    fuss.write_text(fuss.read_text(encoding="utf-8").replace("KB I · Regelkreis &amp; sicheres Handeln · Seite ",
                                                             "ILS Glauben einschätzen · Seite "), encoding="utf-8")
    AUS.mkdir(exist_ok=True)
    out = d.save(AUS / "ILS_Glauben_einschaetzen_AB.docx")
    print("geschrieben:", out)
    subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", str(AUS), str(out)], check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=180)
    print("PDF:", out.with_suffix(".pdf"))


if __name__ == "__main__":
    build()
