# Fünfte unabhängige Prüfung zu Schritt 5

**Die beiden Prüfungen am 13.12.2026 ergaben keinen weiteren belegten Fehler. Die Schutzprobe zu REQ-19 bleibt rot.** Zwei neue, unbeteiligte Codex-Kontexte prüften nach der [vierten Runde](runde-4.md) getrennt und rein lesend den gesamten lokalen Stand. Sie erhielten denselben Auftrag mit den jeweiligen Rollen, allen Entscheidungen und Grenzen, den vollständigen Arbeitsbäumen, den Belegen und den vorab erfassten Listen. Keiner erhielt den anderen Bericht vor seinem eigenen Ergebnis. Während der Prüfung liefen keine Tests und keine Änderungen.

Die [öffentliche Liste](runde-5/stand.tsv) umfasst 54 Pfade einschließlich der Nachträge aus Schritt 4. SHA-256 der Liste ist `1232d779fbae2352aa2038d7fb96b54f0e4d771b58c06baa686a176c6bd57dc9`. Die gemeinsame Kennung über 644 Pfade gemäß dem [Verfahren der ersten Runde](runde-1.md) ist `302ed931e59d214d6ecbf0a8a927ea8c2cfecad340d5bd54b2b0a9284fdafd62`. Die Listen aller drei Klassen waren vor und nach beiden Prüfungen bytegleich. Die drei Indizes waren leer. Die Listen bezeichnen den Prüfgegenstand vor der anschließenden Dokumentation dieser Ergebnisse.

## Bug-Scan in `/root/zustand_fuenf`

Zu REQ-18 verfolgte der Prüfer die Binärsignatur, Textdekodierung, Ereigniszuordnung, getrennte Schalter, Konflikt und Rücknahme. Es gab keinen weiteren belegten Übergangsfehler. Der Prüfer bestätigte den offenen Schutzfall mit Priorität 1 in REQ-19 und die zwei weiteren statischen Risiken. Zu REQ-20 bis REQ-23 verfolgte er die neutralen Medienwege, die Lizenzsperre, die getrennten Eingaben und Schalter sowie die Rücknahme. Zu REQ-24 bis REQ-26 verfolgte er die Quell- und Zeitgrenzen, die korrigierte Ausgabe, die lokale Wissensanbindung und die Designausgaben einschließlich Konfliktschutz.

## Code-Review in `/root/review_fuenf`

Zu REQ-18 verglich der Prüfer die Binärbeigabe, beschädigten Text, Statuszeilenvertrag, Clientzuordnung, Konflikt und Rücknahme mit Vertrag und öffentlichen Tests. Er fand keinen weiteren belegten Implementierungsfehler. Zu REQ-19 bestätigte er die Unterscheidung zwischen dem roten Schutzfall und den beiden noch nicht praktisch geprüften weiteren Risiken. Zu REQ-20 bis REQ-23 bestätigte er die Nachweise der neutralen Komposition, abgewiesenen Auswahl, getrennten Schalter und lokalen Testausgaben. Zu REQ-24 bestätigte er den Vergleich mit dem ursprünglichen Wochensoll und den zusätzlichen Nachweis der korrigierten Zeitangabe. Zu REQ-25 und REQ-26 prüfte er die Testgrenzen für Wissenssuche, Lesen, Rückfall, Folien und Konzeptausgabe.

## Auswirkungen und Grenzen

Die [regulären Läufe](tests.md) und die [gemeinsame Installation mit allen Rücknahmen](runde-5/gemeinsam.txt) bestanden. Die konkreten privaten Befunde mit Fundstellen, Auswirkungen, Gegenproben und der Abgrenzung zurückgestellter Arbeit stehen je Klasse in `.aios/belege/schritt-5/runde-5.md` und `runde-4.md`. Beide Prüfer halten die grüne Suite für einen Commit in B wegen des zusätzlichen roten Falls für nicht nachgewiesen. Der betroffene Zusammenbau ist nicht produktiv freigegeben. Für A und C sind die aktuellen regulären Tests grün. In keiner Klasse liegt ein Prototyp. Die Prüfungen ersetzen weder den noch offenen Nachhervergleich noch die Abnahme.

Die [Übergabe](../../../pruefungen/umbau-aios-coding/schritt-5-uebergabe.md) nennt die Grenzen der Testziele und die zeitliche Abweichung einer früheren Installationsprobe. Es gab keine native Aktivierung und keine echte Dienstverbindung. Beide Prüfungen waren statisch.
