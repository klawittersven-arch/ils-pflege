# ILS-Aufträge Pflege – interaktive Übungen

Übungsseiten zu ILS-Aufträgen der Pflegeausbildung (Karoline-Breitinger-Schule, Klassen 3BFP2/1 und 3BFP2/2).
Die Seiten werden über GitHub Pages veröffentlicht und über QR-Codes auf den gedruckten Arbeitsblättern aufgerufen.

- `dk/`, `spk/` – ILS-Aufträge „Transurethraler Dauerkatheter“ und „Suprapubischer Katheter“ (2026, mit Bausteinen
  und persönlicher ID per E-Mail; **ohne** Server – daran hat sich nichts geändert)
- `drainage/` – ILS-Auftrag „Wunddrainagen: Redon- und Robinson-Drainage“ (Lernmodus, 5 Übungen + Abschlussquiz)
- `me/` – ILS-Auftrag „Materialentfernung und pflegerische Nachsorge“ (Lernmodus, 5 Übungen + Abschlussquiz)
- `glaube/` – ILS-Auftrag „Glaube als Ressource oder Belastung“ (ETH, nur 3BFP2/1, Pflicht und relevant für die mündliche
  Zwischenprüfung: zweiseitiger Fachtext auf Pflegias-Niveau auf dem Blatt, am Handy nur ein Lesequiz – 10 von 20 Fragen,
  aus jeder Gruppe eine, zufällige Reihenfolge, höchstens 2 Fehler; keine ILS-Challenge; Inhalte in `tools/glaube_inhalt.py`)
- `arbeitsblatt/` – Arbeitsblätter (Word + PDF) und Lehrkraft-Informationen zu den beiden neuen Aufträgen
- `probe/` – Probe-Auftrag zum Testen der Anmeldung (zeigt alle Aufgabentypen)
- `lehrkraft/` – Lehrkraft-Übersicht: Wer hat welche Übung erledigt? (mit Passwort, nirgends verlinkt)
- `assets/` – gemeinsames Design, Quiz-Logik (`ils.js`), Anmeldung (`ils-konto.js`), Auftragsliste (`auftraege.js`)
- `worker/`, `wrangler.jsonc` – Cloudflare-Worker (Server) für die Anmeldung und den Fortschritt
- `tools/` – Skripte, die Seiten, Grafiken und Arbeitsblätter erzeugen
- `tests/` – automatischer Ende-zu-Ende-Test (Playwright, lokaler Worker)

---

## ILS mit Anmeldung (ab November 2026)

Statt Bausteine abzuschreiben und eine ID per E-Mail zu schicken, melden sich die SuS **einmal pro Gerät** an:
Klasse antippen, Namen antippen, Geburtstag. Danach wird jede bestandene Übung automatisch eingetragen.
Auf **`/lehrkraft/`** sehen Sie eine Tabelle: wer welche Übung wann erledigt hat, wer abgeschlossen hat,
wer noch nie angemeldet war.

- **Anmeldung (seit 28.11.2026 mit Namensauswahl):** Nach dem Antippen der Klasse zeigt das Handy die Namen der Klasse
  („Vorname N.“, alphabetisch); die SuS tippen ihren Namen an und geben ihren Geburtstag ein. Fehlt ein Name, sehen sie
  es sofort („Ihr Name fehlt? … Lehrkraft Bescheid sagen“). Liefert der Server keine Namensliste (ältere Server-Fassung),
  erscheint wie früher das Feld für den Vornamen. Für dieses Vornamen-Feld gilt: Der Geburtstag wird mit der Klassenliste abgeglichen. Beim Vornamen genügt der richtige
  Anfangsbuchstabe **eines** eingetragenen Vornamens (Schreibvarianten wie „Mohamed/Mohammed“ stören nicht;
  seit 28.11.2026 klappt auch der Rufname, z. B. „Lea“ bei „Kim Lea V.“ oder „Joy“ bei „Ada Joy O.“).
  Haben zwei Personen einer Klasse denselben Geburtstag, entscheidet zuerst der erste Vorname, dann die weiteren.
  Test: `node tests/vornamen.test.js`.
