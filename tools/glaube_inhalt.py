"""Inhalte des ILS-Auftrags „Glauben einschätzen – Ressource oder Belastung?“ (ETH, 2. AJ, Übungen am Smartphone).

Neufassung 20.12.2026 nach Svens Rückmeldung zur ersten Fassung: Die SuS lesen zuerst den Fachtext auf dem Arbeitsblatt
(tools/ab_glaube.py). Am Handy folgen
  · Übung 1 „Fall-Check Herr Kowalski“: ein gemischter Fall, Schritt für Schritt mit den vier Fragen (TEAM) geprüft,
    danach das freiwillige ZP-Training (Schreiben auf dem AB, Musterantwort, Selbstcheck),
  · Abschlussquiz: 12 Fragen zum ganzen Fachtext, Anwendung an kurzen neuen Fällen, zufällige Reihenfolge.
Grundlage: Dossier „Glaube als Ressource oder Belastung“ (Pflegias B1 S. 396–399, 412–419, 468–469, 794–795, 803;
B2 S. 228–231, 862–865; Merkt u. a. 2014, Modul 8; Pflege-Charta Art. 7) und ETH-Fragenkatalog der mündlichen ZP 2026/27
(R5–R8). Merkwort TEAM in dieser Reihenfolge: T – Trost · E – Entscheidung · A – Angst · M – Medizin.
Vermieden (Svens Kritik an der ersten Fassung): reine Merkwort-Lücken, Ein-Wort-Zuordnungen („Angst gehört zu A“),
mehrdeutige Aussagen, Fragen, die den Fachtext wörtlich abfragen.
"""

ABSCHNITT = {
    1: "Abschnitt 7 „Das Werkzeug: die vier Fragen (TEAM)“ im Fachtext",
}

