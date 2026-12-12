# Erste Prüfung der Mac-Nacharbeit

**Stand vor der zweiten Korrektur am 12.12.2026.** Dieser Stand blieb wegen eines Befunds des Bug-Scans lokal. Die folgenden Zahlen gehören nur zur ersten Runde. Die [aktuellen Testergebnisse](tests.txt) und die [Übergabe](../../../../pruefungen/umbau-aios-coding/schritt-3-uebergabe.md) berücksichtigen die spätere Nacharbeit.

## Abgegrenzter Stand

- Ausgangspunkt `eed9da2`. In der Nacharbeit waren zunächst 17 Pfade betroffen. Für den gesamten Schritt ab `48dc0d0` wurden 338 Pfade einschließlich entfernter und unversionierter Pfade aufgelistet. Die lokale Liste aus Prüfsumme, Rechten und relativem Pfad hatte SHA-256 `2853f1bcccc26c0aadacf027210072e27e3e961fe57251b62de97a39b5715c9e`. Sie enthält auch entfernte Namen und bleibt außerhalb des Repos.
- 192 Dateien im ersten Prüfstand. SHA-256 der damaligen Liste `d496bd7732289eae6b09b22c4256d75c59ad95c100dabcf4c3d0ad25681f237f`. Auf dem Mac liefen mit `sh pruefungen/umbau-aios-coding/schritt-3/testprofil.sh` 264 Tests unter Python 3.13.16 in 588,136 Sekunden und unter dem System-Python 3.9.6 in 731,908 Sekunden. Identische Namen, alle erfolgreich. Der erste Lauf umfasste alle 253 früheren Fälle und elf neue Tests.
- Die beiden zusätzlichen Aufrufe mit `--abbruchmatrix` und `--ruecknahmematrix` bestanden mit 115 und 114 Positionen in 350,110 und 346,158 Sekunden. Die Läufe überlappten sich. Den [Produktivvergleich](../../../../pruefungen/umbau-aios-coding/schritt-3/produktiv.md#nacharbeit-auf-dem-mac) nach dieser Runde nahm die Hauptsession um 11:52:59 Uhr vor.

## Unabhängige Prüfung und Entscheidung

Zwei frische Codex-Prüfer erhielten den gesamten Stand in getrennten Kontexten einschließlich der neuen Dateien, der Belege, der Übergabe und des Antwortentwurfs. Beide prüften nur lesend. Die Hauptsession führte die Tests aus. Der Abgleich des privaten Archivs wurde aus dem Nachtlauf übernommen. Keiner der beiden Prüfer griff auf die produktive Ablage zu.

Das Code-Review prüfte Anforderungen, Aufrufstellen, Gegenproben und Dokumentation und verglich die 338 Pfade mit der Liste. Es meldete keinen neuen wichtigen Fehler. Der Bug-Scan fand dagegen einen konkreten Fehler zu REQ-07. Direkt nach der Vorprüfung konnte ein Austausch des Zustandsordners dazu führen, dass der Installer die Sperrdatei im fremden Ordner anlegte. Der Test für einen schon vor der Ausführung ausgetauschten Ordner traf diesen Zeitpunkt nicht.

Die [Gegenproben](rot.txt) bestätigten den Befund. Zusätzlich konnten eine Sicherungskopie, ihr Nachweis oder ein vorbereitetes Journal in einem fremden Ersatzordner landen. Eine nach der ausführlichen Prüfung ausgetauschte Journaldatei konnte bis zum Zielnamen gelangen. In der Folge wurden die Übernahme und die beiden neuen Tests am selben Auftrag weiterbearbeitet. Die neue Fassung prüft die tatsächlichen Verzeichnisobjekte vor dem Schreiben und die vorbereitete Journaldatei erneut vor dem Tausch. Sie legt für die Übernahme weder einen Sperrordner noch eine Sperrdatei an. Die von Axel zurückgestellte zusätzliche Verzeichnissperre ist davon unabhängig.

Die erste Korrektur betraf den vor Ausführung geänderten Ordner. Der zweite Durchgang betraf den Wechsel nach dieser Vorprüfung und das vorbereitete Journal. Die fünf gezielten Tests mit dem Filter `REQ_07_adoption_` bestanden danach in 19,019 Sekunden. Die neue Kontrolle der fehlenden Sperrdatei kam vor den erneuten vollständigen Läufen hinzu.