- **Ohne Internet** bleibt das Ergebnis auf dem Handy und wird automatisch nachgereicht.
- **Abschlussquiz** wird erst freigeschaltet, wenn alle Übungen erledigt sind.
- **Schutz (seit 28.11.2026 auch pro Gerät/Netz):**
  - 5 falsche Geburtstage für **denselben Namen** von einem Internet-Anschluss in 1 Stunde → dieser Name von diesem
    Anschluss aus 1 Stunde gesperrt (alle anderen Namen und Anschlüsse nicht betroffen; eine richtige Anmeldung setzt den Zähler zurück).
  - 20 Fehlversuche von **einem Internet-Anschluss** in 10 Minuten → von dort 10 Minuten keine neuen Anmeldungen
    (bereits angemeldete Handys merken nichts). Achtung: Im Schul-WLAN teilen sich alle Handys einen Anschluss.
  - 40 falsche Anmeldungen in einer Klasse innerhalb von 10 Minuten → diese Klasse 10 Minuten gesperrt
    (greift erst, wenn viele verschiedene Anschlüsse es versuchen – ein einzelner Störer erreicht die Grenze nicht mehr).
  - Lehrkraft-Seite: 10 falsche Passwörter in 15 Minuten → Lehrkraft-Seite 15 Minuten gesperrt.
  - Test: `node tests/sperre.test.mjs`.

### Einrichtung (einmalig, ca. 10 Minuten – wie bei Tetris und kb1-diabetes)

**1. Worker mit GitHub verbinden**

1. https://dash.cloudflare.com öffnen → links **Workers & Pages** → **Create** → **Import a repository**.
2. GitHub-Konto **klawittersven-arch**, Repository **ils-pflege** wählen
   (fehlt es: über „Configure GitHub App“ der Cloudflare-App Zugriff auf `ils-pflege` geben).
3. **Project name `ils-pflege`** (genau so), Build command leer, Deploy command `npx wrangler deploy`,
   Root directory `/` → **Deploy**.
4. Nach ca. 1 Minute zeigt https://ils-pflege.klawittersven.workers.dev
   `{"dienst":"ILS Pflege – Fortschritt","ok":true,"passwortGesetzt":false}`.

**2. Passwort für die Lehrkraft-Seite festlegen**

1. Im Cloudflare-Dashboard: **Workers & Pages → ils-pflege → Settings → Variables and Secrets → Add**.
2. Type **Secret**, Variable name **`LEHRKRAFT_PASSWORT`**, Value: ein Passwort Ihrer Wahl → **Deploy**.
3. Die Adresse oben zeigt jetzt `"passwortGesetzt":true`. Das Passwort steht nirgends im Code;
   ändern können Sie es jederzeit an derselben Stelle.

**3. Klassenliste eintragen**

1. https://klawittersven-arch.github.io/ils-pflege/lehrkraft/ öffnen, mit dem Passwort anmelden.
2. Unten **Verwaltung → Klassenliste einfügen**: eine Zeile pro Person
   `Klasse;Vorname N.;TT.MM.JJJJ` (z. B. `3BFP2/1;Lena M.;05.09.2004`) → **Übernehmen**.
   Spalten aus Excel (mit Tabulator) gehen auch. Rufnamen gehören mit in den Vornamen
   (z. B. `3BFP2/2;Ada Joy O.;…`) – dann klappt die Anmeldung mit beiden.
3. **Die Klassenliste gehört nie in dieses Repository** – es ist öffentlich.

**4. Testen:** https://klawittersven-arch.github.io/ils-pflege/probe/ am Handy öffnen, anmelden, Probe-Übungen
lösen – auf der Lehrkraft-Seite erscheint der Haken (Auftrag „Probe-Auftrag“ wählen).

### Im Alltag (Lehrkraft-Seite)

- **ILS-Auftrag** und **Klasse** oben wählen. Die Seite aktualisiert sich alle 30 Sekunden.
- **Klick auf ein Feld** trägt eine Übung von Hand ein (z. B. analog vorgezeigt) oder entfernt den Haken.
- **„Wer fehlt noch?“** → fertiger Text mit allen Namen, die noch nicht abgeschlossen haben (z. B. für die PPT).
- **„Excel-Datei (CSV)“** → Tabelle mit Datum je Übung und Quiz-Punkten.
- **Verwaltung:** Personen nachtragen (einfach eine Zeile importieren), alle Geräte einer Person abmelden
  (verlorenes Handy), Person löschen, Fortschritt eines Auftrags löschen, **alles löschen**
  (z. B. am Schuljahresende). Automatisch gelöscht wird nichts.

### Datenschutz