# ---------------------------------------------------------------- Übung 1: Fall-Check Herr Kowalski
UEBUNG1 = [
    {"typ": "dialog", "fest": True, "stil": "fall",
     "frage": "Fall-Check: Herr Kowalski (84) lebt seit einem Jahr im Pflegeheim. Er hat eine Herzschwäche und ist katholisch. "
              "Prüfen Sie seinen Glauben Schritt für Schritt mit den vier Fragen.",
     "knoten": [
         {"text": "Jeden Abend betet Herr Kowalski den Rosenkranz. Danach schläft er ruhig ein.",
          "frage": "Welche Frage passt – und was ergibt sie?",
          "optionen": [
              {"t": "T – Trost: Ressource. Das Gebet beruhigt ihn am Abend.", "richtig": True,
               "rueck": "Genau: Nach dem Rosenkranz ist er ruhig. Der Glaube gibt ihm Trost und Kraft."},
              {"t": "A – Angst: Belastung. Er muss jeden Abend aus Pflicht beten.", "richtig": False,
               "rueck": "Von Pflicht oder Angst steht nichts im Fall. Er wird ruhig – der Glaube hilft ihm."},
              {"t": "E – Entscheidung: Belastung. Die Kirche zwingt ihn.", "richtig": False,
               "rueck": "Niemand zwingt ihn. Er betet selbst – und schläft danach ruhig ein."}]},
         {"text": "Seine Herztabletten nimmt er regelmäßig. Der Pfarrer hat ihm gesagt: „Gott hat uns auch die Ärzte geschenkt.“",
          "frage": "Welche Frage passt – und was ergibt sie?",
          "optionen": [
              {"t": "M – Medizin: Ressource. Glaube und Behandlung passen zusammen.", "richtig": True,
               "rueck": "Richtig: Sein Glaube hält ihn nicht von den Tabletten ab – der Pfarrer bestärkt ihn sogar."},
              {"t": "M – Medizin: Belastung. Der Pfarrer bestimmt über die Tabletten.", "richtig": False,
               "rueck": "Der Pfarrer bestimmt nichts. Er bestärkt Herrn Kowalski, die Behandlung anzunehmen."},
              {"t": "E – Entscheidung: Belastung. Der Pfarrer übt Druck auf ihn aus.", "richtig": False,
               "rueck": "Das ist kein Druck, sondern ein Rat. Herr Kowalski nimmt seine Tabletten selbst."}]},
         {"text": "Seit ein paar Tagen ist er bedrückt. Er sagt zu Ihnen: „Meine Krankheit ist die Strafe dafür, "
                  "dass ich meine Frau damals allein gelassen habe.“",
          "frage": "Welche Frage passt – und was ergibt sie?",
          "optionen": [
              {"t": "A – Angst: Belastung. Er fühlt sich schuldig und bestraft.", "richtig": True,
               "rueck": "Richtig: Er deutet seine Krankheit als Strafe. Das macht Schuldgefühle – der Glaube belastet ihn hier."},
              {"t": "T – Trost: Ressource. Er spricht offen über seinen Glauben.", "richtig": False,
               "rueck": "Offen sprechen ist gut – aber was er sagt, tröstet ihn nicht. Er fühlt sich bestraft."},
              {"t": "M – Medizin: Belastung. Er lehnt seine Tabletten jetzt ab.", "richtig": False,
               "rueck": "Von den Tabletten sagt er nichts. Er fühlt sich schuldig und bestraft."}]},
         {"text": "Seine Tochter möchte, dass er jetzt bald beichtet. Herr Kowalski sagt: „Ich bin noch nicht so weit.“",
          "frage": "Welche Frage passt – und was ergibt sie?",
          "optionen": [
              {"t": "E – Entscheidung: Belastung. Die Tochter drängt, er will noch nicht.", "richtig": True,
               "rueck": "Richtig: Nicht die Beichte ist das Problem, sondern der Druck. Er soll selbst entscheiden, wann er so weit ist."},
              {"t": "T – Trost: Ressource. Die Beichte wird ihn ganz sicher trösten.", "richtig": False,
               "rueck": "Vielleicht hilft ihm eine Beichte später. Jetzt will er nicht – und die Tochter drängt ihn."},
              {"t": "A – Angst: Belastung. Die Beichte macht ihm große Angst.", "richtig": False,
               "rueck": "Von Angst vor der Beichte sagt er nichts. Er ist nur noch nicht so weit – und die Tochter drängt."}]},
         {"text": "Sie fassen Ihre Ergebnisse zusammen.",
          "frage": "Ist der Glaube für Herrn Kowalski eine Ressource oder eine Belastung?",
          "optionen": [
              {"t": "Teils, teils: Trost und Medizin helfen, Angst und Druck belasten.", "richtig": True,
               "rueck": "Genau: Oft ist der Glaube beides. Darum prüfen Sie immer alle vier Fragen."},
              {"t": "Nur Ressource: Er betet viel und nimmt zuverlässig seine Tabletten.", "richtig": False,
               "rueck": "Das stimmt für T und M. Aber die Schuldgefühle (A) und der Druck der Tochter (E) belasten ihn."},
              {"t": "Nur Belastung: Wer sich schuldig fühlt, hat gar keinen Halt mehr.", "richtig": False,
               "rueck": "Die Schuldgefühle belasten ihn. Aber das Gebet beruhigt ihn und passt zur Behandlung – das hilft."}]},
         {"text": "Am Abend sitzt Herr Kowalski still im Sessel. Er wirkt traurig.",
          "frage": "Was tun Sie?",
          "optionen": [
              {"t": "Zuhören, seine Schuldgefühle ernst nehmen und ein Gespräch mit der Seelsorge anbieten.", "richtig": True,
               "rueck": "Richtig: Sie hören zu, werten nicht ab und bieten Seelsorge an – ohne Druck."},
              {"t": "Ihm sagen, dass Gott niemanden bestraft, und danach schnell das Thema wechseln.", "richtig": False,
               "rueck": "Gut gemeint, aber Sie nehmen ihn so nicht ernst. Hören Sie zu und bieten Sie Seelsorge an."},
              {"t": "Mit der Tochter gleich einen Termin zur Beichte ausmachen, damit es ihm besser geht.", "richtig": False,
               "rueck": "Dann entscheiden andere über ihn. Er hat gesagt, dass er noch nicht so weit ist."}]},
         {"text": "Zum Schluss ein Blick auf die Zwischenprüfung. Die Prüferin fragt: „Nennen Sie die vier Fragen, "
                  "mit denen Pflegende prüfen, ob Glaube eine Ressource oder eine Belastung ist.“",
          "frage": "Welche Antwort bekommt volle Punkte?",
          "optionen": [
              {"t": "Gibt er Trost und Kraft? Entscheidet der Mensch selbst? Macht er Angst oder Schuld? Passt er zur Behandlung?",
               "richtig": True, "rueck": "Richtig: Trost, Entscheidung, Angst, Medizin – das Merkwort TEAM."},
              {"t": "Gibt er Trost? Hat der Mensch Familie? Macht er Angst? Nimmt er seine Medikamente regelmäßig ein?",
               "richtig": False, "rueck": "Zwei Fragen fehlen: Entscheidet der Mensch selbst? Passt der Glaube zur Behandlung?"},
              {"t": "Glaubt er an Gott? Betet er täglich? Geht er in den Gottesdienst? Hat er Angst vor dem Sterben?",
               "richtig": False, "rueck": "Das sind Fragen nach dem Glaubensleben. Die vier Fragen heißen: Trost, Entscheidung, Angst, Medizin."}]},
     ],
     "erklaerung": "Rosenkranz → Ressource (T) · Tabletten → Ressource (M) · Strafe → Belastung (A) · Druck der Tochter → "
                   "Belastung (E). Der Glaube ist hier beides. Pflegende hören zu und bieten Seelsorge an – ohne Druck."},
]

