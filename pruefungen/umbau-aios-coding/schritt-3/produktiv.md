# Produktive Ablage vor und nach den Testläufen

**Alle 319 festen Einträge sind unverändert.** Bei den ursprünglich 577 beweglichen Einträgen zeigt der direkte Vergleich vier Abweichungen. Die vollständige Unverändertheit aller 896 Einträge lässt sich daher nicht bestätigen.

| Vergleich | Fest | Beweglich |
| --- | ---: | ---: |
| Vorher gegen Schritt 1 | 0 | 250 |
| Vierte Zwischenmessung gegen Vorher | 0 | 4 |
| Nachmessung gegen Schritt 1 | 0 | 252 |
| Nachmessung gegen Vorher | 0 | 4 |

Zeit der ersten Aufnahme war 12.12.2026 00:16:39, die Nachmessung stammt vom 12.12.2026 02:25:08. Alle Zeiten gelten für Berlin. Verwendet wurde das unveränderte [Prüfskript](../hash_basis.py) mit der [Basis aus Schritt 1](../hash-basis.tsv). Die erste Aufnahme enthält 896 Einträge, die Nachmessung enthält 894. Kein Eintrag ist als unlesbar vermerkt. Für 14 Dateien mit Zugangsdaten gingen ausschließlich Metadaten ein.

## Abweichungen im Lauf

Der Hash der vom Skript als beweglich eingestuften Datei `~/.claude/plugins/known_marketplaces.json` änderte sich. Rechte `0644` und Größe 1.291 Bytes blieben gleich. Ihre Änderungszeit lief von 00:09:17 auf 02:25:08. Zwei Zwischenprüfungen zeigten Aktualisierungen um 00:48:27 und 01:11:05 Uhr. Zu beiden Zeitpunkten passte das jüngste der fünf gezielt abgefragten Felder `lastUpdated` zur jeweiligen Dateiänderungszeit. Der Befund ist mit einer Aktualisierung des Pluginverzeichnisses vereinbar. Der Vergleich identifiziert weder den schreibenden Prozess noch die geänderten Felder. Diese Datei wurde im Auftrag nicht beschrieben oder zurückgesetzt.

Bei `~/.codex/config.toml` erfasst das Skript ausschließlich Metadaten. Die Änderungszeit lief vom 11.12.2026 um 23:15:32 auf den 12.12.2026 um 01:22:37. Die erste Zwischenmessung mit dieser Abweichung zeigte eine Änderung vom 12.12.2026 um 01:22:37. Rechte `0600` und Größe 13.286 Bytes sind gleich. Ob sich der Inhalt änderte und welcher Prozess diese Datei schrieb, ist damit nicht feststellbar. Es gab keinen inhaltlichen Zugriff auf die Datei durch den Prüfablauf und keinen Rücksetzversuch. Die 13 anderen Metadatensätze für Zugangsdateien sind gegenüber dem Start unverändert.