- **Namensauswahl ist öffentlich (Entscheidung der Lehrkraft vom 28.11.2026):** Die Anzeigenamen („Vorname N.“) jeder Klasse
  kann jeder abrufen, der eine ILS-Seite öffnet oder `GET /api/namen?klasse=…` aufruft – ohne Passwort. Geburtsdaten,
  Prüfwerte und Fortschritt sind weiterhin nicht öffentlich. Wer einen Namen antippt, muss das Geburtsdatum kennen; nach
  5 Fehlversuchen ist dieser Name vom selben Internet-Anschluss aus 1 Stunde gesperrt (siehe „Schutz“).
- **Sperre pro Gerät/Netz:** Dafür wird die Internet-Adresse nicht gespeichert, nur ein Prüfwert (HMAC mit dem geheimen
  Schlüssel, gekürzt) mit Zeitpunkt und Anzahl der Fehlversuche. Ein Alarm des Servers löscht diese Zähler, sobald ihr
  Zeitfenster abgelaufen ist (spätestens etwa 75 Minuten nach dem ersten Fehlversuch). Die Lehrkraft-Seite zeigt sie nicht.
- Gespeichert werden (beim Cloudflare-Worker, in einem „Durable Object“): Klasse, Anzeigename („Vorname N.“),
  ein **Prüfwert** des Geburtsdatums (HMAC-SHA-256 mit einem geheimen Schlüssel, der den Server nie verlässt –
  das Datum selbst wird nicht gespeichert), Zeitpunkt der ersten Anmeldung und welche Übung wann bestanden wurde
  (beim Abschlussquiz mit Punktzahl). **Einzelne Antworten werden nicht personenbezogen gespeichert.**
- **Anonyme Fehlerstatistik (seit 17.11.2026):** Nach jeder Aufgabe meldet das Handy, ob sie gelöst wurde, wie viele
  Fehler es gab und welche falschen Antworten getippt wurden (als Kennung, z. B. „Begriff 2 → Spalte S“). Der Server
  addiert das nur zu Summen je Aufgabe (`stat:<ils>:<schritt>`), **ohne Person, Klasse oder Zeitpunkt der einzelnen Antwort**.
  Senden dürfen nur angemeldete Geräte (damit niemand Fantasiezahlen schickt). Lehrkraft-Seite: **📊 Schwierige Aufgaben**
  (mit Klartext der Aufgaben, den die Seite aus den Übungsseiten liest), „Statistik zurücksetzen“; „Fortschritt eines
  Auftrags löschen“ und „Alles löschen“ löschen sie mit. Ändert man eine Aufgabe, beginnt ihre Zählung neu.
  Test: `node tests/statistik.test.js`.
- Lesen kann nur, wer das Lehrkraft-Passwort kennt. Cloudflare-Protokolle sind abgeschaltet.
- Hinweis: Die Haken werden vom Handy gemeldet. Wer sich mit Technik auskennt, könnte einen Haken auch ohne
  Übung setzen – wie früher beim Weitergeben von Bausteinen. Für ILS-Aufträge ist das vertretbar.

### Einen neuen ILS-Auftrag anlegen

1. In `assets/auftraege.js` einen Eintrag ergänzen (`id`, `titel`, `pfad`, `schritte` – der letzte Schritt
   mit `abschluss: true`).
2. Seiten anlegen (Vorlage: `probe/`):
   - Übersicht: `ILSKonto.uebersicht({ mount: '#app', ils: 'drainage' })`
   - Übung: `ILSKonto.uebung({ mount: '#app', ils: 'drainage', schritt: '1', questions: [...], pass: 1.0, intro: '…' })`
   - Abschluss: `ILSKonto.abschluss({ mount: '#app', ils: 'drainage', schritt: 'quiz', fragen: () => [...], pass: 0.8 })`
   Fragetypen: siehe Kommentar in `assets/ils.js` (mc, tf, select, order, errors).
3. Die Lehrkraft-Tabelle bekommt die Spalten automatisch.

### Tests

```
(cd worker && npm install)
node tests/ablauf.test.js            # 59 Prüfungen; Bildschirmfotos: BILDER=/pfad node tests/ablauf.test.js
node tests/vornamen.test.js          # Namensauswahl, Anmeldung mit Rufnamen / weiteren Vornamen, gleicher Geburtstag
node tests/sperre.test.mjs           # Sperre pro Name/Netz, Aufräumen, Meldungen (ohne wrangler)
```

