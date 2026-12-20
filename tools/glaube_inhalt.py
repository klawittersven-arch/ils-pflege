"""Inhalte des ILS-Auftrags „Glauben einschätzen – Ressource oder Belastung? (TEAM)“ (ETH, 2. AJ, Übungen am Smartphone).

Fachliche Grundlage: ETH-Fragenkatalog der mündlichen Zwischenprüfung 2026/27 (Thema „Religion im Pflegealltag“,
Fragen R5, R6, R8) und das Planungsdokument „Glauben einschätzen – TEAM“ (Sven Klawitter, 12.12.2026).
Merkwort TEAM, immer in dieser Reihenfolge: T – Trost · E – Entscheidung · A – Angst · M – Medizin.
Die ZP-Fragen nennen TEAM nicht – die SuS sollen die Fragen trotzdem erkennen.
Leitfall: Christin (Auszubildende, katholisch) schreibt ihrer Freundin Jana – wie im AB „Krise erkennen“.
Neuer Fall im Abschlussquiz: Frau Hoffmann (84) im Pflegeheim.
"""

ABSCHNITT = {
    1: "Abschnitt 1 „Die TEAM-Fragen“",
    2: "Abschnitt 2 „Glauben einschätzen“",
    3: "Abschnitt 3 „ZP-Training“",
}

# Die vier TEAM-Fragen als Antwortmöglichkeiten (ähnlich lang, damit die Länge nichts verrät)
TT = "T – Gibt der Glaube Trost und Kraft?"
TE = "E – Entscheidet der Mensch selbst?"
TA = "A – Macht der Glaube Angst oder Schuld?"
TM = "M – Passt er zur medizinischen Behandlung?"