SCHREIBEN1 = {
    "name": "ZP-Training",
    "freiwillig": True,
    "imPruefung": "in der Zwischenprüfung",
    "aufPruefung": "auf die Zwischenprüfung",
    "auftrag": "Denken Sie an einen Menschen aus Ihrem Praxiseinsatz (nur mit Anfangsbuchstaben, z. B. Frau M.). "
               "<strong>Beurteilen Sie</strong> mit einer der vier Fragen, ob der Glaube für ihn eher eine Ressource oder eine "
               "Belastung ist. Begründen Sie mit einem Beispiel aus seinem Alltag. (Keine Religion? Was gibt ihm Trost und Kraft?)",
    "ort": "auf die Linien im Kasten „ZP-Training“ auf Seite 4 des Arbeitsblatts (2–3 Sätze)",
    "minSek": 30,
    "punkte": [
        "Urteil: eher Ressource oder eher Belastung",
        "passende Frage (Trost, Entscheidung, Angst oder Medizin)",
        "Begründung mit einem Beispiel aus dem Alltag des Menschen",
    ],
    "muster": [
        "**Beispiel 1:** Für Frau M. (85) ist ihr Glaube eher eine **Ressource**. Er gibt ihr **Trost und Kraft (T)**: "
        "Jeden Sonntag schaut sie den Gottesdienst im Fernsehen. Danach ist sie ruhig und zufrieden.",
        "**Beispiel 2:** Für Herrn K. (78) ist sein Glaube eher eine **Belastung**. Er macht ihm **Angst und Schuldgefühle (A)**: "
        "Er sagt oft: „Gott bestraft mich mit dieser Krankheit.“",
        "**Beispiel 3 (ohne Religion):** Frau S. (90) glaubt nicht an Gott. **Trost und Kraft (T)** geben ihr ihr Garten und "
        "ihre Katze – das ist ihre **Ressource**.",
    ],
    "hinweis": "Tipp: In der Zwischenprüfung fragt die Prüferin nach dem Menschen aus Ihrer <strong>praktischen Prüfung</strong>. "
               "Achten Sie dort auch darauf, welche Rolle der Glaube für ihn spielt.",
}

