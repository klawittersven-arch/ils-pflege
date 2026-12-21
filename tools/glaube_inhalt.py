"""Inhalte des ILS-Auftrags „Glaube als Ressource oder Belastung“ (ETH, 2. AJ, nur 3BFP2/1).

Fassung 3 (21.12.2026) nach Svens Rückmeldung: Die SuS lesen einen tiefgehenden Fachtext auf einem DIN-A4-Blatt
(Vorder- und Rückseite, tools/ab_glaube.py). Am Handy gibt es nur noch ein Lesequiz, das prüft, ob der Text gelesen wurde:
20 Fragen in 10 Gruppen (je Abschnitt des Textes), gezogen werden 10 – aus jeder Gruppe eine –, in zufälliger Reihenfolge.
Streng: höchstens 2 Fehler, beim dritten Fehler Lesepause und Neustart mit neuen Fragen.
Jede Frage ist mit dem Text beantwortbar; die Erklärung nennt den Abschnitt, in dem die Antwort steht.
"""

LESEN = "den Fachtext (beide Seiten des Blatts)"

ABSCHLUSS = [
    # ---------------------------------------------------------------- Gruppe 1: Begriffe (Abschnitt 1)
    {"typ": "wahl", "gruppe": "begriffe",
     "frage": "Was unterscheidet laut Text <b>Religiosität</b> von Religion?",
     "optionen": ["Sie beschreibt, wie ein einzelner Mensch seinen Glauben tatsächlich lebt.",
                  "Sie ist das gemeinsame System aus Regeln, Ritualen und Glaubensinhalten.",
                  "Sie ist der weiteste Begriff und besteht auch ganz ohne institutionelle Religion.",
                  "Sie lässt sich zuverlässig an der Konfession im Stammblatt ablesen."], "richtig": 0,
     "erklaerung": "Abschnitt 1: Religion ist das System einer Gemeinschaft, Religiosität der gelebte Glaube des Einzelnen. "
                   "Der weiteste Begriff ist Spiritualität; die Konfession sagt wenig darüber aus."},
    {"typ": "rf", "gruppe": "begriffe",
     "aussage": "Nach dem Verständnis der DGP haben nur Menschen, die einer Religion angehören, spirituelle Bedürfnisse.",
     "richtig": False,
     "begruendung": {"optionen": ["Spiritualität besteht auch unabhängig von Religion – jeder Mensch hat spirituelle Bedürfnisse.",
                                  "Spirituelle Bedürfnisse entstehen erst, wenn ein Mensch einer Gemeinde beitritt.",
                                  "Spirituelle Bedürfnisse sind Sache der Seelsorge und betreffen die Pflege nicht."],
                     "richtig": 0},
     "erklaerung": "Abschnitt 1: Spiritualität besteht bewusst oder unbewusst und auch unabhängig von institutioneller Religion. "
                   "Daraus folgt: Jeder Mensch hat spirituelle Bedürfnisse."},

    # ---------------------------------------------------------------- Gruppe 2: Palliative Care, Total Pain (Abschnitt 1)
    {"typ": "wahl", "gruppe": "totalpain",
     "frage": "Was meint der Begriff <b>„Total Pain“</b> von Cicely Saunders?",
     "optionen": ["Leiden hat neben der körperlichen immer auch eine spirituelle Dimension.",
                  "Schmerzen sind am Lebensende stärker als in jeder anderen Lebensphase.",
                  "Schmerzmittel wirken bei Sterbenden nur mit spiritueller Begleitung.",
                  "Gemeint ist der seelische Schmerz der Angehörigen nach dem Tod eines Menschen."], "richtig": 0,
     "erklaerung": "Abschnitt 1: Mit „Total Pain“ beschreibt Cicely Saunders, dass Leiden immer auch eine spirituelle Dimension hat."},
    {"typ": "wahl", "gruppe": "totalpain",
     "frage": "Welchen Rang haben spirituelle Bedürfnisse laut Text in der Palliative Care?",
     "optionen": ["Sie werden erst beachtet, wenn alle körperlichen Beschwerden gelindert sind.",
                  "Sie stehen gleichrangig neben physischen, psychischen und sozialen Bedürfnissen.",
                  "Sie sind nur bei religiösen Menschen wichtig und werden sonst nicht erfragt.",
                  "Sie gehören allein zur Seelsorge und nicht zu den Aufgaben der Pflege."], "richtig": 1,
     "erklaerung": "Abschnitt 1: In der Palliative Care stehen spirituelle Bedürfnisse gleichrangig neben physischen, "
                   "psychischen und sozialen Bedürfnissen."},

    # ---------------------------------------------------------------- Gruppe 3: Ressourcen, Salutogenese (Abschnitt 2)
    {"typ": "wahl", "gruppe": "ressource",
     "frage": "Frau B. (79) wird jede Woche von der Seelsorgerin ihrer Gemeinde besucht. Was ist das laut Text?",
     "optionen": ["Eine innere Ressource, weil es dabei um ihren Glauben geht.",
                  "Eine äußere Ressource aus ihrem sozialen Umfeld.",
                  "Keine Ressource, weil Seelsorge nicht zur Pflege gehört.",
                  "Eine Belastung, weil Besuche sie zu sehr anstrengen."], "richtig": 1,
     "erklaerung": "Abschnitt 2: Äußere Ressourcen stammen aus Umwelt und sozialem Umfeld – Gemeinde und Seelsorge wirken von außen, "
                   "Gottvertrauen und Gebet von innen."},
    {"typ": "wahl", "gruppe": "ressource",
     "frage": "Welche Frage stellte Aaron Antonovsky in den Mittelpunkt seines Modells der <b>Salutogenese</b>?",
     "optionen": ["Was macht den Menschen krank?",
                  "Wie erkennt man Krankheit früh?",
                  "Was hält den Menschen gesund?",
                  "Welche Religion schützt am besten?"], "richtig": 2,
     "erklaerung": "Abschnitt 2: Antonovsky fragte nicht „Was macht krank?“ (Pathogenese), sondern „Was hält gesund?“."},

    # ---------------------------------------------------------------- Gruppe 4: Kohärenzgefühl, Studienlage (Abschnitt 2)
    {"typ": "wahl", "gruppe": "kohaerenz",
     "frage": "Ein Glaube, der dem Leiden einen Sinn gibt, stärkt laut Text vor allem eine Komponente des Kohärenzgefühls. Welche?",
     "optionen": ["Verstehbarkeit", "Handhabbarkeit", "Sinnhaftigkeit", "Widerstandsfähigkeit"], "richtig": 2,
     "erklaerung": "Abschnitt 2: Das Kohärenzgefühl besteht aus Verstehbarkeit, Handhabbarkeit und Sinnhaftigkeit – "
                   "die Sinnhaftigkeit hielt Antonovsky für die wichtigste."},
    {"typ": "wahl", "gruppe": "kohaerenz",
     "frage": "Was zeigen laut Text Meta-Analysen zum Zusammenhang von Religiosität und psychischer Gesundheit?",
     "optionen": ["Einen starken Zusammenhang: Gläubige erkranken nie psychisch.",
                  "Keinen Zusammenhang: Religiosität spielt dafür keine Rolle.",
                  "Einen negativen Zusammenhang: Gläubige sind häufiger krank.",
                  "Einen schwachen positiven Zusammenhang im Durchschnitt."], "richtig": 3,
     "erklaerung": "Abschnitt 2: Meta-Analysen zeigen einen schwachen positiven Zusammenhang – im Durchschnitt, nicht bei jedem Menschen."},

    # ---------------------------------------------------------------- Gruppe 5: Stressmodell, Ebenen (Abschnitt 3)
    {"typ": "wahl", "gruppe": "lazarus",
     "frage": "Wann entsteht nach dem <b>transaktionalen Stressmodell</b> von Lazarus Stress?",
     "optionen": ["Wenn ein Ereignis objektiv gefährlich ist, ganz gleich, wie es bewertet wird.",
                  "Wenn ein Ereignis als bedrohlich und die eigenen Möglichkeiten als unzureichend gelten.",
                  "Wenn ein Mensch seine Krankheit aus religiösen Gründen als Strafe deutet.",
                  "Wenn die sekundäre Bewertung ergibt, dass genug Hilfe vorhanden ist."], "richtig": 1,
     "erklaerung": "Abschnitt 3: Stress entsteht durch zwei Bewertungen – das Ereignis ist bedrohlich (primäre Bewertung) "
                   "und die eigenen Bewältigungsmöglichkeiten reichen nicht aus (sekundäre Bewertung)."},
    {"typ": "wahl", "gruppe": "lazarus",
     "frage": "Herr D. betet jeden Abend den Rosenkranz. Auf welcher <b>Ebene</b> wirkt dieses religiöse Coping laut Text?",
     "optionen": ["einstellungsbezogen", "emotionsbezogen", "verhaltensbezogen", "problemorientiert"], "richtig": 2,
     "erklaerung": "Abschnitt 3: Coping wirkt einstellungs-, emotions- und verhaltensbezogen. Gebet und Rituale zeigen sich im Verhalten."},

    # ---------------------------------------------------------------- Gruppe 6: Pargament, Klage (Abschnitt 3)
    {"typ": "mehrfach", "gruppe": "pargament",
     "frage": "Was zählt Pargament zum <b>negativen</b> religiösen Coping? Wählen Sie <b>zwei</b> Antworten.",
     "optionen": ["Krankheit als Strafe Gottes deuten",
                  "Sich von Gott verlassen fühlen",
                  "Spirituelle Unterstützung suchen",
                  "Mit Gott zusammenarbeiten"], "richtig": [0, 1],
     "erklaerung": "Abschnitt 3: Negativ sind die Deutung als Strafe Gottes, das Gefühl der Gottverlassenheit und Konflikte "
                   "mit der Gemeinschaft. Unterstützung suchen und mit Gott zusammenarbeiten sind positives Coping."},
    {"typ": "rf", "gruppe": "pargament",
     "aussage": "Herr H. fragt: „Warum lässt Gott das zu?“ Laut Text zeigt das, dass er seinen Glauben verloren hat.",
     "richtig": False,
     "begruendung": {"optionen": ["Klage ist Glaubensverlust, weil gläubige Menschen Gott nie infrage stellen.",
                                  "Klage ist kein Glaubensverlust – schon die Klagepsalmen tragen Verzweiflung vor Gott.",
                                  "Klage zählt zum negativen Coping und sagt sicher eine Verschlechterung voraus."],
                     "richtig": 1},
     "erklaerung": "Abschnitt 3: Die Klage ist kein Glaubensverlust. Schon die Klagepsalmen der Bibel tragen Verzweiflung vor Gott – "
                   "Klage kann adaptiv, also hilfreich sein."},

    # ---------------------------------------------------------------- Gruppe 7: Krankheitsdeutungen (Abschnitt 4)
    {"typ": "wahl", "gruppe": "deutung",
     "frage": "Was bezeichnet der Text mit <b>„Illness“</b>?",
     "optionen": ["Die medizinische Beschreibung einer Krankheit mit Diagnose und Befund.",
                  "Eine Krankheit, die nach religiöser Lehre als Strafe Gottes gilt.",
                  "Die subjektive Krankheitstheorie: wie jemand seine Krankheit erlebt.",
                  "Die Therapietreue eines Menschen bei einer chronischen Krankheit."], "richtig": 2,
     "erklaerung": "Abschnitt 4: Disease ist die medizinische Beschreibung, Illness die subjektive Krankheitstheorie – "
                   "wie ein Mensch seine Krankheit erlebt und erklärt. Therapietreue heißt Adhärenz."},
    {"typ": "wahl", "gruppe": "deutung",
     "frage": "Frau Y. ist Muslima und sagt: „Meine Krankheit ist eine Strafe Gottes.“ Was sagt der Text dazu?",
     "optionen": ["Im Islam gilt Krankheit als Strafe; Pflegende bestätigen diese Deutung.",
                  "Im Islam gilt Krankheit als Prüfung, nicht als Zorn – Seelsorge kann entlasten.",
                  "Ihre Religion verbietet medizinische Hilfe; Pflegende sollen das respektieren.",
                  "Die Theodizee-Frage betrifft nur Christen und spielt im Islam keine Rolle."], "richtig": 1,
     "erklaerung": "Abschnitt 4: Die Religionen weisen die Deutung als Strafe überwiegend zurück. Im Islam gilt Krankheit als "
                   "Prüfung; Gläubige sollen medizinische Hilfe annehmen. Ein Gespräch mit der Seelsorge kann entlasten."},

    # ---------------------------------------------------------------- Gruppe 8: Wenn Glaube belastet (Abschnitt 5)
    {"typ": "wahl", "gruppe": "belastung",
     "frage": "Ein einwilligungsfähiger Zeuge Jehovas lehnt eine Bluttransfusion ab. Was gilt laut Text?",
     "optionen": ["Die Ärztin darf transfundieren, weil das Leben Vorrang hat.",
                  "Das Familiengericht entscheidet bei Erwachsenen immer mit.",
                  "Er darf ablehnen; eine Transfusion wäre Körperverletzung.",
                  "Die Pflegefachperson entscheidet nach dem Prinzip Fürsorge."], "richtig": 2,
     "erklaerung": "Abschnitt 5: Ein einwilligungsfähiger Erwachsener darf jede Behandlung ablehnen; eine Transfusion gegen seinen "
                   "Willen wäre Körperverletzung. Das Familiengericht betrifft Kinder."},
    {"typ": "wahl", "gruppe": "belastung",
     "frage": "Was bezeichnet der Text als <b>Paternalismus</b>?",
     "optionen": ["Entscheidungen, die bewusst gemeinsam mit der Familie fallen",
                  "Das Recht jedes Menschen, eine Behandlung abzulehnen",
                  "Die Pflicht, auch im spirituellen Bereich Schaden zu vermeiden",
                  "Fürsorge, die in Bevormundung umschlägt"], "richtig": 3,
     "erklaerung": "Abschnitt 5: Schlägt Fürsorge in Bevormundung um, spricht man von Paternalismus. Gemeinsame Entscheidungen mit der "
                   "Familie entsprechen dem relationalen Autonomieverständnis."},

    # ---------------------------------------------------------------- Gruppe 9: Spiritual Care (Abschnitt 6)
    {"typ": "wahl", "gruppe": "spiritualcare",
     "frage": "Wofür steht das <b>„I“</b> in der spirituellen Anamnese SPIR?",
     "optionen": ["Information der Angehörigen", "Integration ins Krankheitserleben",
                  "Imam oder Pfarrer einbeziehen", "Individuelle Essenswünsche"], "richtig": 1,
     "erklaerung": "Abschnitt 6: SPIR steht für Spiritualität, Platz in einer Gemeinschaft, Integration ins Krankheitserleben "
                   "und Rolle der Behandelnden."},
    {"typ": "wahl", "gruppe": "spiritualcare",
     "frage": "Wovor warnt der Text bei kulturbezogenen Checklisten?",
     "optionen": ["Vor Stereotypisierung: Aus der Konfession folgt nicht, wie jemand glaubt.",
                  "Vor dem Sunrise-Modell, weil Leininger Religion nicht berücksichtigt.",
                  "Vor Fragen zur Religion, weil die Pflege-Charta sie ausdrücklich verbietet.",
                  "Vor zu viel Aufwand, weil Religion für die Pflege keine Bedeutung hat."], "richtig": 0,
     "erklaerung": "Abschnitt 6: Checklisten bergen die Gefahr der Stereotypisierung. Aus der Konfession folgt nicht, wie ein Mensch "
                   "glaubt – deshalb individuell erfragen statt zuschreiben."},

    # ---------------------------------------------------------------- Gruppe 10: TEAM für die Zwischenprüfung (Kasten)
    {"typ": "wahl", "gruppe": "team",
     "frage": "Herr L. schläft nach dem Rosenkranz ruhig ein. Welche der vier Fragen (TEAM) passt zu dieser Beobachtung?",
     "optionen": ["E – Entscheidet der Mensch selbst?", "T – Gibt er Trost und Kraft?",
                  "A – Macht er Angst oder Schuld?", "M – Passt er zur Behandlung?"], "richtig": 1,
     "erklaerung": "Kasten „Für die mündliche Zwischenprüfung“: Ruhe und Geborgenheit nach dem Gebet zeigen, dass der Glaube "
                   "Trost und Kraft gibt (T) – eher eine Ressource."},
    {"typ": "wahl", "gruppe": "team",
     "frage": "Wie sieht laut Text eine vollständige Antwort in der Zwischenprüfung aus?",
     "optionen": ["Alle vier Fragen aufzählen, ohne den Fall zu nennen",
                  "Die Religion nennen und ein passendes Ritual beschreiben",
                  "Urteil, passende Frage und Begründung aus dem Fall",
                  "Nur das Urteil „Ressource“ oder „Belastung“ nennen"], "richtig": 2,
     "erklaerung": "Kasten „Für die mündliche Zwischenprüfung“: Volle Punkte gibt es für Urteil + passende Frage + Begründung aus dem Fall."},
]