# ---------------------------------------------------------------- Übung 1: Die TEAM-Fragen
UEBUNG1 = [
    {"typ": "reihe", "fest": True,
     "frage": "Das Merkwort heißt <b>TEAM</b>. Bringen Sie die vier Fragen in die richtige Reihenfolge: T – E – A – M.",
     "schritte": ["Gibt der Glaube Trost und Kraft?", "Entscheidet der Mensch selbst?",
                  "Macht der Glaube Angst oder Schuldgefühle?", "Passt der Glaube zur medizinischen Behandlung?"],
     "erklaerung": "T – Trost, E – Entscheidung, A – Angst, M – Medizin. Lernen Sie die Fragen immer in dieser Reihenfolge."},
    {"typ": "luecke", "fest": True, "frage": "Ergänzen Sie das Merkwort TEAM.",
     "text": "T wie {{Trost}} · E wie {{Entscheidung}} · A wie {{Angst}} · M wie {{Medizin}}",
     "extra": ["Toleranz", "Ehrlichkeit", "Mitgefühl"],
     "erklaerung": "TEAM = Trost, Entscheidung, Angst, Medizin."},
    {"typ": "wahl", "gruppe": "begriff", "frage": "Der Glaube ist für einen Menschen eine <b>Ressource</b>. Was bedeutet das?",
     "optionen": ["Der Glaube hilft ihm und gibt ihm Kraft.",
                  "Der Glaube schadet ihm und macht sein Leben schwerer.",
                  "Der Mensch hat keinen Glauben und keine Religion.",
                  "Der Mensch muss seinen Glauben vor anderen verstecken."], "richtig": 0,
     "erklaerung": "Ressource = Kraftquelle: Der Glaube hilft dem Menschen. Das Gegenteil ist eine Belastung: Der Glaube schadet ihm."},
    {"typ": "wahl", "gruppe": "begriff", "frage": "Der Glaube ist für einen Menschen eine <b>Belastung</b>. Was bedeutet das?",
     "optionen": ["Der Glaube schadet ihm oder macht sein Leben schwerer.",
                  "Der Glaube hilft ihm und gibt ihm Trost und Kraft.",
                  "Der Mensch geht nicht mehr in die Kirche oder Moschee.",
                  "Der Mensch spricht mit niemandem über seinen Glauben."], "richtig": 0,
     "erklaerung": "Belastung: Der Glaube schadet dem Menschen, z. B. weil er Angst macht oder von der Behandlung abhält."},
    {"typ": "sortieren", "fest": True,
     "frage": "Brücke: Sie kennen die acht Prüffragen aus „Heilmittel oder Rauschgift?“. In welcher TEAM-Frage steckt die alte Prüffrage?",
     "kategorien": ["T – Trost", "E – Entscheidung", "A – Angst", "M – Medizin"],
     "elemente": [
         {"t": "Zweck – Wofür wird es genommen?", "k": 0, "warum": "Wofür ist der Glaube gut? Er gibt Trost und Kraft."},
         {"t": "Abhängigkeit – Macht es selbstständiger oder abhängiger?", "k": 1, "warum": "Entscheidet der Mensch selbst – oder bestimmen andere über ihn?"},
         {"t": "Nebenwirkungen – Was passiert außerdem?", "k": 2, "warum": "Eine schlimme „Nebenwirkung“ des Glaubens: Angst oder Schuldgefühle."},
         {"t": "Wechselwirkungen – Wie verträgt es sich mit anderem?", "k": 3, "warum": "Verträgt sich der Glaube mit der medizinischen Behandlung?"},
     ],
     "erklaerung": "Zweck → T, Abhängigkeit → E, Nebenwirkungen → A, Wechselwirkungen → M. Für die Prüfung reichen die vier TEAM-Fragen."},
    {"typ": "wahl", "gruppe": "welche", "frage": "Mit welcher TEAM-Frage prüfen Sie: Lässt ein Mensch wegen seines Glaubens ein Medikament weg?",
     "optionen": [TM, TT, TE, TA], "richtig": 0,
     "erklaerung": "M – Medizin: Passt der Glaube zur medizinischen Behandlung – oder hält er davon ab?"},
    {"typ": "wahl", "gruppe": "welche", "frage": "Mit welcher TEAM-Frage prüfen Sie: Machen die Familie oder die Gemeinde einem Menschen Druck?",
     "optionen": [TE, TT, TA, TM], "richtig": 0,
     "erklaerung": "E – Entscheidung: Entscheidet der Mensch selbst – oder machen andere Druck?"},
    {"typ": "wahl", "gruppe": "welche", "frage": "Mit welcher TEAM-Frage prüfen Sie: Hat ein Mensch Angst, dass Gott ihn bestraft?",
     "optionen": [TA, TT, TE, TM], "richtig": 0,
     "erklaerung": "A – Angst: Macht der Glaube Angst oder Schuldgefühle?"},
    {"typ": "rf", "aussage": "Für die Zwischenprüfung müssen Sie alle acht alten Prüffragen auswendig können.", "richtig": False,
     "begruendung": {"optionen": ["Es reichen die vier TEAM-Fragen. Sie prüfen das Wichtigste und sind leichter zu lernen.",
                                  "Es reichen zwei Fragen, nämlich „Dosis“ und „Reinheit“, denn darum geht es beim Glauben.",
                                  "Man braucht gar keine Fragen, weil Glaube in der Pflege keine Rolle spielt."], "richtig": 0},
     "erklaerung": "Lernen Sie die vier TEAM-Fragen: Trost, Entscheidung, Angst, Medizin."},
]