Der Test startet den Worker lokal (`wrangler dev`) mit erfundenen Namen und prüft Import, Anmeldung,
Schreibvarianten, Übungen, Sperre des Abschlussquiz, Offline-Nachreichen, Lehrkraft-Tabelle, „Wer fehlt noch?“,
CSV, Haken von Hand, Abmelden, Löschen, Sperren nach Fehlversuchen und dass DK/SPK unverändert laufen.

---

## DK und SPK (Bausteine + ID, ohne Server)

Die Lösungswörter (Bausteine) liegen nicht in diesem Repository.

```
python3 tools/grafiken.py                 # Grafiken (SVG)
python3 tools/seiten.py                   # Übungsseiten (braucht tools/bausteine.json)
python3 tools/ab_dk.py VORLAGE.docx AB.docx
```

---

## Lernmodus (assets/ils-lern.js) – Schutz gegen Raten und Durchklicken

Neue ILS-Übungen laufen im Lernmodus (`ILSLern.uebung({...})`, Beispiel: `probe/`, erzeugt mit `tools/probe_bau.py`):

- **Eine Aufgabe nach der anderen**, sofortige Rückmeldung mit Erklärung. Pro Durchgang werden Aufgaben aus einem
  größeren Pool gezogen (Varianten über `gruppe`, feste über `fest`).
- **Fehlerbudget** (Standard 4 ❤️): Beim 5. Fehler (Abschlussquiz: beim 3.) Lesepause von 30 s mit Hinweis auf
  die Stellen im Arbeitsblatt, danach Neustart mit neu gezogenen Aufgaben. Jeder Fehlklick zählt – auch bei der
  Reihenfolge, im Lückentext und beim Bild. **Beim Sortieren zählt je Begriff nur der erste Fehlklick** (weitere Versuche
  beim selben Begriff kosten kein Herz) – sonst kostet ein unsicherer Begriff bei vier Spalten bis zu drei Herzen.
- **Tempo-Kontrolle (seit 17.11.2026 gelockert):** Jede Aufgabe hat eine Lesezeit: 0,8 s + 0,1 s je Wort (≈ 600 Wörter/Minute,
  schnelles Lesen), höchstens 6 s; gezählt werden Frage und Antwortmöglichkeiten, beim Lückentext nur der Text bis zur
  ersten Lücke. Folgeschritte (nächster Begriff, Begründung): 0,3 s + 0,06 s je Wort.
  - **Richtige Antworten zählen immer**, auch wenn sie vor Ablauf der Lesezeit kommen – schnelle Leser werden nicht ausgebremst.
  - **Schnell und falsch** (vor Ablauf der Lesezeit) = geraten: zählt als Fehler **und** gibt eine Warnung.
  - **Unmöglich schnell** (unter 35 % der Lesezeit): zählt nicht, Warnung („Langsam!“) – Schutz gegen Durchklicken.
  - Nach 3 Warnungen 15 s Lesepause, danach geht es weiter (kein Neustart): mit derselben Aufgabe bzw. – wenn die
    3. Warnung bei einer abgeschlossenen Aufgabe kam – mit der nächsten. Test: `node tests/tempo.test.js`.
  - Die Challenge hat weiterhin keine Lesezeit.
- **Feste Reihenfolge der Antworten** (`behalten`) nur, wenn die richtige Antwort dann nicht immer oben steht (prüft der Inhaltstest).
- **Nach einem Fehler** bleibt die Erklärung 4 Sekunden stehen, bevor „Weiter“ geht.
- **Sortieren ohne Muster:** Die Begriffe werden zufällig gemischt, durchschaubare Reihenfolgen werden aber verworfen
  (bei zwei Kategorien kein ständiges Links-rechts-Wechseln und nicht „erst alle links, dann alle rechts“; nie mehr als
  3 Begriffe derselben Kategorie hintereinander). Gilt auch in der Challenge; der Inhaltstest prüft es je Aufgabe.
- **Antwortlängen:** Die richtige Antwort ist höchstens 20 % länger als die längste falsche und je Auftrag in höchstens
  40 % der Fälle die längste (bzw. kürzeste) – Prüfung: `python3 tools/laengen_check.py` und Inhaltstest.
- **Zwischenstand** (aktuelle Aufgabe, Fehler, laufende Lesepause, Schreibzeit) bleibt auf dem Gerät gespeichert.
- **Examens-Training** (optional `schreiben`, mit `muster` = Musterantwort mit konkretem Fallbezug, die vor der
  Checkliste erscheint): Schreibauftrag auf Papier mit Mindestzeit (`minSek`, in beiden Aufträgen 30 s), danach Checkliste
  (Erwartungshorizont) zum Selbstabhaken, Hinweis auf Eigenverantwortung und E-Mail an die Lehrkraft mit Betreff.
