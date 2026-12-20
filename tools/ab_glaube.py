"""Arbeitsblatt (Infotext + QR-Codes + ZP-Training) für den ILS-Auftrag „Glauben einschätzen – Ressource oder Belastung? (TEAM)“.

ETH, 2. Ausbildungsjahr, ca. 45 Minuten, Pflicht und relevant für die mündliche Zwischenprüfung.
Aufruf: python3 tools/ab_glaube.py → arbeitsblatt/ILS_Glauben_einschaetzen_AB.docx (+ .pdf)
QR-Codes entstehen ohne Internet mit assets/qr.js (Node) und werden mit sharp in PNG umgewandelt.
Grundlage: ETH-Fragenkatalog der mündlichen ZP 2026/27 (R5, R6, R8) und Planungsdokument „Glauben einschätzen – TEAM“.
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


def build():
    qr = qr_codes(["", "1/", "2/", "3/", "abschluss/"])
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
        d.p_xml("So bearbeiten Sie diesen ILS-Auftrag (ca. 45 Minuten)", bold=True, after=60)
        + d.list_xml([
            "Scannen Sie den QR-Code **Start** und melden Sie sich an: Klasse antippen, Namen antippen, Geburtstag. "
            "Haben Sie sich schon bei einem anderen ILS angemeldet, sind Sie auf dem gleichen Handy noch angemeldet.",
            "Lesen Sie einen Abschnitt auf diesem Arbeitsblatt. Scannen Sie dann den QR-Code der **Übung** und lösen Sie die Aufgaben am Handy.",
            "Ihre Lehrkraft sieht automatisch, welche Übungen Sie erledigt haben.",
            "In Übung 3 schreiben Sie eine kurze Antwort selbst – in den Kasten **ZP-Training**.",
            "Zum Schluss machen Sie das **Abschlussquiz**. Es wird erst freigeschaltet, wenn alle Übungen erledigt sind.",
        ], "decimal")
        + d.p_xml("**Erst lesen, dann tippen:** Bei zu vielen Fehlern gibt es eine Lesepause und neue Aufgaben. "
                  "Ihr Zwischenstand bleibt gespeichert, auch wenn Sie das Handy weglegen.", size=10, before=60)
    )
    d.qr_task(qr[""], "Start: Anmelden und Übersicht", ["Hier sehen Sie auch jederzeit, welche Übungen Sie schon erledigt haben."], KURZ)
    d.table(
        ["Schritt", "Inhalt", "Zeit", "Erledigt"],
        [
            ["Start", "Am Handy anmelden", "5 Min.", "☐"],
            ["Abschnitt 1", "Die TEAM-Fragen  →  Übung 1", "10 Min.", "☐"],
            ["Abschnitt 2", "Glauben einschätzen  →  Übung 2", "15 Min.", "☐"],
            ["Abschnitt 3", "ZP-Training  →  Übung 3 und eine kurze Antwort selbst schreiben", "10 Min.", "☐"],
            ["Abschluss", "Abschlussquiz", "5 Min.", "☐"],
        ],
        [1500, 5560, 1000, 1000], size=10,
    )
    d.p("**Lernziele:** Nach diesem ILS-Auftrag können Sie …", after=40, keep=True)
    d.bullets([
        "die vier TEAM-Fragen nennen: Trost, Entscheidung, Angst, Medizin,",
        "mit den TEAM-Fragen beurteilen, ob der Glaube eines Menschen eine Ressource oder eine Belastung ist, und Ihre Antwort begründen,",
        "eine Prüfungsfrage dazu so beantworten, dass Sie volle Punkte bekommen.",
    ], after_last=80)

    # ================================================================ Abschnitt 1
    d.h2("Abschnitt 1: Die TEAM-Fragen", before=200)
    info = (d.p_xml("📖 Infotext: Glaube – Ressource oder Belastung?", bold=True, size=12, after=60, keep=True)
            + d.p_xml("Der Glaube kann einem Menschen **helfen** – dann ist er eine **Ressource** (eine Kraftquelle). "
                      "Er kann ihm aber auch **schaden** – dann ist er eine **Belastung**. Pflegende schätzen das mit vier Fragen ein. "
                      "Das Merkwort heißt **TEAM**:", after=60))
    zeilen = [
        ("T – Trost", "Gibt der Glaube **Trost und Kraft**?", "„Wenn ich bete, werde ich ruhig.“ → Ressource"),
        ("E – Entscheidung", "**Entscheidet** der Mensch **selbst**? Oder machen andere Druck, z. B. Familie oder Gemeinde?",
         "„Mein Sohn sagt, ich muss jeden Tag in die Kirche.“ → Belastung"),
        ("A – Angst", "Macht der Glaube **Angst** oder **Schuldgefühle**?", "„Gott straft mich mit dieser Krankheit.“ → Belastung"),
        ("M – Medizin", "Passt der Glaube zur **medizinischen Behandlung**? Oder hält er davon ab?",
         "„Zur Ärztin gehe ich nicht. Beten hilft mehr als Medizin.“ → Belastung"),
    ]
    breiten = [1900, 3700, 3220]
    kopf = "".join(d.cell(d.p_xml(t, bold=True, size=10, keep=True), w, "D9E2F3") for t, w in zip(["", "Die Frage", "Beispiel"], breiten))
    reihen = [kopf] + ["".join([d.cell(d.p_xml(a, bold=True, size=12), breiten[0], "FFFFFF", "center"),
                                d.cell(d.p_xml(b, size=10), breiten[1], "FFFFFF", "center"),
                                d.cell(d.p_xml(c, size=10, italic=True), breiten[2], "FFFFFF", "center")]) for a, b, c in zeilen]
    info += d.table_xml(reihen, breiten, "8EAADB", 6, header_row=True)
    info += d.p_xml("Lernen Sie die Fragen immer in dieser Reihenfolge: **T – E – A – M**.", size=10, before=60)
    d.box(info, fill="EEF3FA", border_color="2F5496", border_sz=8)
    d.box(d.p_xml("🔗 **Brücke:** Sie kennen die acht Prüffragen aus „Heilmittel oder Rauschgift?“. Vier davon stecken in TEAM: "
                  "**Zweck** → T · **Abhängigkeit** → E · **Nebenwirkungen** → A · **Wechselwirkungen** → M. "
                  "Für die Prüfung reichen die vier TEAM-Fragen.", size=10))
    d.qr_task(qr["1/"], "Übung 1: Die TEAM-Fragen", ["6 Aufgaben – Merkwort, Reihenfolge und die Brücke zu den Prüffragen."], f"{KURZ}1/")

    # ================================================================ Abschnitt 2
    d.h2("Abschnitt 2: Glauben einschätzen", before=240)
    d.p("**So gehen Sie vor:**", after=20, keep=True)
    d.add(d.list_xml([
        "Was sagt oder tut der Mensch?",
        "Welche TEAM-Frage passt?",
        "Urteil: Ressource oder Belastung – mit einer Begründung aus dem Fall.",
    ], "decimal"))
    d.space(4)
    d.table(["Der Glaube ist eine Ressource – Pflegende …", "Der Glaube ist eine Belastung – Pflegende …"], [[
        ["unterstützen den Glauben", "planen Ruhe und Zeit zum Beten ein", "bieten einen Besuch der Seelsorge an"],
        ["hören zu und werten den Glauben **nicht** ab", "bieten einen Besuch der Seelsorge an",
         "informieren bei Gefahr für die Gesundheit (M) **sofort die Ärztin**"],
    ]], [4530, 4530], size=10)
    d.p("**Menschen ohne Religion:** Fragen Sie: „Was gibt Ihnen Trost und Kraft?“ Das kann z. B. die Familie, Musik oder die Natur sein – "
        "auch das ist eine Ressource.", size=10, after=80)

    chat = (d.p_xml("🏥 Fall: Christin schreibt Jana", bold=True, size=12, after=40, keep=True)
            + d.p_xml("Sie kennen Christin schon: Nach der Reanimation von Frau Maler hat sie ihrer Freundin Jana viele Nachrichten geschrieben. "
                      "Christin ist **katholisch**. Ein paar Tage später schreibt sie Jana auch über ihren Glauben:", size=10, after=60, keep=True))
    nachrichten = [
        ("Do 19:30", "Gestern war ich in der Kirche und habe eine Kerze für Frau Maler angezündet. Danach war ich ganz ruhig. 🕯️"),
        ("Fr 23:10", "Vielleicht bestraft Gott mich, weil ich Frau Maler nicht richtig geholfen habe. 😔"),
        ("Sa 10:15", "Meine Oma sagt, ich muss jetzt jeden Tag beten. Ich will das aber selbst entscheiden."),
        ("Mo 17:40", "Wegen der Schlafprobleme gehe ich jetzt zu meiner Hausärztin. Der Pfarrer sagt: Ärztin und Beten – beides ist gut. 🙏"),
    ]
    cw = [1300, 7520]
    chat += d.table_xml(["".join([d.cell(d.p_xml(z, size=9, color="595959"), cw[0], "FFFFFF", "center"),
                                  d.cell(d.p_xml(t, size=10), cw[1], "E2F0D9", "center")]) for z, t in nachrichten], cw, "BFBFBF", 4)
    chat += d.p_xml("💬 **Leitfrage:** Hilft Christin ihr Glaube – oder belastet er sie?", before=80)
    d.box(chat, fill="F2F2F2")
    d.qr_task(qr["2/"], "Übung 2: Glauben einschätzen",
              ["6 Aufgaben – mit Christins Nachrichten und einer Fallentscheidung zu einer Patientin mit Diabetes."], f"{KURZ}2/")

    # ================================================================ Abschnitt 3
    d.h2("Abschnitt 3: ZP-Training", before=240)
    d.p("In der **mündlichen Zwischenprüfung** kann die Prüferin zum Beispiel fragen:", after=20, keep=True)
    d.bullets([
        "„Nennen Sie die vier Fragen, mit denen Pflegende prüfen, ob Glaube eine Ressource oder eine Belastung ist.“",
        "„Eine Patientin sagt: ‚Ich lasse das Insulin weg. Wenn ich fest glaube, macht Gott mich gesund.‘ "
        "Beurteilen Sie, ob der Glaube hier eine Ressource oder eine Belastung ist.“",
        "„Beurteilen Sie mit einer der vier Fragen, ob der Glaube für Frau / Herrn … eine Ressource oder eine Belastung ist.“ "
        "– gemeint ist der Mensch aus Ihrer **praktischen Prüfung**.",
    ], after_last=60)
    merke = (d.p_xml("❗ Die Prüferin sagt nicht „TEAM“.", bold=True, after=20, keep=True)
             + d.p_xml("Sie fragt nach den „vier Fragen“. Dann denken Sie selbst an das Merkwort.", size=10, after=80, keep=True)
             + d.p_xml("✅ So bekommen Sie volle Punkte:", bold=True, after=20, keep=True)
             + d.p_xml("**Urteil** (Ressource oder Belastung) + **passende TEAM-Frage** + **Begründung aus dem Fall**", size=10, after=40, keep=True)
             + d.p_xml("__Beispiel:__ Herr Aydın (80) liest jeden Morgen im Koran. Danach ist er ruhig. → „Für Herrn Aydın ist der Glaube eine "
                       "**Ressource**. Er gibt ihm **Trost und Kraft (T)**: Nach dem Lesen im Koran ist er ruhig.“", size=10, after=40)
             + d.p_xml("**Tipp:** Achten Sie in Ihrer praktischen Prüfung auch darauf, welche Rolle der Glaube für Ihren Menschen spielt.",
                       size=10, after=0))
    d.add(d.table_xml([d.cell(merke, TABLE_W, "FFFFFF")], [TABLE_W], "000000", 12))
    d.space(6)
    d.qr_task(qr["3/"], "Übung 3: ZP-Training",
              ["5 Aufgaben: Welche Antwort bekommt volle Punkte?", "Danach schreiben Sie selbst eine kurze Antwort (Kasten unten)."], f"{KURZ}3/")
    kasten = (f'<w:p>{d.ppr(0, 40, keep=True)}{d.image_run(VORLAGE / "icon_stift.png", 0.55)}{d.runs("  ZP-Training", bold=True)}</w:p>'
              + d.p_xml("Denken Sie an einen Menschen aus Ihrem Praxiseinsatz (nur mit Anfangsbuchstaben, z. B. Frau M.). "
                        "**Beurteilen Sie** mit einer TEAM-Frage, ob der Glaube für ihn eher eine **Ressource** oder eine **Belastung** ist. "
                        "Begründen Sie mit einem Beispiel aus seinem Alltag. (Keine Religion? Was gibt ihm Trost und Kraft?)", after=40, keep=True)
              + d.p_xml("Schreiben Sie 2–3 Sätze. Danach vergleichen Sie am Handy mit der Musterantwort.", size=9, color="404040", after=0, keep=True))
    d.add(d.table_xml([d.cell(kasten, TABLE_W, "FFF4E8")], [TABLE_W], "B4572A", 8, cant_split=True))
    d.add(schreiblinien(d, 20))

    # ================================================================ Abschluss
    d.h2("Abschluss", before=160)
    d.qr_task(qr["abschluss/"], "Abschlussquiz",
              ["Neuer Fall: Frau Hoffmann (84) im Pflegeheim. 8 Fragen, höchstens 2 Fehler.",
               "Das Quiz wird erst freigeschaltet, wenn alle 3 Übungen erledigt sind."], f"{KURZ}abschluss/")
    d.p(f"**Rückmeldung gewünscht?** Schicken Sie ein Foto Ihrer Antwort aus dem ZP-Training an **{MAIL}** "
        f"mit dem Betreff **„ILS Glaube“** (freiwillig).", size=10)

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