# ---------------------------------------------------------------- Übung 2: Glauben einschätzen
UEBUNG2 = [
    {"typ": "dialog", "fest": True, "stil": "chat",
     "frage": "Christin schreibt Jana über ihren Glauben. Ressource oder Belastung – und welche TEAM-Frage passt?",
     "knoten": [
         {"sprecher": "Christin", "text": "Gestern war ich in der Kirche und habe eine Kerze für Frau Maler angezündet. Danach war ich ganz ruhig. 🕯️",
          "frage": "Ressource oder Belastung? Welche Frage passt?",
          "optionen": [
              {"t": "Ressource – T: Der Glaube gibt ihr Trost und Kraft.", "richtig": True,
               "rueck": "Die Kerze in der Kirche beruhigt Christin. Der Glaube hilft ihr."},
              {"t": "Belastung – A: Der Glaube macht ihr Angst und Schuld.", "richtig": False,
               "rueck": "Christin wird ruhig – der Glaube hilft ihr. Das ist Trost, keine Angst."},
              {"t": "Belastung – E: Andere Menschen machen ihr Druck.", "richtig": False,
               "rueck": "Niemand zwingt sie. Sie geht selbst in die Kirche und wird dort ruhig."}]},
         {"sprecher": "Christin", "text": "Vielleicht bestraft Gott mich, weil ich Frau Maler nicht richtig geholfen habe. 😔",
          "frage": "Ressource oder Belastung? Welche Frage passt?",
          "optionen": [
              {"t": "Belastung – A: Der Glaube macht ihr Angst und Schuld.", "richtig": True,
               "rueck": "Christin hat Angst vor Strafe und fühlt sich schuldig. Hier belastet der Glaube sie."},
              {"t": "Ressource – T: Der Glaube gibt ihr Trost und Kraft.", "richtig": False,
               "rueck": "Angst vor Strafe gibt keinen Trost – sie belastet Christin."},
              {"t": "Belastung – M: Der Glaube passt nicht zur Behandlung.", "richtig": False,
               "rueck": "Um eine Behandlung geht es hier nicht. Christin hat Angst und Schuldgefühle."}]},
         {"sprecher": "Christin", "text": "Meine Oma sagt, ich muss jetzt jeden Tag beten. Ich will das aber selbst entscheiden.",
          "frage": "Ressource oder Belastung? Welche Frage passt?",
          "optionen": [
              {"t": "Belastung – E: Die Oma macht Druck, Christin will selbst entscheiden.", "richtig": True,
               "rueck": "Wenn andere Druck machen, ist der Glaube eine Belastung. Christin darf selbst entscheiden."},
              {"t": "Ressource – T: Jeden Tag beten gibt ihr sicher Trost und Kraft.", "richtig": False,
               "rueck": "Christin will nicht – sie spürt Druck von der Oma. Das ist eine Belastung."},
              {"t": "Ressource – M: Beten ist gut für die medizinische Behandlung.", "richtig": False,
               "rueck": "Es geht nicht um eine Behandlung, sondern darum, wer entscheidet."}]},
         {"sprecher": "Christin", "text": "Wegen der Schlafprobleme gehe ich jetzt zu meiner Hausärztin. Der Pfarrer sagt: Ärztin und Beten – beides ist gut. 🙏",
          "frage": "Ressource oder Belastung? Welche Frage passt?",
          "optionen": [
              {"t": "Ressource – M: Der Glaube passt zur Behandlung.", "richtig": True,
               "rueck": "Glaube und Medizin passen zusammen. Der Glaube hält Christin nicht von der Ärztin ab."},
              {"t": "Belastung – M: Der Glaube hält sie von der Ärztin ab.", "richtig": False,
               "rueck": "Im Gegenteil: Christin geht zur Ärztin, und der Pfarrer findet das gut."},
              {"t": "Belastung – E: Der Pfarrer entscheidet für sie.", "richtig": False,
               "rueck": "Der Pfarrer gibt nur einen Rat. Christin entscheidet selbst – und geht zur Ärztin."}]},
     ],
     "erklaerung": "Kerze → Ressource (T) · Strafe → Belastung (A) · Druck von der Oma → Belastung (E) · Ärztin und Beten → Ressource (M)."},
    {"typ": "sortieren", "fest": True, "frage": "Ist der Glaube hier eine <b>Ressource</b> oder eine <b>Belastung</b>?",
     "kategorien": ["Ressource 💪", "Belastung ⚠️"],
     "elemente": [
         {"t": "„Mit dem Rosenkranz in der Hand kann ich gut einschlafen.“", "k": 0, "warum": "T – Trost: Der Glaube beruhigt."},
         {"t": "„Gott liebt mich nicht mehr, weil ich nicht mehr in die Kirche kann.“", "k": 1, "warum": "A – Angst: Der Glaube macht Angst und Schuldgefühle."},
         {"t": "„Vor jeder Dialyse bete ich. Dann halte ich die Behandlung gut durch.“", "k": 0, "warum": "Der Glaube hilft bei der Behandlung – er passt dazu (M) und gibt Kraft (T)."},
         {"t": "„Meine Gemeinde sagt, ich darf nicht ins Krankenhaus.“", "k": 1, "warum": "E – Entscheidung: Andere machen Druck."},
         {"t": "„Wenn der Pfarrer mich besucht, habe ich wieder Mut.“", "k": 0, "warum": "T – Trost: Der Besuch gibt Kraft."},
         {"t": "„Die Tabletten lasse ich weg. Gott entscheidet, wann ich sterbe.“", "k": 1, "warum": "M – Medizin: Der Glaube hält von der Behandlung ab."},
     ],
     "erklaerung": "Der Glaube hilft (Trost, passt zur Behandlung) → Ressource. Er macht Angst, Druck oder hält von der Behandlung ab → Belastung."},
    {"typ": "dialog", "fest": True, "stil": "fall",
     "frage": "Fallentscheidung: Frau Ziegler (71) hat Diabetes Typ 2 und spritzt Insulin.",
     "knoten": [
         {"sprecher": "Frau Ziegler", "text": "„Ich lasse das Insulin weg. Wenn ich fest glaube, macht Gott mich gesund.“",
          "frage": "Ist der Glaube hier eine Ressource oder eine Belastung?",
          "optionen": [
              {"t": "eine Belastung – ohne Insulin ist sie in Lebensgefahr", "richtig": True,
               "rueck": "Ohne Insulin droht eine gefährliche Überzuckerung. Der Glaube schadet ihr hier."},
              {"t": "eine Ressource – der Glaube gibt ihr viel Hoffnung", "richtig": False,
               "rueck": "Hoffnung ist gut – aber hier hält der Glaube sie vom Insulin ab. Das ist lebensgefährlich."},
              {"t": "keins von beiden – Glaube ist ganz allein ihre Privatsache", "richtig": False,
               "rueck": "Ihr Leben ist in Gefahr. Pflegende müssen das einschätzen und handeln."}]},
         {"text": "Sie überlegen, welche TEAM-Frage hier am besten passt.", "frage": "Welche Frage passt?",
          "optionen": [
              {"t": "M – Medizin: Der Glaube passt nicht zur Behandlung.", "richtig": True,
               "rueck": "Der Glaube hält Frau Ziegler von der Behandlung ab."},
              {"t": "T – Trost: Der Glaube gibt ihr viel Trost und Kraft.", "richtig": False,
               "rueck": "Hier geht es um die Behandlung: Sie will das Insulin weglassen."},
              {"t": "E – Entscheidung: Ihre Familie macht ihr Druck.", "richtig": False,
               "rueck": "Von Druck durch die Familie steht nichts im Fall. Sie will das Insulin weglassen."}]},
         {"text": "Frau Ziegler sieht Sie fragend an.", "frage": "Was tun Sie?",
          "optionen": [
              {"t": "Zuhören, ihren Glauben nicht schlechtmachen und sofort die Ärztin informieren.", "richtig": True,
               "rueck": "Es besteht Lebensgefahr – die Ärztin muss es sofort wissen. Den Glauben werten Sie nicht ab."},
              {"t": "Ihre Entscheidung respektieren und nichts weiter tun – Glaube ist Privatsache.", "richtig": False,
               "rueck": "Bei Lebensgefahr dürfen Sie nicht schweigen: Informieren Sie sofort die Ärztin."},
              {"t": "Ihr sagen, dass Beten nichts bringt, und das Insulin trotzdem spritzen.", "richtig": False,
               "rueck": "Gegen ihren Willen spritzen dürfen Sie nicht, und Abwerten verletzt sie. Informieren Sie die Ärztin."}]},
     ],
     "erklaerung": "Glaube hält von der Behandlung ab → Belastung (M – Medizin). Pflegende werten den Glauben nicht ab und informieren sofort die Ärztin."},
    {"typ": "rf", "aussage": "Die Frage M – Medizin zeigt vor allem eine Gefahr: wenn der Glaube von der Behandlung abhält.", "richtig": True,
     "begruendung": {"optionen": ["Lässt jemand wegen seines Glaubens Medikamente oder die Ärztin weg, ist das eine Belastung.",
                                  "M fragt, ob der Mensch Medizin studiert hat und sich mit Medikamenten auskennt.",
                                  "M fragt nur, ob der Mensch im Krankenhaus oder im Pflegeheim behandelt wird."], "richtig": 0},
     "erklaerung": "M – Medizin: Hält der Glaube von der Behandlung ab, ist er eine Belastung. Dann informieren Pflegende die Ärztin."},
    {"typ": "wahl", "gruppe": "ohne", "frage": "Herr Lorenz sagt: „Mit Religion habe ich nichts zu tun.“ Welche Frage hilft Ihnen trotzdem weiter?",
     "optionen": ["„Was gibt Ihnen Trost und Kraft?“", "„Warum glauben Sie denn nicht an Gott?“",
                  "„Welche Religion hatten Ihre Eltern?“", "Keine – ohne Religion gibt es nichts zu fragen."], "richtig": 0,
     "erklaerung": "Auch ohne Religion hat jeder Mensch Kraftquellen, z. B. Familie, Musik oder Natur. Das sind seine Ressourcen."},
    {"typ": "mehrfach", "frage": "Für Herrn Wagner (85) ist der Glaube eine <b>Ressource</b>. Was können Pflegende tun? Wählen Sie <b>zwei</b> Antworten.",
     "optionen": ["Ruhe und Zeit zum Beten einplanen", "einen Besuch der Seelsorge anbieten",
                  "ihm erklären, dass Beten nicht hilft", "das Gebetbuch wegräumen, damit er sich schont"], "richtig": [0, 1],
     "erklaerung": "Ist der Glaube eine Ressource, unterstützen Pflegende ihn: Ruhe zum Beten, Seelsorge, Gottesdienst ermöglichen."},
    {"typ": "wahl", "gruppe": "druck",
     "frage": "Herr Demir (80): „Meine Tochter sagt, ich muss jeden Freitag in die Moschee – auch wenn ich zu schwach bin.“ Was passt?",
     "optionen": ["Belastung – E: Die Tochter macht Druck.", "Ressource – T: Die Moschee gibt Kraft.",
                  "Belastung – A: Er hat Angst vor Gott.", "Ressource – E: Er entscheidet selbst."], "richtig": 0,
     "erklaerung": "Herr Demir ist zu schwach, die Tochter macht Druck. Er entscheidet nicht selbst → Belastung (E – Entscheidung)."},
]