- **Abschlussquiz** (`abschluss: true`): erst nach allen Übungen – das prüft auch der Server.
- **Lehrkraft-Tabelle:** ⚠n = Neustarts wegen Fehlern, ⏳n = Tempo-Warnungen (unmöglich schnell oder schnell und falsch), ✍x/y = selbst abgehakte Punkte im Examens-Training.

Aufgabentypen: `wahl`, `rf` (mit Begründung), `mehrfach`, `reihe`, `sortieren` (auch PESR, Ampel), `zahl`,
`luecke`, `bild` (Stellen im SVG antippen), `dialog` (Fallentscheidung oder Gespräch) – Felder siehe Kopf von
`assets/ils-lern.js`. Lückentext: `tausch: [["Datum", "Uhrzeit"]]` für Wörter, deren Reihenfolge egal ist („Datum und
Uhrzeit“ = „Uhrzeit und Datum“). Bild: `auch: ["nagel"]` an einem Ziel für weitere Stellen, die ebenfalls richtig sind.
Zahl: Es zählt die letzte Zahl der Eingabe („125 - 90 = 35“ → 35).

### Vorschau für Lehrkräfte (`?vorschau`, seit 20.12.2026)

Jede ILS-Seite lässt sich ohne Anmeldung ansehen und durchspielen, so wie die SuS sie sehen – z. B.
`https://klawittersven-arch.github.io/ils-pflege/glaube/?vorschau`. Dann wird **nichts** an den Server geschickt und
nichts dauerhaft gespeichert: Fortschritt und Zwischenstand stehen nur in diesem Browser-Tab (sessionStorage) und sind
beim Schließen weg. Oben steht eine gelbe Leiste „Vorschau für Lehrkräfte“ mit „Vorschau beenden“. Der Modus gilt im
selben Tab auch für die weiteren Seiten (Übungen, Abschlussquiz). Wer einen QR-Code scannt, öffnet einen neuen Tab
ohne `?vorschau` – für die SuS ändert sich nichts. Die Lehrkraft-Tabelle zeigt in der Vorschau nichts an.
Mit `?vorschau&alle` an einer Übungs- oder Quizseite (z. B. `glaube/abschluss/?vorschau&alle`) laufen alle Aufgaben des Pools
in Pool-Reihenfolge durch – Fehler werden gezählt, aber ohne Neustart (Testdurchlauf für Lehrkräfte).

### Glaube als Ressource oder Belastung (ETH, Dezember 2026)

```
python3 tools/glaube_bau.py <version>   # Smartphone-Seiten glaube/… (auch in tools/alles_bauen.py)
python3 tools/ab_glaube.py              # Fachtext-Blatt (2 Seiten) → arbeitsblatt/ILS_Glauben_einschaetzen_AB.docx/.pdf (QR-Code mit assets/qr.js, ohne Internet)
node tests/inhalt.test.js glaube
```

- Übung 3 ist ein **ZP-Training**: Das Schreibfeld nutzt die optionalen Felder `name`, `imPruefung`, `aufPruefung` von
  `schreiben` (Standard bleibt „Examens-Training“ / „im Examen“ – Drainage und Materialentfernung sehen unverändert aus).
- Die Startseite des Workers (`/`) nennt jetzt auch die bekannten Aufträge (`auftraege`) – so sieht man nach dem
  Hochladen, ob der Worker die neue `assets/auftraege.js` schon kennt.

### Neu erzeugen (Wunddrainagen und Materialentfernung)

```
python3 tools/grafiken_drainage.py && python3 tools/grafiken_me.py   # nur wenn sich Grafiken ändern
python3 tools/alles_bauen.py                                         # alle Smartphone-Seiten + assets/version.json
python3 tools/ab_drainage.py && python3 tools/lehrkraft_drainage.py  # Arbeitsblatt + Lehrkraft-Info
python3 tools/ab_me.py && python3 tools/lehrkraft_me.py
node tests/inhalt.test.js            # spielt jede Aufgabe aller Pools einmal durch
node tests/tempo.test.js             # Tempo-Kontrolle: richtig zählt, schnell + falsch = Warnung
```

