# Erste unabhängige Prüfung zu Schritt 5

Die beiden frischen Codex-Kontexte prüften den gesamten relevanten lokalen Stand der drei Repos rein lesend. Der [öffentliche Teil](runde-1/stand.tsv) enthält 33 Pfade einschließlich der Nachträge vor Schritt 5. SHA-256 der Liste ist `b0f6922977e3fdefad21749dbeb3419872561bffc8f7a1e4017329c2a8195042`. Die neue Arbeit umfasst keine Übernahme der Freigabezeilen oder der Nachträge zu Schritt 4.

Der Vergleich der drei Pfadlisten vor und nach beiden Prüfungen ergab 547 bytegleiche Einträge und unveränderte Indizes. Je Liste sind Klasse, Branch und HEAD sowie die Vereinigung der geänderten, neuen und im Index geänderten Pfade festgehalten. Für jeden Pfad stehen Indexzustand, lokaler Zustand, gegebenenfalls Git-Modus, Objekt und Stufe sowie Dateimodus, Länge und SHA-256 im Arbeitsbaum. Die gemeinsame Kennung ist SHA-256 über drei Zeilen in der Reihenfolge A, B und C mit Klassenbuchstabe, Tabulator, SHA-256 der jeweiligen UTF-8-Liste in Kleinbuchstaben und LF. Sie lautete `79ea999dd42bb32f49f0e444fe9e0b991c297ae84a2db3e9dc9929644de7eacd`. Das ist ein Vergleich der lokalen Arbeitsstände. Die getrennte Messung der produktiven Ablage bleibt der Hauptsitzung vorbehalten.

- Der Bug-Scan in `/root/zustand_eins` meldete zu REQ-18 keinen belegten Fehler beim Wechsel von Zuständen. Zwei Befunde betrafen die Anleitungen eines optionalen Moduls.
- Das Code-Review in `/root/review_eins` meldete zu REQ-18 keinen belegten Fehler. Zwei Befunde betrafen erzeugtes HTML und die Aussagekraft eines privaten Ausgabevergleichs.

Die Befunde, Gegenproben und Änderungen vom 13.12.2026 stehen jeweils in `.aios/belege/schritt-5/runde-1.md` der betroffenen privaten Klasse. Der öffentliche Installer blieb seit dieser Prüfung unverändert. Die unabhängigen Prüfungen enthalten keine Ausführung, native Aktivierung oder Abnahme. Für den korrigierten Stand sind zwei neue Prüfungen über alle drei Arbeitsbäume erforderlich.