# ---------------------------------------------------------------- Übung 3: ZP-Training
UEBUNG3 = [
    {"typ": "wahl", "fest": True,
     "frage": "Die Prüferin fragt: „Nennen Sie die vier Fragen, mit denen Pflegende prüfen, ob Glaube eine Ressource oder eine Belastung ist.“ "
              "Welche Antwort bekommt <b>volle Punkte</b>?",
     "optionen": ["Trost, Entscheidung, Angst und Medizin.",
                  "Trost, Ehrlichkeit, Achtung und Mitgefühl.",
                  "Gebet, Kirche, Pfarrer und die Bibel.",
                  "Ressource, Belastung, Glaube, Religion."], "richtig": 0,
     "erklaerung": "Die Prüferin sagt nicht „TEAM“ – sie fragt nach den „vier Fragen“. Dann denken Sie selbst an TEAM: Trost, Entscheidung, Angst, Medizin."},
    {"typ": "wahl", "fest": True,
     "frage": "Die Prüferin fragt: „Eine Patientin sagt: ‚Ich lasse das Insulin weg. Wenn ich fest glaube, macht Gott mich gesund.‘ "
              "Beurteilen Sie, ob der Glaube hier eine Ressource oder eine Belastung ist.“ Welche Antwort bekommt <b>volle Punkte</b>?",
     "optionen": ["Belastung. Er passt nicht zur Behandlung (M – Medizin): Ohne Insulin droht Lebensgefahr. Ich informiere die Ärztin.",
                  "Ressource. Er gibt ihr Trost und Kraft (T – Trost): Sie hofft auf Heilung. Ich spreche das Insulin nicht mehr an.",
                  "Belastung. Andere machen Druck (E – Entscheidung): Ihre Gemeinde verbietet das Insulin. Ich rufe gleich den Pfarrer an.",
                  "Belastung, weil Glaube bei Krankheit immer schadet. Ich sage ihr, dass Beten nicht hilft, und spritze trotzdem."], "richtig": 0,
     "erklaerung": "Volle Punkte: Urteil (Belastung) + passende Frage (M – Medizin) + Begründung aus dem Fall (Lebensgefahr ohne Insulin). "
                   "Pflegende informieren die Ärztin, ohne den Glauben abzuwerten."},
    {"typ": "wahl", "fest": True,
     "frage": "Die Prüferin fragt: „Herr Albers (82) betet jeden Abend den Rosenkranz. Danach schläft er ruhig ein. "
              "Beurteilen Sie: Ist der Glaube für ihn eine Ressource oder eine Belastung?“ Welche Antwort bekommt <b>volle Punkte</b>?",
     "optionen": ["Ressource. Der Glaube gibt ihm Trost und Kraft (T – Trost): Nach dem Rosenkranz schläft er ruhig ein.",
                  "Ressource, weil Beten für alle Menschen gut ist und jeder alte Mensch einen festen Glauben braucht.",
                  "Belastung. Der Glaube macht ihm Angst (A – Angst): Er muss jeden Abend beten, sonst bestraft ihn Gott bestimmt.",
                  "Das kann man nicht beurteilen. Glaube ist Privatsache, darüber spricht man in der Pflege nicht."], "richtig": 0,
     "erklaerung": "Urteil + TEAM-Frage + Begründung aus dem Fall. „Beten ist für alle gut“ hat keinen Fallbezug, die Strafe steht nicht im Fall."},
    {"typ": "wahl", "fest": True,
     "frage": "Die Prüferin fragt nach Frau Kübler (79). Sie sagt: „Mit Religion habe ich nichts am Hut. Kraft geben mir meine Enkel und alte Schlager.“ "
              "Welche Antwort ist am besten?",
     "optionen": ["Sie hat keine Religion. Trost und Kraft (T) geben ihr die Enkel und Schlager – das ist ihre Ressource.",
                  "Ohne Religion kann man die vier Fragen nicht anwenden. Deshalb kann ich hier nichts dazu sagen.",
                  "Belastung. Ohne Glauben hat sie keine Ressourcen und braucht deshalb dringend die Seelsorge.",
                  "Belastung. Die Enkel machen Druck (E – Entscheidung), weil sie mit ihr Schlager hören wollen."], "richtig": 0,
     "erklaerung": "Auch Menschen ohne Religion haben Kraftquellen. Fragen Sie: „Was gibt Ihnen Trost und Kraft?“"},
    {"typ": "rf", "aussage": "In der Zwischenprüfung sagt die Prüferin immer das Wort „TEAM“.", "richtig": False,
     "begruendung": {"optionen": ["Die Frage nennt TEAM nicht – sie fragt z. B. nach den „vier Fragen“. Dann denken Sie selbst an TEAM.",
                                  "Das Merkwort ist in der Prüfung verboten. Wer TEAM sagt, bekommt dafür keine Punkte.",
                                  "Die Prüferin sagt immer TEAM, weil sonst niemand im Kurs die Frage richtig verstehen kann."], "richtig": 0},
     "erklaerung": "Erkennen Sie die Frage auch ohne das Wort TEAM. Das Merkwort hilft Ihnen beim Antworten."},
]