Die Inhalte stehen in `tools/drainage_inhalt.py` und `tools/me_inhalt.py`. Mit (⚑) markierte Stellen stammen nicht aus
Pflegias (Standardwissen) – die Markierung ist für die SuS unsichtbar und in den Lehrkraft-Informationen aufgelistet.
`tools/alles_bauen.py [version]` setzt in allen Seiten dieselbe Version (Cache-Bremse, ohne Angabe Datum + Uhrzeit) und
schreibt sie nach `assets/version.json`. **Selbst-Aktualisierung:** Offene Seiten auf den Handys fragen beim Öffnen und
beim Zurückholen des Tabs (höchstens einmal pro Minute) `assets/version.json` ab und laden sich bei einer neueren
Fassung einmal selbst neu – der Zwischenstand bleibt erhalten. Test: `node tests/version.test.js`.

## ILS-Challenge (Highscore) – nach dem Abschlussquiz

Wer das Abschlussquiz bestanden hat, kann freiwillig die **ILS-Challenge** spielen (`drainage/challenge/`, `me/challenge/`),
beliebig oft – wie die Klausur-Challenge der Lernkarten:

- **20 Aufgaben** aus allen Übungen des Auftrags (je Übung 3, aus dem Abschlussquiz 5), zufällige Reihenfolge.
  Aufgaben, die das Arbeitsblatt brauchen (Drainageprotokoll, Anordnung), sind ausgenommen.
- **Punkte:** 150 je Aufgabe, bei mehrschrittigen Aufgaben anteilig (jeder Fehlklick kostet, beim Sortieren nur der erste je Begriff). **Zeitbonus** bis 750 Punkte,
  sinkt in 15 Minuten linear auf 0 und zählt nur anteilig zu den richtigen Antworten. Die **Zeit misst der Server**;
  ein Durchgang unter 2 Sekunden je Aufgabe (40 s für 20 Aufgaben) wird nicht gewertet (Schutz gegen Manipulation).
  **Keine Mindest-Lesezeit** in der Challenge: Richtige Antworten zählen sofort – Tempo bringt Zeitbonus. Raten lohnt
  sich trotzdem nicht, weil falsche Antworten 0 Punkte bringen und der Bonus nur anteilig zu den richtigen zählt.
- **Lösungen erst am Ende**, dazu Punkte je Abschnitt (schwächster oben) mit Verweis aufs Arbeitsblatt.
- **Bestenliste je ILS-Auftrag und Klasse** mit Vorname + Initial (Top 10, eigener Platz). Es zählt das beste Ergebnis.
  In der Übersicht steht **von Anfang an** der Knopf „🏆 Highscore Ihrer Klasse ansehen“ (`challenge/#bestenliste`),
  nach dem Abschluss direkt unter dem Challenge-Knopf. Ansehen geht schon vor der Freischaltung, mitspielen erst danach.
- **Lehrkraft-Seite:** Spalte „🏁 Challenge“ (auch in der CSV) und **🏆 Siegerehrung** am Beamer: Treppchen 2 – 1 – 3,
  Plätze 4–12, Konfetti. Tasten **F** Vollbild, **R**/Leertaste nochmal, **Esc** schließen. Ohne gewählte Klasse wird sie zuerst abgefragt.
- „Fortschritt eines Auftrags löschen“, „Person löschen“ und „Alles löschen“ löschen auch die Challenge-Ergebnisse und Siegerwappen.
- Test: `node tests/challenge.test.js`

### Live-Rennen am Beamer

Für ILS im Klassenraum: Lehrkraft-Seite → ILS-Auftrag und Klasse wählen → **🏁 Live-Rennen**.

- Jede Person hat eine Bahn mit Namen: Start → Ü1 … Ü5 → 🏁 Ziel (Abschlussquiz). Die Figur rückt mit jeder erledigten
  Übung vor und auch **innerhalb** einer Übung: Das Handy meldet bei jedem Wechsel kurz den Stand
  (`POST /api/live` { ils, schritt, phase, i, n } – z. B. „Ü3 · Aufgabe 4/8“, „⏸ Lesepause“, „✍️ schreibt“).
  Aktualisierung alle 5 Sekunden; wer vorne liegt, rutscht nach oben (Überhol-Animation).
- **▶ Rennen starten** setzt die Uhr auf 0 (gespeichert nur im Browser der Lehrkraft, je Auftrag und Klasse; im Hintergrund läuft nichts). **⏹ Rennen beenden** setzt sie zurück. Gewertet werden
  nur Zieleinläufe ab dem Start; wer schon vorher fertig war, steht als „schon vorher fertig“ ohne Platz in der Liste.