Das Prüfskript ordnet [beide Pfade als beweglich ein](../hash_basis.py#L78). Die isolierten Testprozesse hatten keine Schreibrechte in diesen Verzeichnissen. Keine der Beobachtungen wird als Beweis einer bestimmten Ursache gewertet.

Die vierte Zwischenmessung vom 12.12.2026 01:58:58 enthielt 894 Einträge. Gegenüber dem Start fehlten die beiden Namen `~/.codex/memories_1.sqlite-shm` und `~/.codex/memories_1.sqlite-wal`. Für diese SQLite-Begleitdateien vergleicht das Skript [nur Namen und Typ](../hash_basis.py#L294). Die Datenbank und die Inhalte der Begleitdateien wurden nicht gelesen. Beide Namen fehlten auch in der Nachmessung. Ein Verursacher ist aus dem Vergleich nicht abzuleiten.

## Bereits vor dem Start vorhandene Unterschiede

Zur Nachmessung kamen zwei fehlende Namen hinzu. Alle anderen Befunde nach Art und Pfad stimmen mit der ursprünglichen Liste überein. Das Skript meldet dabei Art und Pfad. Erst der direkte Vergleich der beiden Aufnahmen deckt auch einen erneuten Inhaltswechsel an einem schon abweichenden Pfad auf.

- 230 Metadatenabweichungen betreffen 229 Einträge unter den Codex-Skills und die Codex-Konfiguration.
- 14 neue Einträge betreffen neun Einträge unter den Claude-Skills und fünf Codex-Zustandsdateien.
- Fünf Inhaltsabweichungen betreffen zwei Einträge unter den Codex-Skills, deren Sperrdatei und zwei Claude-Pluginlisten.
- Eine alte, von Axel bereits am 10.12.2026 als gelöscht bestätigte Datei fehlt gegenüber Schritt 1.

## SHA-256 und Verfahren

Die vollständigen Aufnahmen und Vergleichslisten bleiben lokal außerhalb der Repos. Die Summen der TSV-Daten beziehen sich auf die Eintragszeilen in Skriptreihenfolge einschließlich Zeilenende, ohne Kommentarzeilen. Die Summe für Zugangsdateien bezieht sich nur auf diese 14 Metadatenzeilen.

| Eingabe | SHA-256 |
| --- | --- |
| Skript | `b9e487e88d21c4f1988b30f940fcc811af35a71b6e8487710f4734f19956f9ed` |
| Referenz aus Schritt 1 | `99e9ad1527947ff1131010744c03ebdaf427d0e67b4bd82854038e8dc904018c` |
| Vorher, 896 Einträge | `395e0acd2bf6618049f9415144132365d0247910007fada05cb5e457922155d7` |
| Vierte Zwischenmessung, 894 Einträge | `5cf8c97ad0f3d2773a9e53231ccf81b7720c8e319ae7413ec5a6efcac4cb7690` |
| Nachmessung, 894 Einträge | `5109479c8af8ac8b7cb2231c34c10b713b4a5d12098c44ed3979299888c5813a` |
| Feste Einträge in beiden Aufnahmen | `29fb2d7f524c45ee79c6d13eb30fd0a94b319a6443e182943b70ebbb9b182f1f` |
| Metadaten der Zugangsdateien vorher | `28bab9d32ec7b3e6459a34fae4581dae5c7e5170bf89642874d7c5eb063bbcd2` |
| Metadaten der Zugangsdateien Nachmessung | `c6ce2c4308086c72a920355ce161b4c204429701a249c5f3ee24c5b910f13b73` |
| Abweichungsliste gegen Schritt 1, vorher | `7f76819c94345ca51e46e7fe53b49803a7671086a8d40a5dbdfecf76f98c4c76` |
| Abweichungsliste gegen Schritt 1, Nachmessung | `8e5521242e4d1d786a957cb5a7ef6cb1cdb6b9835873438e8ac1c6459a49eef5` |
| Direkte Abweichungsliste | `97157d80475170cf7925693dc5b4f800d3d3bed66c22463c4e158614c3a797df` |

Für einen erneuten Vergleich einen neuen, privaten Ordner außerhalb der Repos verwenden. Die Momentaufnahmen können private Pfade enthalten. Keine Rohdaten in das öffentliche Repo übernehmen. Der isolierte Testbefehl selbst erstellt keine Aufnahme der produktiven Ablage.

```sh
umask 077
dir=$(mktemp -d)
basis=pruefungen/umbau-aios-coding
python3 -B "$basis/hash_basis.py" --ausgabe "$dir/vorher.tsv"
python3 -B "$basis/hash_basis.py" --vergleich "$basis/hash-basis.tsv" > "$dir/start.txt"
sh "$basis/schritt-3/testprofil.sh"
python3 -B "$basis/hash_basis.py" --vergleich "$dir/vorher.tsv" > "$dir/direkt.txt"
python3 -B "$basis/hash_basis.py" --vergleich "$basis/hash-basis.tsv" > "$dir/ende.txt"
python3 -B "$basis/hash_basis.py" --ausgabe "$dir/nachher.tsv"
```

Die Momentaufnahmen belegen die Unterschiede zum jeweiligen Messzeitpunkt. Zwischenzeitliche und wieder rückgängig gemachte Schreibvorgänge wären durch zwei Hash-Stände allein nicht feststellbar. Die Trennung der Testprofile und die macOS-Schreibsperre sind zusätzliche Schutzmaßnahmen. Eine gesonderte Kontrollprobe unter derselben Schreibregel erzeugte eine Datei im künstlichen Home. Bei einer vorbereiteten künstlichen Vergleichsdatei außerhalb des erlaubten Testordners scheiterte schon `os.open` mit `O_WRONLY` und `EPERM`. Ihr Inhalt blieb gleich. Für diese Gegenprobe wurde kein produktiver Pfad angesprochen.