SCHREIBEN3 = {
    "name": "ZP-Training",
    "imPruefung": "in der Zwischenprüfung",
    "aufPruefung": "auf die Zwischenprüfung",
    "auftrag": "Denken Sie an einen Menschen aus Ihrem Praxiseinsatz (nur mit Anfangsbuchstaben, z. B. Frau M.). "
               "<strong>Beurteilen Sie</strong> mit einer TEAM-Frage, ob der Glaube für ihn eher eine Ressource oder eine Belastung ist. "
               "Begründen Sie mit einem Beispiel aus seinem Alltag. (Keine Religion? Was gibt ihm Trost und Kraft?)",
    "ort": "auf die Linien im Kasten „ZP-Training“ auf dem Arbeitsblatt (2–3 Sätze)",
    "minSek": 30,
    "punkte": [
        "Urteil: Ressource oder Belastung",
        "passende TEAM-Frage (Trost, Entscheidung, Angst oder Medizin)",
        "Begründung mit einem Beispiel aus dem Alltag des Menschen",
    ],
    "muster": [
        "**Beispiel 1:** Für Frau M. (85) ist ihr Glaube eine **Ressource**. Er gibt ihr **Trost und Kraft (T – Trost)**: "
        "Jeden Sonntag schaut sie den Gottesdienst im Fernsehen. Danach ist sie ruhig und zufrieden.",
        "**Beispiel 2:** Für Herrn K. (78) ist sein Glaube eher eine **Belastung**. Er macht ihm **Angst (A – Angst)**: "
        "Er sagt oft: „Gott bestraft mich mit dieser Krankheit.“",
        "**Beispiel 3 (ohne Religion):** Frau S. (90) glaubt nicht an Gott. **Trost und Kraft (T)** geben ihr ihr Garten und ihre Katze – das ist ihre **Ressource**.",
    ],
    "hinweis": "Tipp: In der Zwischenprüfung fragt die Prüferin nach dem Menschen aus Ihrer <strong>praktischen Prüfung</strong>. "
               "Achten Sie dort auch darauf, welche Rolle der Glaube für ihn spielt.",
}