- Jeder neue Zieleinlauf wird groß eingeblendet („Anna A. ist im Ziel – Platz 2!“) mit Konfetti; rechts die Zielliste.
- **🔟 Nur Top 10** (Taste T): nur die ersten 10 Bahnen, dafür größer; wer nach vorn kommt, gleitet ins Bild (Wahl wird im Browser gemerkt).
- **🏆 Siegerehrung Top 5**: Treppchen 2–1–3, dann Plätze 4 und 5, mit Zeit seit dem Start. Tasten: F Vollbild,
  R nochmal, Esc zurück/schließen.
- Speicher im Worker: `live:<ils>:<sid>` = { schritt, phase, i, n, um } (wird mit Person/Auftrag gelöscht).
- Test: `node tests/rennen.test.js`

### Siegerwappen

Wer ein Challenge-Ergebnis hat, darf mit dem Finger ein kleines **Siegerwappen** malen (je ILS-Auftrag eines, jederzeit neu malbar).
Es erscheint neben dem Namen in der Bestenliste der Klasse.

- Malfläche mit 9 Farben (Weiß = Radierer), 3 Strichstärken, Rückgängig, Neu. Gespeichert wird ein PNG mit 128 × 128 Pixeln
  (meist 3–15 KB). Der Server nimmt nur echte PNG-Bilder zwischen 32 und 128 Pixeln und bis ca. 30 KB an – kein Text, kein SVG.
  Ohne Internet wird das Wappen auf dem Handy gemerkt und beim nächsten Öffnen der Challenge-Seite gesendet.
- **Sofort sichtbar** für die Klasse (Vertrauen statt Vorabkontrolle). Die Lehrkraft-Seite zeigt neue Wappen an:
  Knopf **🛡️ Siegerwappen (2 neu)**, in der Tabelle „🛡️ neu“.
- **Galerie** (Knopf 🛡️ Siegerwappen): alle Wappen des gewählten Auftrags/der Klasse, neue zuerst. Je Wappen
  „✓ Angesehen“, „Löschen“ (Person kann neu malen) und „Vom Malen ausschließen“ (löscht alle Wappen der Person, kein neues möglich;
  „Wieder zulassen“ in der Galerie oder unter Verwaltung → Einzelne Person → „Siegerwappen: Malen aus/an“). In der Tabelle: 🚫.
- Die **🏆 Siegerehrung** am Beamer zeigt **nur Wappen, die Sie als angesehen markiert haben** – ein frisch gemaltes Bild
  landet also nie ungeprüft an der Wand.
- Speicher im Worker: `w:<ils>:<sid>` = { bild, um, gesehen }, `wsperre:<sid>`.

### Galeriegang (wöchentlich am Beamer)

Lehrkraft-Seite → **🖼️ Galeriegang** (neben „🛡️ Siegerwappen“): die Siegerwappen einer Klasse feierlich und groß.

- Samtvorhang mit Startkarte („4 Kunstwerke hängen in der Galerie, davon 1 neu“), dann öffnet sich der Vorhang und man
  „geht“ die Galeriewand entlang: ein Werk nach dem anderen im Scheinwerferlicht, in Gold-, Nussbaum- oder Silberrahmen
  mit Passepartout und Messing-Namensschild (Vorname N., ILS-Auftrag, Monat). Am Ende alle Werke im Saal mit
  „Danke an alle Künstlerinnen und Künstler!“.
- Gezeigt werden – wie bei der Siegerehrung – **nur Wappen, die Sie als angesehen markiert haben**, aus allen ILS-Aufträgen
  der gewählten Klasse (ohne gewählte Klasse wird sie zuerst abgefragt). Noch nicht freigegebene werden auf der Startkarte gezählt.
- **Nur die neuen:** Der Browser merkt sich, welche Werke in dieser Klasse schon gezeigt wurden; neu gemalte oder neu
  freigegebene Wappen tragen „✨ Neu“ und lassen sich allein zeigen – ideal für den wöchentlichen Stundenbeginn.
- Tasten: **← →** blättern, **Leertaste** Pause, **T** Tempo (langsam 9 s / normal 6,5 s / schnell 4 s je Werk),
  **G** alle Werke, **R** von vorn, **F** Vollbild, **Esc** schließen. Die Knöpfe blenden sich aus, wenn die Maus ruht.
