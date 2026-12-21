"""Inhalte des ILS-Auftrags „Glaube als Ressource oder Belastung“ (ETH, 2. AJ, nur 3BFP2/1).

Fassung 3 (21.12.2026) nach Svens Rückmeldung: Die SuS lesen einen tiefgehenden Fachtext auf einem DIN-A4-Blatt
(Vorder- und Rückseite, tools/ab_glaube.py). Am Handy gibt es nur noch ein Lesequiz, das prüft, ob der Text gelesen wurde:
31 Fragen in 10 Gruppen (je Abschnitt des Textes, darunter viele Begriffsfragen), gezogen werden 10 – aus jeder Gruppe eine –,
in zufälliger Reihenfolge.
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
     "aussage": "Nach dem Verständnis der DGP (Deutsche Gesellschaft für Palliativmedizin) haben nur Menschen, die einer Religion "
                "angehören, spirituelle Bedürfnisse.",
     "richtig": False,
     "begruendung": {"optionen": ["Spiritualität besteht auch unabhängig von Religion – jeder Mensch hat spirituelle Bedürfnisse.",
                                  "Spirituelle Bedürfnisse entstehen erst, wenn ein Mensch einer Gemeinde beitritt.",
                                  "Die DGP bezieht Spiritualität auf Menschen mit einer festen Glaubenspraxis."],
                     "richtig": 0},
     "erklaerung": "Abschnitt 1: Spiritualität besteht bewusst oder unbewusst und auch unabhängig von institutioneller Religion. "
                   "Daraus folgt: Jeder Mensch hat spirituelle Bedürfnisse."},

    {"typ": "wahl", "gruppe": "begriffe",
     "frage": "Welcher Begriff ist laut Text der <b>weiteste</b>?",
     "optionen": ["Religion", "Religiosität", "Spiritualität", "Konfession"], "richtig": 2,
     "erklaerung": "Abschnitt 1: Spiritualität ist der weiteste Begriff – sie besteht auch unabhängig von institutioneller Religion. "
                   "Religion ist das System einer Gemeinschaft, Religiosität der gelebte Glaube, Konfession die Glaubensrichtung."},

    # ---------------------------------------------------------------- Gruppe 2: Palliative Care, Total Pain (Abschnitt 1)
    {"typ": "wahl", "gruppe": "totalpain",
     "frage": "Was meint der Begriff <b>„Total Pain“</b> von Cicely Saunders?",
     "optionen": ["Leiden hat neben der körperlichen immer auch eine spirituelle Dimension.",
                  "Schmerzen sind am Lebensende stärker als in jeder anderen Lebensphase.",
                  "Schmerz wird am Lebensende am ganzen Körper ohne klare Ursache erlebt.",
                  "Gemeint ist der seelische Schmerz der Angehörigen nach dem Tod eines Menschen."], "richtig": 0,
     "erklaerung": "Abschnitt 1: Mit „Total Pain“ beschreibt Cicely Saunders, dass Leiden immer auch eine spirituelle Dimension hat."},
    {"typ": "wahl", "gruppe": "totalpain",
     "frage": "Welchen Rang haben spirituelle Bedürfnisse laut Text in der Palliative Care?",
     "optionen": ["Sie stehen über den physischen Bedürfnissen, weil Sinnfragen am Lebensende Vorrang haben.",
                  "Sie stehen gleichrangig neben physischen, psychischen und sozialen Bedürfnissen.",
                  "Sie stehen nach den physischen Bedürfnissen, weil Symptomlinderung Vorrang hat.",
                  "Sie zählen zu den psychischen Bedürfnissen und werden mit diesen gemeinsam erfasst."], "richtig": 1,
     "erklaerung": "Abschnitt 1: In der Palliative Care stehen spirituelle Bedürfnisse gleichrangig neben physischen, "
                   "psychischen und sozialen Bedürfnissen."},

    {"typ": "wahl", "gruppe": "totalpain",
     "frage": "Was bedeutet <b>Transzendenz</b> laut Text?",
     "optionen": ["Das, was die Grenzen der Erfahrung übersteigt, z. B. Gott",
                  "Der Übergang vom Leben in den Tod, wie ihn Sterbende erleben",
                  "Die Suche nach dem Sinn des eigenen Lebens",
                  "Die Zugehörigkeit zu einer Glaubensgemeinschaft"], "richtig": 0,
     "erklaerung": "Abschnitt 1, Randspalte: Transzendenz ist das die Erfahrung Übersteigende, z. B. Gott. "
                   "Die Sinnsuche nennt die DGP als eigenen Teil der Spiritualität."},

    # ---------------------------------------------------------------- Gruppe 3: Ressourcen, Salutogenese (Abschnitt 2)
    {"typ": "rf", "gruppe": "ressource",
     "aussage": "Frau B. (79) wird jede Woche von der Seelsorgerin ihrer Gemeinde besucht. Laut Text ist dieser Besuch "
                "eine <b>innere</b> Ressource.",
     "richtig": False,
     "begruendung": {"optionen": ["Innere Ressourcen sind laut Text körperliche Kräfte, der Glaube gehört nicht dazu.",
                                  "Seelsorge kommt aus dem sozialen Umfeld und wirkt laut Text von außen.",
                                  "Der Besuch stärkt zwar ihren Glauben, zählt aber laut Text zu den Belastungen."],
                     "richtig": 1},
     "erklaerung": "Abschnitt 2: Äußere Ressourcen stammen aus Umwelt und sozialem Umfeld – Gemeinde und Seelsorge wirken von außen, "
                   "Gottvertrauen und Gebet von innen."},
    {"typ": "wahl", "gruppe": "ressource",
     "frage": "Welche Frage stellte Aaron Antonovsky in den Mittelpunkt seines Modells der <b>Salutogenese</b>?",
     "optionen": ["Was macht den Menschen krank?",
                  "Wie entsteht eine Krankheit?",
                  "Was hält den Menschen gesund?",
                  "Welche Ressourcen fehlen ihm?"], "richtig": 2,
     "erklaerung": "Abschnitt 2: Antonovsky fragte nicht „Was macht krank?“ (Pathogenese), sondern „Was hält gesund?“."},

    {"typ": "wahl", "gruppe": "ressource",
     "frage": "Was bedeutet <b>Salutogenese</b> laut Text?",
     "optionen": ["Entstehung und Erhaltung von Gesundheit", "Entstehung und Verlauf von Krankheiten",
                  "Lehre vom Heil und Wohl der Seele", "Bewältigung von Stress und Belastung"], "richtig": 0,
     "erklaerung": "Abschnitt 2, Randspalte: Salutogenese (lat. salus = Gesundheit) meint die Entstehung und Erhaltung von Gesundheit. "
                   "Antonovsky fragte: „Was hält gesund?“"},

    # ---------------------------------------------------------------- Gruppe 4: Kohärenzgefühl, Studienlage (Abschnitt 2)
    {"typ": "wahl", "gruppe": "kohaerenz",
     "frage": "Ein Glaube, der dem Leiden einen Sinn gibt, stärkt laut Text vor allem eine Komponente des Kohärenzgefühls. Welche?",
     "optionen": ["Verstehbarkeit", "Handhabbarkeit", "Sinnhaftigkeit", "Widerstandsfähigkeit"], "richtig": 2,
     "erklaerung": "Abschnitt 2: Das Kohärenzgefühl besteht aus Verstehbarkeit, Handhabbarkeit und Sinnhaftigkeit – "
                   "die Sinnhaftigkeit hielt Antonovsky für die wichtigste."},
    {"typ": "wahl", "gruppe": "kohaerenz",
     "frage": "Was zeigen laut Text Meta-Analysen zum Zusammenhang von Religiosität und psychischer Gesundheit?",
     "optionen": ["Einen starken Zusammenhang: Gläubige erkranken deutlich seltener psychisch.",
                  "Keinen messbaren Zusammenhang zwischen Religiosität und psychischer Gesundheit.",
                  "Einen negativen Zusammenhang: Gläubige erkranken etwas häufiger psychisch.",
                  "Einen schwachen positiven Zusammenhang – im Durchschnitt, nicht bei jedem."], "richtig": 3,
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
     "frage": "Laut Abschnitt 3 erfasst religiöses Coping alle drei Ebenen. Welches Beispiel nennt der Text für die Ebene <b>Verhalten</b>?",
     "optionen": ["Die Bewertung „Ich bin in Gottes Hand“", "Trost, der die Angst lindert",
                  "Gebet und Rituale", "Die sekundäre Bewertung der eigenen Möglichkeiten"], "richtig": 2,
     "erklaerung": "Abschnitt 3: Religiöses Coping verändert die Bewertung („Ich bin in Gottes Hand“ – Einstellung), lindert Angst "
                   "durch Trost (Gefühle) und zeigt sich im Verhalten: Gebet und Rituale."},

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
     "begruendung": {"optionen": ["Klage zeigt Glaubensverlust, weil der Mensch Gott damit Vorwürfe macht.",
                                  "Klage ist kein Glaubensverlust – schon die Klagepsalmen tragen Verzweiflung vor Gott.",
                                  "Klage zählt laut Pargament wie die Strafdeutung zum negativen religiösen Coping."],
                     "richtig": 1},
     "erklaerung": "Abschnitt 3: Die Klage ist kein Glaubensverlust. Schon die Klagepsalmen der Bibel tragen Verzweiflung vor Gott – "
                   "Klage kann adaptiv, also hilfreich sein."},

    {"typ": "wahl", "gruppe": "pargament",
     "frage": "Was bezeichnet der Text als <b>spirituellen Schmerz</b> (spiritual distress)?",
     "optionen": ["Der Mensch fühlt sich von Gott verlassen, Sinn und Hoffnung zerbrechen.",
                  "Körperliche Schmerzen, die durch Beten und Rituale gelindert werden.",
                  "Die Trauer der Angehörigen, wenn ein gläubiger Mensch stirbt.",
                  "Schuldgefühle, weil religiöse Regeln wie das Fasten gebrochen werden."], "richtig": 0,
     "erklaerung": "Abschnitt 5: Spiritueller Schmerz heißt, ein Mensch fühlt sich von Gott verlassen, Sinn und Hoffnung zerbrechen."},
    {"typ": "wahl", "gruppe": "pargament",
     "frage": "Laut Text kann Klage <b>adaptiv</b> sein. Was bedeutet das?",
     "optionen": ["angepasst und hilfreich", "unangepasst und schädlich", "an Gottes Willen angepasst", "vorübergehend und harmlos"],
     "richtig": 0,
     "erklaerung": "Abschnitt 3, Randspalte: adaptiv heißt angepasst, hilfreich – das Gegenteil ist maladaptiv."},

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
     "optionen": ["Im Islam gilt Krankheit als Ausdruck göttlichen Zorns – das entspricht ihrer Lehre.",
                  "Im Islam gilt Krankheit als Prüfung, nicht als Zorn – Seelsorge kann entlasten.",
                  "Ihre Religion verbietet Bluttransfusionen – die Ärztin muss das respektieren.",
                  "Die Strafdeutung ist adaptiv, weil sie dem Leiden einen Sinn gibt."], "richtig": 1,
     "erklaerung": "Abschnitt 4: Die Religionen weisen die Deutung als Strafe überwiegend zurück. Im Islam gilt Krankheit als "
                   "Prüfung; Gläubige sollen medizinische Hilfe annehmen. Ein Gespräch mit der Seelsorge kann entlasten."},

    {"typ": "wahl", "gruppe": "deutung",
     "frage": "Welche Frage steht hinter dem Begriff <b>Theodizee</b>?",
     "optionen": ["Wie kann ein guter Gott Leid zulassen?", "Gibt es ein Leben nach dem Tod?",
                  "Wie lässt sich die Existenz Gottes beweisen?", "Wie soll der Mensch zu Gott beten?"], "richtig": 0,
     "erklaerung": "Abschnitt 4: Hinter vielen Krankheitsdeutungen steht die Theodizee-Frage: Wie kann ein guter Gott Leid zulassen?"},
    {"typ": "wahl", "gruppe": "deutung",
     "frage": "Was bedeutet <b>Adhärenz</b> laut Text?",
     "optionen": ["Der Mensch hält die gemeinsam vereinbarte Behandlung ein.",
                  "Der Mensch kann die Tragweite einer Entscheidung erfassen.",
                  "Der Mensch folgt den Anweisungen der Ärztin ohne Nachfrage.",
                  "Der Mensch hält an seiner religiösen Krankheitsdeutung fest."], "richtig": 0,
     "erklaerung": "Abschnitt 4, Randspalte: Adhärenz heißt Therapietreue – der Mensch hält die gemeinsam vereinbarte Behandlung ein. "
                   "Die Tragweite einer Entscheidung erfassen zu können, heißt einwilligungsfähig sein."},

    # ---------------------------------------------------------------- Gruppe 8: Wenn Glaube belastet (Abschnitt 5)
    {"typ": "wahl", "gruppe": "belastung",
     "frage": "Ein einwilligungsfähiger Zeuge Jehovas lehnt eine Bluttransfusion ab. Was gilt laut Text?",
     "optionen": ["Die Ärztin darf transfundieren, weil das Leben Vorrang hat.",
                  "Das Familiengericht muss vorher über die Ablehnung entscheiden.",
                  "Er darf ablehnen; eine Transfusion wäre Körperverletzung.",
                  "Die Ärztin entscheidet nach dem Prinzip der Fürsorge."], "richtig": 2,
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

    {"typ": "wahl", "gruppe": "belastung",
     "frage": "Der Text nennt Glaube <b>ambivalent</b>. Was ist damit gemeint?",
     "optionen": ["Dieselbe Religion kann Halt geben oder Angst machen.",
                  "Glaube lässt sich wissenschaftlich weder beweisen noch widerlegen.",
                  "Gläubige zweifeln in Krisen häufig an ihrem Glauben.",
                  "Glaube wirkt auf der Ebene der Gefühle und des Verhaltens."], "richtig": 0,
     "erklaerung": "Abschnitt 5: Glaube ist ambivalent (zwiespältig) – dieselbe Religion kann Halt geben oder Angst machen."},
    {"typ": "wahl", "gruppe": "belastung",
     "frage": "Frau K. entscheidet über ihre Behandlung bewusst gemeinsam mit ihren Kindern. Was sagt der Text dazu?",
     "optionen": ["Nach dem relationalen Autonomieverständnis ist sie nicht fremdbestimmt.",
                  "Das ist Paternalismus, weil die Familie für sie mitentscheidet.",
                  "Ihr fehlt die Einwilligungsfähigkeit, weil sie nicht allein entscheidet.",
                  "Das verletzt ihr Recht auf Autonomie nach Beauchamp und Childress."], "richtig": 0,
     "erklaerung": "Abschnitt 5: Nach dem relationalen Autonomieverständnis ist nicht fremdbestimmt, wer bewusst gemeinsam mit der "
                   "Familie entscheidet. Problematisch ist erst Druck gegen den eigenen Willen."},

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
                  "Vor Datenschutzproblemen, weil Religion zu den besonders sensiblen Daten zählt.",
                  "Vor doppeltem Aufwand, weil die SIS religiöse Wünsche bereits vollständig erfasst."], "richtig": 0,
     "erklaerung": "Abschnitt 6: Checklisten bergen die Gefahr der Stereotypisierung. Aus der Konfession folgt nicht, wie ein Mensch "
                   "glaubt – deshalb individuell erfragen statt zuschreiben."},

    {"typ": "wahl", "gruppe": "spiritualcare",
     "frage": "Welche Haltung meint der Text mit <b>Ambiguitätstoleranz</b>?",
     "optionen": ["Mehrdeutiges und Widersprüche aushalten können", "Andere Religionen gleichwertig respektieren",
                  "Den eigenen Glauben nicht zum Maßstab machen", "Eigene Gefühle in der Begleitung zurückhalten"], "richtig": 0,
     "erklaerung": "Abschnitt 6: Zur Haltung gehört, Mehrdeutiges auszuhalten (Ambiguitätstoleranz, lat. ambiguitas = Mehrdeutigkeit)."},
    {"typ": "wahl", "gruppe": "spiritualcare",
     "frage": "Wessen Aufgabe ist <b>Spiritual Care</b> laut Text?",
     "optionen": ["Aufgabe aller Gesundheitsberufe", "Aufgabe der Klinikseelsorge",
                  "Aufgabe der Palliativmedizin", "Aufgabe der Angehörigen und Gemeinde"], "richtig": 0,
     "erklaerung": "Abschnitt 6: Spiritual Care ist Aufgabe aller Gesundheitsberufe, nicht allein der Seelsorge."},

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
                  "Das Urteil „Ressource“ oder „Belastung“ mit einer Definition"], "richtig": 2,
     "erklaerung": "Kasten „Für die mündliche Zwischenprüfung“: Volle Punkte gibt es für Urteil + passende Frage + Begründung aus dem Fall."},
]