# ---------------------------------------------------------------- Abschlussquiz: Frau Hoffmann (84)
RB_TEAM = ["Ressource · T", "Belastung · A", "Belastung · E", "Belastung · M"]

ABSCHLUSS = [
    {"typ": "wahl", "gruppe": "h1", "frage": "Frau Hoffmann: „Sonntags höre ich den Gottesdienst im Radio. Danach geht es mir gut.“ Was passt?",
     "optionen": RB_TEAM, "richtig": 0, "erklaerung": "Der Gottesdienst gibt ihr Trost und Kraft → Ressource (T)."},
    {"typ": "wahl", "gruppe": "h2", "frage": "Frau Hoffmann: „Ich habe Angst vor dem Sterben. Gott wird mich für meine Sünden bestrafen.“ Was passt?",
     "optionen": RB_TEAM, "richtig": 1, "erklaerung": "Der Glaube macht ihr Angst und Schuldgefühle → Belastung (A)."},
    {"typ": "wahl", "gruppe": "h3", "frage": "Frau Hoffmann: „Meine Herztabletten nehme ich nicht mehr. Gott holt mich, wann er will.“ Was passt?",
     "optionen": RB_TEAM, "richtig": 3, "erklaerung": "Der Glaube hält sie von der Behandlung ab → Belastung (M)."},
    {"typ": "wahl", "gruppe": "h4", "frage": "Frau Hoffmann: „Meine Nichte will, dass ich jeden Abend mit ihr in der Bibel lese. Ich bin aber so müde.“ Was passt?",
     "optionen": RB_TEAM, "richtig": 2, "erklaerung": "Die Nichte macht Druck, Frau Hoffmann entscheidet nicht selbst → Belastung (E)."},
    {"typ": "wahl", "gruppe": "h3", "frage": "Frau Hoffmann nimmt ihre Herztabletten nicht mehr, weil Gott sie holen soll, wann er will. Was tun Sie?",
     "optionen": ["Zuhören, ihren Glauben nicht abwerten und die Hausärztin informieren.",
                  "Ihr sagen, dass ihr Glaube falsch ist, und die Tabletten ins Essen mischen.",
                  "Nichts tun – das ist ihr Glaube, darüber spricht man in der Pflege nicht.",
                  "Sofort den Pfarrer anrufen, damit er ihr die Tabletten verordnet."], "richtig": 0,
     "erklaerung": "Gefahr für die Gesundheit: die Hausärztin informieren. Den Glauben nicht abwerten, nichts heimlich geben."},
    {"typ": "luecke", "frage": "Ergänzen Sie.",
     "text": "Hilft der Glaube einem Menschen, ist er eine {{Ressource}}. Schadet er ihm, ist er eine {{Belastung}}.",
     "extra": ["Religion", "Krise"], "erklaerung": "Ressource = Kraftquelle, Belastung = der Glaube schadet."},
    {"typ": "rf", "aussage": "Ist der Glaube für Frau Hoffmann eine Ressource, können Pflegende ihr z. B. einen Besuch der Seelsorge anbieten.", "richtig": True,
     "begruendung": {"optionen": ["Pflegende unterstützen den Glauben, wenn er hilft – z. B. mit Seelsorge oder Ruhe zum Beten.",
                                  "Seelsorge ist nur für Menschen, die bald sterben, und nicht für andere Bewohner.",
                                  "Pflegende dürfen nie über Glauben sprechen, nur die Ärztin darf das tun."], "richtig": 0},
     "erklaerung": "Ist der Glaube eine Ressource, unterstützen Pflegende ihn."},
    {"typ": "rf", "aussage": "Ist der Glaube eine Belastung, sagen Pflegende dem Menschen, dass sein Glaube falsch ist.", "richtig": False,
     "begruendung": {"optionen": ["Sie werten den Glauben nicht ab: zuhören, Seelsorge anbieten, bei Gefahr die Ärztin informieren.",
                                  "Pflegende sagen es nur, wenn die Familie zustimmt. Sonst schweigen sie lieber dazu.",
                                  "Pflegende reden nie darüber und lassen den Menschen mit seinem Glauben ganz allein."], "richtig": 0},
     "erklaerung": "Nicht abwerten – zuhören, Seelsorge anbieten, bei Gefahr die Ärztin informieren."},
    {"typ": "wahl", "gruppe": "ohne", "frage": "Herr Brenner (Mitbewohner): „Mit Kirche habe ich nichts am Hut. Aber mein Garten gibt mir Kraft.“ Was stimmt?",
     "optionen": ["Der Garten gibt ihm Trost und Kraft – das ist seine Ressource.",
                  "Ohne Glauben hat er keine Ressource – das ist klar eine Belastung.",
                  "Die TEAM-Fragen passen nicht, man kann nichts einschätzen.",
                  "Er braucht dringend einen Glauben, sonst wird er krank."], "richtig": 0,
     "erklaerung": "Auch ohne Religion gibt es Kraftquellen. Fragen Sie: „Was gibt Ihnen Trost und Kraft?“"},
    {"typ": "wahl", "gruppe": "zp", "frage": "In der ZP fragt die Prüferin nach den „vier Fragen“ zu Glauben als Ressource oder Belastung. Was meint sie?",
     "optionen": ["Trost, Entscheidung, Angst und Medizin", "die fünf Stufen des religiösen Urteils",
                  "die drei Stadien einer Krise nach Schuchardt", "die vier Bereiche der Krisenzeichen G, D, V, K"], "richtig": 0,
     "erklaerung": "„Die vier Fragen“ = TEAM. Die Prüferin sagt das Merkwort nicht."},
]