- Test: `node tests/galerie.test.js`

---

## Quiz-Rennen im Klassenraum (z. B. „ABCDE-Rennen“) – Beamer + Handys, ohne Anmeldung

Für das Ende einer Stunde: Am Beamer **https://klawittersven-arch.github.io/ils-pflege/quiz-rennen/beamer/** öffnen.
QR-Code und Rennen stehen auf **demselben Bildschirm** – wer später kommt oder dessen Handy ausfällt, scannt einfach (neu).

- **Handy:** QR-Code scannen (oder `…/ils-pflege/quiz-rennen/` öffnen und den 4-stelligen Code eingeben), Vorname +
  Anfangsbuchstabe des Nachnamens eingeben (der Vorname allein reicht; gibt es ihn schon, fragt das Handy „Sind Sie das?“ –
  „Ja“ übernimmt die vorhandene Bahn, „Nein“ bittet um den Anfangsbuchstaben) → am Start warten (mit den Leitfragen) → Countdown 5-4-3-2-1 → Befunde zuordnen (A–E).
- **Regel:** Wer zuerst die eingestellten *richtigen Antworten hintereinander* schafft (5, 8, **10**, 12, 15 oder 20), ist im Ziel.
  **Ein Fehler → zurück auf 0**; das Handy zeigt die richtige Lösung, die Begründung und die Leitfrage („Weiter“ erst nach 3 s).
  Falsch beantwortete Befunde kommen nach 2–4 anderen Fragen wieder.
- **⏱ Zeitlimit** (Standard: an, am Beamer neben dem Ziel abschaltbar): kurze Befunde bis 20 Zeichen **3 Sekunden**,
  je weiteres Zeichen 0,08 s mehr (die längsten Sätze gut 6 s; `zeitLimit()` in worker/src/rennen.js). Auf dem Handy läuft
  ein Balken ab; zu langsam → wie ein Fehler zurück auf 0 mit Lösung. Am Beamer „⏱ zu langsam → 0“, in „Häufige Fehler“ getrennt gezählt.
- **Schutz gegen Raten:** Knöpfe erst nach einer kurzen Lesezeit frei („Erst lesen, dann tippen“); der Server prüft die
  Antworten selbst, die Lösung kommt erst nach der Antwort aufs Handy, Neuladen überspringt keine Frage.
- **Beamer:** Bahnen wie im ILS-Live-Rennen (Pixel-Schwester), bei einem Fehler blinkt die Bahn rot und die Figur läuft
  zurück zum Start; gelber Strich = beste Serie. Zieleinlauf mit Einblendung und Konfetti, **🏆 Siegerehrung** Top 5,
  **📊 Häufige Fehler** (anonym, für die Nachbesprechung: welcher Befund wie oft falsch und mit welchem Buchstaben verwechselt).
  ▶ Start / ⏹ Beenden / ▶ Neues Rennen (alle wieder auf 0, Namen bleiben). Name anklicken = Person herausnehmen.
  **🧹 Neue Klasse** löscht alles und erzeugt einen neuen QR-Code. Tasten: **F** Vollbild, **T** nur Top 10, **Q** QR klein/groß.
- **Wiedereinstieg:** Neuladen am selben Handy → gleiche Bahn. Neues Handy mit gleichem Namen → Rückfrage
  „Sind Sie das?“, „Ja“ übernimmt die Bahn mit ihrem Stand (ältere, noch zwischengespeicherte Handy-Seiten: Übernahme erst,
  wenn das alte Gerät seit 1 Minute still ist).
- **Datenschutz:** gespeichert werden nur „Vorname N.“ und der Spielstand, je Raum in einem eigenen Durable Object
  (`Rennen`, worker/src/rennen.js). Der Raum **löscht sich 3 Stunden nach der letzten Aktivität selbst**.
- **Fragen:** `assets/quiz-rennen-fragen.js` (liest nur der Server). Weitere Fragensätze dort ergänzen und am Beamer
  mit `…/quiz-rennen/beamer/?set=<id>` öffnen. Frage-Kennungen nie wiederverwenden (die Fehlerstatistik zählt je Kennung).
- **Einrichtung:** keine – der Worker bekommt die neue Klasse `Rennen` per Migration `v2` (wrangler.jsonc) beim nächsten Hochladen.
- Test (ohne wrangler, Worker in Node nachgebaut): `node tests/quiz-rennen.test.mjs` (Bilder: `BILDER=/pfad`).