# ---------------------------------------------------------------- Abschlussquiz: 12 Fragen zum ganzen Fachtext
ABSCHLUSS = [
    # 1 – Ressource (Abschnitt 1)
    {"typ": "wahl", "fest": True,
     "frage": "Frau B. (79) liegt nach einem Sturz im Krankenhaus. Welche Aussage beschreibt eine <b>äußere</b> Ressource?",
     "optionen": ["Jeden Dienstag besucht sie die Seelsorgerin ihrer Gemeinde.",
                  "Sie vertraut fest darauf, dass Gott bei ihr ist und sie trägt.",
                  "Sie hofft sehr, dass sie bald wieder allein laufen kann.",
                  "Sie will unbedingt gesund werden, um wieder zu reisen."], "richtig": 0,
     "erklaerung": "Äußere Ressourcen kommen aus dem Umfeld, z. B. Menschen wie die Seelsorgerin. "
                   "Vertrauen, Hoffnung und der Wille, gesund zu werden, sind innere Ressourcen."},
    # 2 – drei Ebenen der Bewältigung (Abschnitt 2)
    {"typ": "sortieren", "fest": True,
     "frage": "Wie hilft der Glaube beim Bewältigen? Ordnen Sie zu: Auf welcher <b>Ebene</b> wirkt er?",
     "kategorien": ["Einstellung (Denken)", "Gefühle (Fühlen)", "Verhalten (Handeln)"],
     "elemente": [
         {"t": "Herr A. sagt: „Gott hat einen Plan mit mir.“", "k": 0, "warum": "Er deutet seine Lage – das ist die Ebene Einstellung (Denken)."},
         {"t": "Nach dem Segen fühlt sich Frau C. geborgen.", "k": 1, "warum": "Geborgenheit ist ein Gefühl – Ebene Gefühle (Fühlen)."},
         {"t": "Herr D. betet jeden Abend den Rosenkranz.", "k": 2, "warum": "Beten ist etwas, das er tut – Ebene Verhalten (Handeln)."},
         {"t": "Frau E. sagt: „Meine Krankheit hat einen Sinn.“", "k": 0, "warum": "Sie gibt der Krankheit eine Bedeutung – Ebene Einstellung (Denken)."},
         {"t": "Nach dem Gottesdienst ist Herr F. ruhig und zuversichtlich.", "k": 1, "warum": "Ruhe und Zuversicht sind Gefühle – Ebene Gefühle (Fühlen)."},
         {"t": "Frau G. zündet für ihren Sohn eine Kerze an.", "k": 2, "warum": "Eine Kerze anzünden ist eine Handlung – Ebene Verhalten (Handeln)."},
     ],
     "erklaerung": "Bewältigung (Coping) geschieht auf drei Ebenen: Einstellung (wie deute ich meine Lage?), Gefühle (Trost, "
                   "Ruhe, Geborgenheit) und Verhalten (beten, Kerze, Gottesdienst)."},
    # 3 – Klage (Abschnitt 4)
    {"typ": "rf", "fest": True,
     "aussage": "Herr H. fragt im Krankenhaus: „Warum gerade ich, Gott?“ Das zeigt: Sein Glaube ist für ihn eine Belastung.",
     "richtig": False,
     "begruendung": {"optionen": ["Klagen und Fragen gehören zum Glauben. Eine Belastung ist es erst, wenn Angst und Schuld bleiben.",
                                  "Wer Gott so etwas fragt, hat seinen Glauben schon verloren. Er hat darum keine Belastung mehr.",
                                  "Solche Fragen stellen nur Menschen, die gar nicht an Gott glauben. Glaube spielt hier keine Rolle."],
                     "richtig": 0},
     "erklaerung": "Auch gläubige Menschen klagen – schon die Bibel kennt Klagegebete. Klage ist nicht automatisch eine Belastung."},
    # 4 – Deutung „Strafe“ (Abschnitt 2)
    {"typ": "wahl", "fest": True,
     "frage": "Frau D. (68) hatte einen Schlaganfall. Sie sagt: „Das ist die Strafe Gottes für mein Leben.“ "
              "Warum ist diese Deutung für Pflegende wichtig?",
     "optionen": ["Sie beeinflusst, ob Frau D. Hilfe und Behandlung annimmt.",
                  "Sie zeigt, dass Frau D. einen besonders starken Glauben hat.",
                  "Sie muss sofort korrigiert werden, weil Gott niemanden straft.",
                  "Sie ist unwichtig, denn es zählt nur der medizinische Befund."], "richtig": 0,
     "erklaerung": "Wie ein Mensch seine Krankheit deutet, beeinflusst sein Verhalten: Wer sich bestraft fühlt, nimmt Hilfe "
                   "vielleicht schlechter an. Pflegende hören zu – sie korrigieren den Glauben nicht."},
    # 5 – Etikett (Abschnitt 4)
    {"typ": "wahl", "fest": True,
     "frage": "Frau L. zieht ins Pflegeheim. Im Stammblatt steht: evangelisch. Was tun Sie <b>zuerst</b>?",
     "optionen": ["Sie fragen Frau L., was ihr der Glaube bedeutet und was sie sich wünscht.",
                  "Sie legen ihr eine Bibel auf den Nachttisch, damit sie gleich darin lesen kann.",
                  "Sie melden sie für den Gottesdienst am Sonntag an, das passt zu ihr.",
                  "Sie sprechen das Thema gar nicht an, denn Glaube ist Privatsache."], "richtig": 0,
     "erklaerung": "Die Konfession im Stammblatt sagt nicht, was ein Mensch glaubt und braucht. Fragen Sie nach – statt zu vermuten."},
    # 6 – Mitentscheiden (Abschnitt 4)
    {"typ": "wahl", "fest": True,
     "frage": "Herr F. (81) sagt: „Ob ich nach dem Krankenhaus in die Reha gehe, soll mein Sohn mit mir entscheiden. "
              "Das ist mir wichtig.“ Ist das eine Belastung nach der Frage „Entscheidet der Mensch selbst?“",
     "optionen": ["Nein: Er hat selbst gewählt, seinen Sohn mitentscheiden zu lassen.",
                  "Ja: Wer die Familie mitentscheiden lässt, steht dabei immer unter Druck.",
                  "Ja: Über eine Reha dürfen Angehörige nie mitreden, nur die Ärztin.",
                  "Nein: Der Sohn entscheidet sowieso, denn sein Vater ist schon alt."], "richtig": 0,
     "erklaerung": "Mitentscheiden ist kein Druck. Belastend wäre es, wenn andere gegen seinen Willen bestimmen."},
    # 7 – Fasten (Abschnitt 3)
    {"typ": "rf", "fest": True,
     "aussage": "In mehreren Religionen müssen kranke Menschen nicht fasten.", "richtig": True,
     "begruendung": {"optionen": ["Im Islam, im Judentum und in der katholischen Kirche sind Kranke vom Fasten befreit.",
                                  "Fasten gibt es nur im Islam. Christen und Juden kennen überhaupt kein Fasten.",
                                  "Kranke müssen immer fasten, außer der Imam erlaubt es ihnen ausdrücklich."], "richtig": 0},
     "erklaerung": "Die Religionen schützen die Gesundheit: Kranke sind vom Fasten befreit. Glaube und Medizin passen meist zusammen."},
    # 8 – Medikamente weglassen (Abschnitt 3 und 5, ZP R6)
    {"typ": "wahl", "fest": True,
     "frage": "Herr M. (75) hat hohen Blutdruck. Er sagt: „Die Tabletten nehme ich nicht mehr. Gott wird mich heilen.“ "
              "Was ist der beste nächste Schritt?",
     "optionen": ["Nachfragen und zuhören, die Ärztin informieren und Seelsorge anbieten.",
                  "Die Tabletten ab jetzt zerkleinern und heimlich ins Essen mischen.",
                  "Ihm deutlich erklären, dass sein Glaube falsch ist und ihm nicht helfen wird.",
                  "Nichts tun, denn sein Glaube ist Privatsache und geht niemanden an."], "richtig": 0,
     "erklaerung": "Der Glaube hält ihn von der Behandlung ab (M – Medizin) – das ist eine Belastung. Pflegende werten den "
                   "Glauben nicht ab, informieren die Ärztin und bieten Seelsorge an. Heimlich Medikamente geben ist verboten."},
    # 9 – bei Belastung (Abschnitt 5)
    {"typ": "mehrfach", "fest": True,
     "frage": "Herr N. sagt oft: „Gott hat mich vergessen.“ Er wirkt verzweifelt. Was passt? Wählen Sie <b>drei</b> Antworten.",
     "optionen": ["zuhören und seine Gefühle ernst nehmen", "ein Gespräch mit der Seelsorge anbieten",
                  "die Beobachtung im Team besprechen", "ihm Bibelstellen zeigen, die das Gegenteil beweisen",
                  "ihm den eigenen Glauben als Lösung empfehlen", "Kreuz und Gebetbuch wegräumen, damit er nicht grübelt"],
     "richtig": [0, 1, 2],
     "erklaerung": "Bei Belastung: zuhören und aushalten, nicht abwerten, nicht streiten, Seelsorge anbieten, im Team besprechen."},
    # 10 – ohne Religion (Abschnitt 6)
    {"typ": "wahl", "fest": True,
     "frage": "Herr G. (70) sagt: „Mit Gott und Kirche habe ich nichts am Hut.“ Welche Frage passt trotzdem?",
     "optionen": ["„Was gibt Ihnen Kraft, wenn es schwer wird?“",
                  "„Warum glauben Sie denn nicht an Gott?“",
                  "„Möchten Sie nicht doch mit dem Pfarrer reden?“",
                  "„Welcher Religion gehörten Ihre Eltern an?“"], "richtig": 0,
     "erklaerung": "Auch ohne Religion sucht jeder Mensch Sinn und Halt (Spiritualität). Kraftquellen wie Familie, Musik oder "
                   "Natur sind seine Ressourcen."},
    # 11 – Pflege-Charta (Abschnitt 5)
    {"typ": "wahl", "fest": True,
     "frage": "Herr R. (86) ging früher jeden Morgen in die Messe. Im Pflegeheim gibt es nur sonntags einen Gottesdienst. "
              "Was folgt aus der Pflege-Charta?",
     "optionen": ["Das Heim sucht mit ihm nach Wegen, seinen Glauben im Alltag zu leben.",
                  "Das Heim muss ab sofort jeden Morgen eine eigene Messe für ihn feiern.",
                  "Nichts – im Pflegeheim gelten feste Zeiten für alle Bewohner gleich.",
                  "Er muss sich anpassen, denn Religion ist im Pflegeheim Privatsache."], "richtig": 0,
     "erklaerung": "Nach Artikel 7 der Pflege-Charta darf jeder pflegebedürftige Mensch seine Religion ausüben. Das Heim hilft "
                   "dabei, z. B. mit einer Übertragung der Messe, einem Besuch des Pfarrers oder einer Begleitung zur Kirche."},
    # 12 – ZP-Antwort (Abschnitt 7, ZP R8)
    {"typ": "wahl", "fest": True,
     "frage": "Zwischenprüfung: „Beurteilen Sie mit einer der vier Fragen, ob der Glaube für Frau P. eine Ressource oder eine "
              "Belastung ist.“ Frau P. liest jeden Morgen im Koran und ist danach ruhig. Welche Antwort bekommt volle Punkte?",
     "optionen": ["Ressource: Er gibt ihr Trost und Kraft (T) – nach dem Lesen ist sie ruhig.",
                  "Ressource: Frau P. ist Muslima, und der Islam ist ihr sehr wichtig.",
                  "Ressource, denn Glaube tut allen alten Menschen grundsätzlich gut.",
                  "Ressource."], "richtig": 0,
     "erklaerung": "Volle Punkte: Urteil + passende Frage + Begründung aus dem Fall. „Muslima“ ist ein Etikett, "
                   "„tut allen gut“ hat keinen Fallbezug, „Ressource.“ allein ist nur das Urteil."},
]
