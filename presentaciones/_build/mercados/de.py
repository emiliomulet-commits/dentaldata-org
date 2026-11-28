LANG = "de"
UI = {
 "rm": "Reduzierte Bewegung: Jede Szene wird vollständig gezeigt.", "ini": "Drücken Sie → oder die Leertaste, um zu beginnen",
 "locucion": "🔊 Sprecherstimme an", "ctl": "Steuerung der Präsentation", "ant": "Vorherige Szene", "pp": "Abspielen oder pausieren",
 "sig": "Nächste Szene", "pista": "← → Leertaste · 1–{n} · F · H blendet aus", "pc": "Vollbild",
 "escena": "Szene", "quitar": "🔇 Ton aus", "activar": "🔊 Ton an", "ver": "▶ Mit Sprecherstimme ansehen (Ton an)",
}
PIEZAS = {
"p01": ([
 "Warum fehlen zahnärztliche Daten im Europäischen Gesundheitsdatenraum?",
 "Warum fehlen zahnärztliche Daten im EHDS?",
 "Animierte Präsentation von Dental Data: warum die Zahnmedizin im Europäischen Gesundheitsdatenraum (EHDS) fehlt.",
 "Quellen: Vergleichsstudie von Software in a Box (Nov. 2026) · KZBV-Jahrbuch · GKV-Statistik (2025) · Zahn-MVZ-Statistik der KZBV",
 "Eröffnung", "Dental Data · Frage 1", "Warum fehlen zahnärztliche Daten im", "Europäischen Gesundheitsdatenraum", "?",
 "Die großen Abwesenden", "Europäischer Gesundheitsdatenraum (EHDS)", "Zahnärztliche Daten sind", "die großen Abwesenden",
 "Patientenkurzakte", "E-Rezept", "Medizinische Bilder", "Laborbefunde", "Zahnmedizin", "nicht verbunden",
 "Warum", "Nicht aus Mangel an Wert, sondern wegen", "der Organisation", "der Zahnmedizin",
 "Sachleistung", "Behandlung durch die GKV", "Festzuschuss", "Fester Betrag für Zahnersatz",
 "Eigene PVS", "Jede Praxis ihre Software", "Kein Ergebniskreislauf", "Abrechnung ja, Ergebnis nein",
 "Deutschland in Zahlen", "Deutschland", "Ein solidarisch finanziertes, gut vermessenes System",
 "19", "&lt;small&gt;,1 Mrd. €&lt;/small&gt;", "neunzehn", "0", "Milliarden", "Ausgaben der GKV für zahnärztliche Versorgung (2025)",
 "62874", ".", "&lt;small&gt;&lt;/small&gt;", "dreiundsechzigtausend", "0", "Zahnärzte", "Zahnärztinnen und Zahnärzte in der vertragszahnärztlichen Versorgung",
 "1511", ".", "eintausendfünfhundert", "0", "MVZ", "zahnärztliche Medizinische Versorgungszentren (MVZ)",
 "Dateninseln", "Die Daten existieren, aber sie leben", "auf Inseln", "bleiben", "Abrechnung analysiert, klinische Ergebnisse nicht",
 "Kreislauf", "Keine Verbindung zwischen den Praxen",
 "Abschluss", "Die Daten existieren.", "Niemand verbindet sie.", "Dental Data verbindet sie,", "ohne sie zu bewegen", ".",
], """Zahnärztliche Daten sind die großen Abwesenden im Europäischen Gesundheitsdatenraum. In Deutschland übernimmt die gesetzliche
 Krankenversicherung die Behandlung als Sachleistung und bezuschusst Zahnersatz mit einem festen Betrag. Zweitausendfünfundzwanzig gab
 sie dafür neunzehn Komma eins Milliarden Euro aus. Fast dreiundsechzigtausend Zahnärzte arbeiten in der vertragszahnärztlichen
 Versorgung, und es gibt mehr als eintausendfünfhundert zahnärztliche MVZ. Doch die klinischen Daten, etwa zur Parodontitis, zur
 Haltbarkeit von Zahnersatz oder zur Begründung eines Röntgenbilds, bleiben in jeder Praxis, in ihrer eigenen Software, ohne einen
 Kreislauf, der Ergebnisse misst. Die Daten existieren und haben Eigentümer mit Gründen, sie kontrolliert zu teilen. Was fehlt, ist
 jemand, der sie verbindet. Das ist Dental Data.""",
 ["Zahnärztliche Daten sind", "In Deutschland übernimmt", "Zweitausendfünfundzwanzig gab", "Doch die klinischen", "Die Daten existieren und"]),

"p02": ([
 "Wie funktioniert ein föderierter Datenraum?", "Wie funktioniert ein föderierter Datenraum?",
 "Animierte Präsentation von Dental Data: wie ein föderierter zahnärztlicher Datenraum funktioniert.",
 "Quelle: Dental Data · die Lösung und ihre Anwendungsfälle (öffentliche Wissensbasis)",
 "Eröffnung", "Dental Data · Frage 2", "Wie funktioniert ein", "föderierter", "Datenraum?",
 "Die Praxis", "Jeder Teilnehmer behält seine Akten", "in seiner eigenen Software", "neben", "Praxisverwaltungssoftware", "Akten und Röntgenbilder",
 "installiert", "Konnektor", "wird daneben installiert",
 "Das Netz", "Die Konnektoren bilden ein Netz mit einem", "gemeinsamen Katalog", "Gemeinsamer Katalog", "nur Metadaten",
 "Praxis", "+ Konnektor", "Praxis", "+ Konnektor", "MVZ-Verbund", "+ Konnektor", "Krankenkasse oder Versicherer", "+ Konnektor",
 "Der Katalog sagt, welche Daten es gibt. Er speichert sie nicht.",
 "Eine Frage", "Die Frage reist;", "nur das Ergebnis kommt zurück", "Gemeinsamer Katalog", "nur Metadaten",
 "Praxis", "+ Konnektor", "Praxis", "+ Konnektor", "MVZ-Verbund", "+ Konnektor", "Krankenkasse oder Versicherer", "+ Konnektor",
 "1 · Die Frage reist", "2 · Berechnet in jeder Praxis", "3 · Das aggregierte Ergebnis kommt zurück",
 "Was reist und was nicht", "Was über das Netz geht…", "und was nicht", "Reist", "Einwilligungen", "Metadaten des Katalogs",
 "Aggregierte Ergebnisse", "Reist nicht", "Identifizierbare Akten", "Röntgenbilder",
 "Abschluss", "Die Daten bleiben.", "Die Antwort reist.", "So funktioniert ein föderierter Datenraum.",
], """In einem föderierten Datenraum behält jede Praxis, jedes MVZ, jede Krankenkasse oder jeder Versicherer seine Akten in der
 eigenen Praxisverwaltungssoftware. Neben dieser Software wird ein Konnektor installiert. Der Konnektor veröffentlicht in einem
 gemeinsamen Katalog, welche Daten es gibt, aber nicht die Daten selbst. Wenn jemand einen Indikator braucht, reist die Frage zu jeder
 Praxis, wird dort berechnet, und nur das aggregierte Ergebnis kommt zurück. Über das Netz gehen Einwilligungen, Metadaten und
 Ergebnisse. Niemals eine identifizierbare Akte. Die Daten bleiben in der Praxis. Was reist, ist die Antwort.""",
 ["In einem föderierten", "Der Konnektor veröffentlicht", "Wenn jemand", "Über das Netz", "Die Daten bleiben"]),

"p03": ([
 "Verlassen meine Daten die Praxis?", "Verlassen meine Daten die Praxis?",
 "Animierte Präsentation von Dental Data: Datenschutz, Nutzungsverträge und die Kontrolle der Praxis über ihre Daten.",
 "Quellen: Dental Data (Wissensbasis) · DSGVO · BDSG · § 630f BGB · Verordnung (EU) 2025/327, Art. 54 und 71 · Allgemeine Information; keine Rechtsberatung",
 "Eröffnung", "Dental Data · Frage 3", "Verlassen meine Daten", "die Praxis", "?",
 "Die Antwort", "Nein.", "Keine identifizierbare Akte", "verlässt die Praxis",
 "Der Vertrag", "Jede Nutzung der Daten hat", "einen digitalen Vertrag", "Nutzungsvertrag (ODRL)",
 "wer zugreift", "Wer greift zu?", "wofür", "Wofür?", "wie lange", "Wie lange?",
 "dieser Vertrag", "Und er bleibt nicht auf Papier:", "die Maschine", "die Maschine", "setzt ihn selbst durch",
 "Die Maschine setzt ihn durch", "Ohne Vertrag kein Zugriff.", "Mit Vertrag nur ein aggregiertes Ergebnis.",
 "hat sie einen", "Anfrage", "ohne Vertrag", "hat sie einen", "Anfrage", "mit Vertrag", "Praxis", "mit ihrem Konnektor",
 "keinen Zugriff", "Zugriff verweigert", "nur ein", "aggregiertes", "Aggregiertes Ergebnis",
 "Der Rahmen", "Die Praxis entscheidet immer,", "im Rahmen des Gesetzes", "Datenschutz-Grundverordnung", "DSGVO", "Bundesdatenschutzgesetzes",
 "BDSG · Landesdatenschutzgesetze · BfDI und Landesbehörden", "zehn Jahre", "§ 630f BGB: Dokumentation 10 Jahre aufbewahrt",
 "niemals", "EHDS · Art. 54: niemals für Werbung", "Werbung",
 "EHDS · Art. 71: der Patient kann widersprechen",
 "Abschluss", "Ohne Vertrag", "kein Zugriff.", "Die Praxis entscheidet immer.",
], """Verlassen die Daten die Praxis? Nein. Keine identifizierbare Akte verlässt die Praxis. Jede Nutzung der Daten ist durch einen
 digitalen Vertrag geregelt, der festlegt, wer zugreift, wofür und wie lange. Und dieser Vertrag bleibt nicht auf Papier: Die Maschine
 setzt ihn selbst durch. Hat eine Anfrage keinen Vertrag, gibt es keinen Zugriff. Hat sie einen, kommt nur ein aggregiertes Ergebnis
 zurück. Die Praxis entscheidet immer, im Rahmen der Datenschutz-Grundverordnung und des Bundesdatenschutzgesetzes, und die
 Dokumentation wird zehn Jahre aufbewahrt. Und mit einer klaren Regel des Europäischen Gesundheitsdatenraums: Gesundheitsdaten werden
 niemals für Werbung verwendet.""",
 ["Verlassen die Daten", "Jede Nutzung", "Hat eine Anfrage", "Die Praxis entscheidet", "FIN"]),

"p04": ([
 "Was gewinnt ein MVZ-Verbund?", "Was gewinnt ein MVZ-Verbund?",
 "Animierte Präsentation von Dental Data: vergleichbare Qualitätsindikatoren zwischen Praxen, ohne Akten zu migrieren.",
 "Quellen: Dental Data · Anwendungsfälle und Pilot (Wissensbasis) · KZBV (2026) · Koalitionsvertrag 2025 · Verordnung (EU) 2025/327, Art. 72 · Illustrative Balken",
 "Eröffnung", "Dental Data · Frage 4", "Was gewinnt ein", "MVZ-Verbund", "?",
 "Das Problem", "Ein Verbund wächst durch Zukäufe…", "und jede Praxis hat ihre eigene PVS",
 "Praxis 1", "PVS A", "Praxis 2", "PVS B", "Praxis 3", "PVS C", "Praxis 4", "PVS D", "Praxis 5", "PVS E",
 "migrieren", "1.511 Zahn-MVZ · rund ein Drittel in Investorenhand · Qualität vergleichen heißt heute Akten migrieren",
 "Ohne Migration", "Mit Dental Data ist das nicht nötig:", "ein Konnektor neben jeder PVS",
 "Praxis 1", "PVS A", "Konnektor", "Praxis 2", "PVS B", "Konnektor", "Praxis 3", "PVS C", "Konnektor",
 "Praxis 4", "PVS D", "Konnektor", "Praxis 5", "PVS E", "Konnektor",
 "Vergleichbare Indikatoren", "Derselbe Indikator,", "berechnet in jeder Praxis",
 "Praxis 1", "Praxis 2", "Praxis 3", "Praxis 4", "Praxis 5",
 "Gleiche Definition · verknüpft mit den BEMA-Positionen · Referenz DMS 6", "Krankenakten", "Keine Krankenakte wird herausgegeben",
 "Mehrwert", "Und darüber hinaus…", "Nachweisbare Qualität", "Gegenüber KZV, Krankenkassen und Gesetzgeber.",
 "Transparenz", "Transparenz, die man belegen kann", "Bereit für das angekündigte iMVZ-Gesetz und den EHDS.",
 "Abschluss", "Nachweisbare Qualität,", "ohne eine einzige Akte zu migrieren.", "Vergleichbare Qualitätsindikatoren im ganzen Verbund.",
], """In Deutschland gibt es mehr als eintausendfünfhundert zahnärztliche MVZ, und rund ein Drittel gehört Investoren. Der
 Berufsstand wirft ihnen Überversorgung vor, und der Koalitionsvertrag hat ein Gesetz mit mehr Transparenz angekündigt. Ein Verbund, der
 durch Zukäufe wächst, bekommt in jeder Praxis eine andere Software, und Qualität zu vergleichen heißt, Akten zu migrieren. Mit Dental
 Data ist das nicht nötig: Ein Konnektor neben jeder Software berechnet die Indikatoren in der Praxis, mit derselben Definition und
 verknüpft mit den Abrechnungspositionen. Die Leitung sieht vergleichbare Ergebnisse des ganzen Verbunds, ohne Krankenakten
 herauszugeben, und kann sie gegenüber der Kassenzahnärztlichen Vereinigung, den Krankenkassen und dem Gesetzgeber belegen. So entsteht
 Transparenz, die man belegen kann.""",
 ["In Deutschland gibt", "Mit Dental", "Die Leitung sieht", "und kann sie", "So entsteht"]),

"p05": ([
 "Was gewinnen Selbstverwaltung und Krankenkassen?", "Was gewinnen Selbstverwaltung und Kassen?",
 "Animierte Präsentation von Dental Data: klinische Ergebnisdaten der zahnärztlichen Versorgung, ohne Akten zu zentralisieren.",
 "Quellen: Dental Data (Wissensbasis) · GKV-Spitzenverband (2025) · KZBV · Verordnung (EU) 2025/327, Art. 54",
 "Eröffnung", "Dental Data · Frage 5", "Was gewinnen", "Selbstverwaltung und Kassen", "?",
 "Das Netz", "Vertragspraxen,", "jede mit eigener Software",
 "Krankenkassen", "GKV", "74 Mio. Versicherte", "KZV und KZBV", "Abrechnung", "Vertragspraxis", "eigene PVS",
 "Vertragspraxis", "eigene PVS", "Abrechnung bekannt, Ergebnisse verstreut",
 "Kohärente Daten", "Klinische Ergebnisse aus dem ganzen Netz,", "ohne Akten zu zentralisieren",
 "Krankenkasse", "Praxis", "eigene PVS", "Praxis", "eigene PVS", "Praxis", "eigene PVS", "Praxis", "eigene PVS",
 "Berechnet in jeder Praxis · das aggregierte Ergebnis kommt zurück",
 "Ein Kanal", "Für Zahnersatz,", "Parodontologie und Röntgen", "Festzuschuss sinkt (2027)", "Parodontitis-Versorgung", "Röntgenbilder", "Datenraum für die Zahnmedizin",
 "Klare Grenzen", "Mit klaren Grenzen:", "was der EHDS verbietet", "Werbung", "Werbung",
 "Gesundheitsdaten werden niemals für Werbung verwendet.", "Entscheidungen", "Nachteilige Entscheidungen",
 "Auch nicht für Entscheidungen zum Nachteil von Menschen, auch nicht bei Versicherungen.", "Verordnung (EU) 2025/327, Artikel 54",
 "Abschluss", "Gemessene Ergebnisse,", "ohne Akten zu zentralisieren.", "Mit der Kontrolle immer in der Praxis.",
], """In Deutschland bezahlen die gesetzlichen Krankenkassen die Zahnmedizin von vierundsiebzig Millionen Menschen, und die
 Kassenzahnärztlichen Vereinigungen rechnen jede Behandlung ab und analysieren sie. Ab zweitausendsiebenundzwanzig sinkt der
 Festzuschuss für Zahnersatz um zehn Prozentpunkte: Es wird wichtig sein zu wissen, ob sich Behandlungen und ihr Ergebnis verändern.
 Dental Data liefert diese klinischen Daten, ohne Akten zu zentralisieren: Der Indikator wird in jeder Praxis berechnet, und nur das
 Aggregat kommt zurück. Das hilft beim Zahnersatz, bei der Parodontitis und beim angemessenen Einsatz von Röntgenbildern. Mit klaren
 Grenzen: Der EHDS verbietet, diese Daten für Werbung oder für Entscheidungen zum Nachteil von Menschen zu verwenden. Gemessene
 Ergebnisse, ohne Akten zu zentralisieren.""",
 ["In Deutschland bezahlen", "Dental Data liefert", "Das hilft beim", "Mit klaren", "Gemessene Ergebnisse"]),

"p06": ([
 "KI auf Röntgenbildern, ohne die Röntgenbilder zu bewegen", "Wie funktioniert KI auf zahnärztlichen Röntgenbildern?",
 "Animierte Präsentation von Dental Data: föderiertes Lernen und vertrauliches Rechnen auf zahnärztlichen Bildern.",
 "Quellen: Dental Data (Wissensbasis) · Verordnung (EU) 2026/1744 · Verordnung (EU) 2025/327 · Modell in klinischer Validierung; ersetzt nicht die Diagnose · Aufsicht: BfArM (Medizinprodukte) · Bundesnetzagentur (KI-Marktüberwachung)",
 "Eröffnung", "Dental Data · Frage 6", "Wie trainiert man eine", "zahnärztliche KI", "ohne die Röntgenbilder zu bewegen?",
 "Das Dilemma", "KI zu trainieren braucht viele Röntgenbilder…", "sie zu bündeln ist ein Risiko", "Ein zentraler Speicher",
 "Röntgenbilder zu zentralisieren erhöht das Risiko",
 "Der Algorithmus reist", "Dental Data kehrt den Weg um:", "der Algorithmus reist", "KI-Modell",
 "Praxis", "die Röntgenbilder bleiben", "Praxis", "die Röntgenbilder bleiben", "Praxis", "die Röntgenbilder bleiben",
 "lernt", "Lernt in jeder Praxis", "gibt", "Gibt nur das Gelernte zurück",
 "Vertrauliches Rechnen", "Vertrauliches", "Rechnen", "Schützt die Daten auch während der Verarbeitung.",
 "Das Modell", "Erstes Modell", "Approximalkaries", "Auf zahnärztlichen Röntgenbildern.", "Knochenabbau", "Parodontaler Knochenabbau",
 "Auf zahnärztlichen Röntgenbildern.", "Validierung", "In klinischer Validierung", "Hilfe", "Eine Hilfe für die Fachkraft: ersetzt nicht die Diagnose",
 "Was kommt", "Bereit für", "das, was kommt", "2. Aug. 2028", "KI-Verordnung: Pflichten für KI in Medizinprodukten",
 "zweitausendeinunddreißig", "26. März 2031", "Medizinische Bilder kommen in den Europäischen Gesundheitsdatenraum",
 "Abschluss", "Der Algorithmus", "geht zu den Daten.", "KI auf zahnärztlichen Bildern, ohne Röntgenbilder zu bewegen.",
], """Eine zahnärztliche KI zu trainieren braucht viele Röntgenbilder. Aber sie an einem Ort zu bündeln, ist ein Risiko. Dental Data
 kehrt den Weg um: Der Algorithmus reist zu jeder Praxis, lernt dort und gibt nur das Gelernte zurück, niemals die Bilder. Die
 Berechnungen laufen mit vertraulichem Rechnen, das die Daten schützt, während sie verarbeitet werden. Das erste Modell, für
 Approximalkaries und parodontalen Knochenabbau, ist in klinischer Validierung. Es ist eine Hilfe für die Fachkraft: Es ersetzt nicht
 ihre Diagnose. Und es bereitet sich auf das vor, was kommt: Zweitausendeinunddreißig kommen medizinische Bilder in den Europäischen
 Gesundheitsdatenraum. Der Algorithmus geht zu den Daten.""",
 ["Eine zahnärztliche KI", "Dental Data kehrt", "Die Berechnungen", "Das erste Modell", "Und es bereitet", "Der Algorithmus geht"]),

"p07": ([
 "Welche Termine setzt der Europäische Gesundheitsdatenraum?", "Welche Termine setzt der EHDS?",
 "Animierte Präsentation von Dental Data: der Zeitplan des EHDS und die Umsetzung in Deutschland (GDNG, FDZ Gesundheit, GeDIG).",
 "Quellen: Verordnung (EU) 2025/327 (Art. 50 und 105) · Gesundheitsdatennutzungsgesetz (2024) · Regierungsentwurf GeDIG (2026)",
 "Eröffnung", "Dental Data · Frage 7", "Welche Termine setzt der", "Europäische Gesundheitsdatenraum", "?",
 "Zeitplan", "Schon in Kraft", "und mit Terminen", "26. März 2025", "In Kraft", "zweitausendsiebenundzwanzig", "26. März 2027",
 "Zugangsstellen benannt", "zweitausendneunundzwanzig", "26. März 2029", "Sekundärnutzung: der Großteil der Regeln",
 "zweitausendeinunddreißig", "26. März 2031", "Medizinische Bilder wie Röntgenbilder",
 "Das Fenster", "Zwischen 2027 und 2029:", "zwei Jahre, um Praxen und Verbünde anzubinden",
 "26. März 2025", "In Kraft", "26. März 2027", "Zugangsstellen benannt", "26. März 2029", "Sekundärnutzung: der Großteil der Regeln",
 "26. März 2031", "Medizinische Bilder wie Röntgenbilder",
 "Artikel 50", "Die meisten Praxen sind Kleinstunternehmen:", "standardmäßig befreit", "teilzunehmen", "über",
 "Einzelpraxen", "Art. 50: befreit, sofern der Staat nichts anderes beschließt", "aggregierten Kanal", "Aggregierter Kanal",
 "KZVen · MVZ-Verbünde · PVS-Hersteller", "über", "Datenraum für die Zahnmedizin",
 "Deutschland", "Deutschland", "GDNG (in Kraft, 2024) · FDZ Gesundheit", "BfArM",
 "Das Forschungsdatenzentrum Gesundheit beim BfArM erhält bereits die GKV-Abrechnungsdaten. Der Entwurf des GeDIG sieht die koordinierende Zugangsstelle beim BfArM vor.",
 "GeDIG", "GeDIG im Bundestag · Stand November 2026",
 "Abschluss", "Wer 2029 angebunden ist,", "wird zum natürlichen Partner", "der Zugangsstellen für Gesundheitsdaten.",
], """Der Europäische Gesundheitsdatenraum ist schon in Kraft und hat Termine: Zugangsstellen im März zweitausendsiebenundzwanzig,
 Sekundärnutzung im März zweitausendneunundzwanzig und medizinische Bilder zweitausendeinunddreißig. Die meisten Praxen sind
 Kleinstunternehmen und standardmäßig befreit: Um teilzunehmen, braucht es einen aggregierten Kanal, über die Kassenzahnärztlichen
 Vereinigungen, die MVZ-Verbünde oder die Softwarehersteller. Deutschland ist schon weiter: Das Gesundheitsdatennutzungsgesetz ist seit
 zweitausendvierundzwanzig in Kraft, und das Forschungsdatenzentrum beim BfArM erhält bereits die Abrechnungsdaten der gesetzlichen
 Krankenversicherung. Das GeDIG, das im Bundestag beraten wird, soll die koordinierende Zugangsstelle beim BfArM ansiedeln. Wer
 angebunden ankommt, wird zum natürlichen Partner.""",
 ["Der Europäische Gesundheitsdatenraum", "Sekundärnutzung im", "Die meisten Praxen", "Deutschland ist schon", "Wer angebunden"]),

"p08": ([
 "Welche Technologie steckt hinter Dental Data?", "Welche Technologie steckt hinter Dental Data?",
 "Animierte Präsentation von Dental Data: Microsoft im Knoten, offene europäische Standards an den Grenzen.",
 "Quellen: Dental Data · Technologie und Unternehmen (Wissensbasis) · Microsoft und Azure sind Marken der Microsoft Corporation; als Text genannt",
 "Eröffnung", "Dental Data · Frage 8", "Welche Technologie steckt hinter", "Dental Data", "?",
 "Die Regel", "Eine einfache Regel", "Microsoft", "Azure", "Daten in der EU", "Im Knoten", "An der Grenze: offene Standards",
 "Im Knoten", "Im Knoten:", "Microsoft", "Konnektor auf Microsoft Azure", "Mit den Daten in der Europäischen Union.",
 "integriert", "Integriert", "In die Praxisverwaltungssoftware.", "bereitgestellt", "Bereitgestellt von Partnern", "Integratoren und Azure-Partner.",
 "An der Grenze", "An den Grenzen:", "offene europäische Standards", "gaiax", "Gaia-X", "protokoll", "IDSA", "eclipse", "Dataspace Protocol",
 "eclipse edc", "Eclipse EDC", "verifizierbare", "Verifizierbare Nachweise", "fhir", "FHIR", "dicom", "DICOM", "healthdcatap", "HealthDCAT-AP",
 "Offen für alle", "Jeder kann sich anbinden,", "auch ohne Microsoft", "Knoten auf Azure", "Teilnehmer ohne Microsoft",
 "Offene Standards", "Bindet sich genauso an",
 "Erfahrung", "Wir fangen nicht bei null an:", "drei echte Datenräume", "Global Data Care", "Gesundheit, auf Gaia-X und Pontus-X.",
 "PROCUREDATA", "Öffentliche Beschaffung.", "EcoDataNet", "Abfall und Kreislaufwirtschaft.",
 "Demonstratoren, gefördert von der SEDIA (2024–2026), mit eigenen Konnektoren auf Eclipse-Basis.",
 "Abschluss", "Microsoft im Knoten.", "Offene Standards an den Grenzen.", "Ein zahnärztlicher Datenraum, offen für alle.",
], """Dental Data folgt einer einfachen Regel: Microsoft im Knoten, offene Standards an den Grenzen. In jedem Knoten läuft der
 Konnektor auf Microsoft Azure, mit den Daten in der Europäischen Union, integriert in die Praxisverwaltungssoftware und bereitgestellt
 von Azure-Partnern. An den Grenzen spricht der Raum offene europäische Standards: Gaia-X, das Dataspace Protokoll, Eclipse EDC,
 verifizierbare Nachweise, FHIR, DICOM und HealthDCAT-AP. So kann sich jeder Teilnehmer anbinden, auch ohne Microsoft. Und wir fangen
 nicht bei null an: Software in a Box hat bereits drei echte Datenräume entworfen und umgesetzt.""",
 ["folgt einer einfachen", "In jedem Knoten", "An den Grenzen spricht", "So kann sich", "Und wir fangen", "FIN"]),

"p09": ([
 "Was bietet Dental Data der Industrie?", "Was bietet Dental Data der Industrie?",
 "Animierte Präsentation von Dental Data: Real-World-Evidence unter Vertrag für Hersteller, KI-Unternehmen und PVS-Hersteller.",
 "Quellen: Dental Data (Wissensbasis) · KZBV (PVS-Marktanteile) · Verordnung (EU) 2025/327, Art. 54",
 "Eröffnung", "Dental Data · Frage 9", "Was bietet Dental Data der", "Industrie", "?",
 "Wer", "Für alle, die wissen müssen,", "was in der Praxis geschieht", "Implantate", "materialien", "Materialien", "künstliche", "Künstliche Intelligenz",
 "müssen", "Praxissoftware",
 "Real-World-Evidence", "Real-World-Evidence,", "ohne identifizierbare Daten", "Industrie", "Frage unter Vertrag",
 "Praxen", "Praxen", "Praxen", "Aggregierte Ergebnisse kommen zurück, niemals Akten",
 "Für die PVS", "Für die Praxissoftware:", "ein Konnektor, der Dienste hinzufügt", "Ihre PVS (DS-Win, Z1, CHARLY, EVIDENT …)",
 "Integrierter Konnektor", "Neue Dienste", "für Ihre Kunden",
 "Die Regeln", "Die Regeln", "ändern sich nicht", "Ein Vertrag für jede Nutzung", "Wer, wofür und wie lange.", "nur aggregierte",
 "Nur aggregiert", "Keine identifizierbaren Daten verlassen die Praxis.", "niemals", "Niemals Werbung", "Der EHDS verbietet es (Art. 54).",
 "Abschluss", "Echte Evidenz,", "geordnet und unter Vertrag.", "Für die Industrie und die zahnärztliche Software.",
], """Für die Dentalindustrie ist Real-World-Evidence viel wert. Hersteller von Implantaten und Materialien sowie Unternehmen für
 künstliche Intelligenz müssen wissen, wie sich ihre Produkte in der Praxis bewähren. Dental Data bietet ihnen diese Evidenz geordnet und
 unter Vertrag: Fragen, die in den Praxen beantwortet werden, und aggregierte Ergebnisse, die ohne identifizierbare Daten zurückkommen.
 Für die Hersteller von Praxissoftware ist der Konnektor ein Baustein, der sich in ihr Produkt integriert und ihren Kunden neue Dienste
 eröffnet. Die Regeln ändern sich nicht: ein Vertrag für jede Nutzung, nur aggregierte Ergebnisse und niemals Werbung. Echte Evidenz,
 geordnet und unter Vertrag.""",
 ["Für die Dentalindustrie", "Dental Data bietet", "Für die Hersteller", "Die Regeln ändern", "Echte Evidenz"]),

"p10": ([
 "Wie macht man bei Dental Data mit?", "Wie macht man bei Dental Data mit?",
 "Animierte Präsentation von Dental Data: das Partnerprogramm in Deutschland, der Fahrplan und wie Sie mitmachen.",
 "Quellen: Dental Data · Partnerprogramm Deutschland und Fahrplan (Wissensbasis) · Keine veröffentlichten Preise",
 "Eröffnung", "Dental Data · Frage 10", "Wie macht man bei", "Dental Data", "mit?",
 "Wir suchen", "Wir suchen", "Hersteller von Praxissoftware und einen MVZ-Verbund", "Erstes Projekt mit Qualitätsindikatoren",
 "Projekt", "Erstes Projekt 2027",
 "Finanzierung", "Der eigene Anwendungsfall", "finanziert den Konnektor", "Für den Hersteller ein neuer Dienst, für den Verbund ein interner Anwendungsfall. Der Betrag hängt von der Zahl der Praxen ab und wird im Gespräch festgelegt.",
 "Fahrplan", "Der", "Fahrplan", "2027", "Integration und erstes Projekt", "erweitern", "2027–2029",
 "Netz erweitern und an Konsultationen teilnehmen", "katalogisierter", "2029", "Katalogisierter Datensatz für die nationale Zugangsstelle",
 "danach", "2029–2031", "Linie für zahnärztliche Bilder",
 "Wir wollen auch sprechen mit", "Wir wollen auch sprechen mit…", "KZBV · GKV-Spitzenverband", "bundeszahnärztekammer", "BZÄK",
 "institut", "IDZ", "gematik", "gematik", "bfarm", "BfArM",
 "Sprechen wir?", "Sprechen wir?", "partners@softwareinabox.eu", "+34 601 398 868", "www.dentaldata.org",
], """In Deutschland suchen wir Hersteller von Praxissoftware, die den Konnektor ihren Kunden als weiteren Dienst anbieten wollen, und
 einen MVZ-Verbund für ein erstes Projekt mit Qualitätsindikatoren. Der Hersteller gewinnt einen neuen Dienst, der Verbund nachweisbare
 Qualität. Zweitausendsiebenundzwanzig kommen die Integration und das erste Projekt; bis zweitausendneunundzwanzig erweitern wir das Netz,
 und dann entsteht ein katalogisierter Datensatz für die nationale Zugangsstelle; danach die zahnärztlichen Bilder. Wir wollen auch mit
 der Kassenzahnärztlichen Bundesvereinigung sprechen, mit der Bundeszahnärztekammer, ihrem Institut, der gematik, dem BfArM und den
 Krankenkassen. Sprechen wir? Schreiben Sie an partners at softwareinabox punkt eu.""",
 ["In Deutschland suchen", "Der Hersteller gewinnt", "Zweitausendsiebenundzwanzig kommen", "Wir wollen auch", "Sprechen wir?"]),

"p11": ([
 "Was bauen wir auf Microsoft Azure?", "Was bauen wir auf Microsoft Azure?",
 "Animierte Präsentation von Dental Data: die Architektur des zahnärztlichen Datenraums mit Komponenten von Microsoft Azure und dem Eclipse-EDC-Konnektor.",
 "Quellen: Dental Data · technisches Dokument (v1.3) und MVP-Vorschlag (v1.4) · Offizielle Microsoft-Symbole (Azure, Microsoft Entra und Microsoft Fabric), gemäß ihren Bedingungen für Architekturdiagramme verwendet · Microsoft, Azure, Entra, Fabric und die Namen ihrer Dienste sind Marken der Microsoft Corporation",
 "Eröffnung", "Dental Data · Frage 11", "Was bauen wir auf", "Microsoft Azure", "?",
 "Die Regel", "Eine Regel leitet das Design", "Grenze · offene Standards", "Knoten · Microsoft Azure", "Microsoft", "im Knoten",
 "Offene Standards an der Grenze",
 "Die Praxis", "1 · In der", "Praxis", "Röntgengerät", "Röntgenbild, DVT", "DICOM-Gateway", "DICOM-Gateway", "Orthanc · Open Source",
 "pseudonymisiert", "An der Quelle pseudonymisiert", "ohne Daten, die den Patienten identifizieren",
 "Der Datenknoten", "2 · Der", "Datenknoten", "auf Azure", "Datenknoten · Microsoft Azure", "azure health", "Azure Health Data Services",
 "die Akte", "Akte · FHIR", "das Bild", "Bild · DICOM", "microsoft fabric", "Microsoft Fabric", "bereitet die Analyse vor",
 "onelake", "OneLake", "offene Formate",
 "Sicherheit", "3 · Eine Schicht für", "Sicherheit und Identität", "Sicherheit und Identität · rund um alles",
 "entra id", "Microsoft Entra ID", "Identitäten", "key vault", "Azure Key Vault", "Schlüssel und Geheimnisse", "defender",
 "Microsoft Defender for Cloud", "Schutz", "sentinel", "Microsoft Sentinel", "Überwachung",
 "Die Grenze", "4 · Die", "Grenze", ": der Eclipse-EDC-Konnektor", "Grenze · offene Standards", "azure kubernetes", "Azure Kubernetes Service",
 "wo er läuft", "Eclipse", "Eclipse-EDC-Konnektor", "Open Source", "veröffentlicht", "Katalog", "HealthDCAT-AP",
 "verhandelt", "Vertrag", "ODRL", "weist sich", "Nachweise", "Gaia-X",
 "Die KI", "5 · Die", "KI", ": das Modell reist, die Daten nicht", "azure machine", "Azure Machine Learning",
 "föderiertes Lernen · NVIDIA FLARE", "Praxis A", "Praxis B", "Praxis C", "das Modell reist", "das Modell reist", "das Modell reist",
 "vertrauliches Rechnen", "Vertrauliches Rechnen", "schützt die Daten während der Verarbeitung", "microsoft foundry", "Microsoft Foundry",
 "Entwürfe, die der Zahnarzt prüft",
 "Der Weg", "Der Weg eines Röntgenbilds", "Praxis", "DICOM-Gateway", "Azure Health Data Services", "Microsoft Fabric und OneLake",
 "Eclipse EDC", "auf Azure Kubernetes Service", "Europäisches Netz", "andere Praxen", "Sicherheit und Identität",
 "Microsoft Entra ID · Azure Key Vault · Microsoft Defender for Cloud · Microsoft Sentinel", "identifizierbares Datum",
 "Kein identifizierbares Datum verlässt den Knoten",
 "Abschluss", "Microsoft im Knoten.", "Offene Standards an der Grenze.", "So bauen wir Dental Data auf Microsoft Azure.",
], """Das bauen wir auf Microsoft Azure für Dental Data. Eine Regel leitet das Design: Microsoft im Knoten, offene Standards an der
 Grenze. In der Praxis verlässt das Röntgenbild das Gerät über ein Open-Source-DICOM-Gateway, Orthanc, und wird an der Quelle
 pseudonymisiert. Im Datenknoten speichert Azure Health Data Services die Akte in FHIR und das Bild in DICOM. Microsoft Fabric und
 OneLake bereiten die Daten für die Analyse vor. Die Sicherheit kommt von Microsoft Entra ID, Azure Key Vault, Microsoft Defender for
 Cloud und Microsoft Sentinel. An der Grenze arbeitet der Eclipse-EDC-Konnektor, bereitgestellt auf Azure Kubernetes Service. Er
 veröffentlicht den Katalog in HealthDCAT-AP, verhandelt ODRL-Verträge und weist sich mit Gaia-X-Nachweisen aus. Die künstliche
 Intelligenz wird mit Azure Machine Learning und föderiertem Lernen trainiert: Das Modell reist zu jeder Praxis, und die Daten bleiben,
 wo sie sind. Vertrauliches Rechnen schützt die Daten sogar während der Verarbeitung, und Microsoft Foundry schreibt Berichtsentwürfe,
 die der Zahnarzt prüft. So folgt jedes Röntgenbild einem sicheren und kontrollierten Weg, von der Praxis zum Modell, ohne dass ein
 identifizierbares Datum den Knoten verlässt.""",
 ["Das bauen wir", "In der Praxis verlässt", "Im Datenknoten", "Die Sicherheit kommt", "An der Grenze arbeitet", "Die künstliche", "So folgt jedes", "FIN"]),
}
