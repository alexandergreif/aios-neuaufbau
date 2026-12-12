# Produktive Ablage vor und nach den Testläufen

**In allen drei Zeiträumen stimmten die 319 festen Einträge mit der Basis aus Schritt 1 überein.** In der Nacht wichen vier bewegliche Einträge ab. Bei der ersten Mac-Nacharbeit wich zum Schluss nur die Claude-Pluginliste vom Beginn dieser Nacharbeit ab. Die Prüfung der Skill-Kopfzeilen hat einen eigenen Ausgangsstand. Axel akzeptiert die dokumentierten Messgrenzen für isolierte Testprofile. Die Messungen belegen weder die jeweilige Ursache noch die Unverändertheit aller produktiven Dateien.

## Skill-Kopfzeilen auf dem Mac

Die Messungen vom 12.12.2026 beziehen sich auf die [Erweiterung der Skill-Felder](../schritt-3-uebergabe.md#nacharbeit-für-die-skill-kopfzeilen). Zeiten in Berlin. Das unveränderte [Messskript](../hash_basis.py) las vor der ersten Änderung und nach den Prüfungen die vorgesehenen Einträge. Keine unlesbaren Einträge. Beide Vergleichsspalten zählen nur bewegliche Unterschiede. Der erste Vergleich bezieht sich auf die Referenz vom 07.12., der zweite auf die neue Ausgangsmessung um 13:08:47 Uhr.

| Messung | Fest | Beweglich | Zu Schritt 1 | Zum Beginn | SHA-256 der Datenzeilen |
| --- | ---: | ---: | ---: | ---: | --- |
| Vor der Erweiterung, 13:08:47 Uhr | 319 | 577 | 250 | 0 | `94eb01215a3c568c3b7cb1923b197d51231287fbd3c2c1e88009323cf08f9e21` |
| Nach der ersten Testrunde, 13:30:52 Uhr | 319 | 577 | 250 | 1 | `0b195d7f841223e1e96157b1f9210bf3715a5100cb702e97e3a16311c75f425a` |
| Nach der Korrektur und erneuten Tests, 13:47:51 Uhr | 319 | 577 | 250 | 1 | `4c94caab1fe52e2939e2c6b1da204fed3e70b281fd5ca3f529b1cfa2f65e382b` |
| Nach Bug-Scan und Code-Review, 13:50:33 Uhr | 319 | 577 | 250 | 1 | `4c94caab1fe52e2939e2c6b1da204fed3e70b281fd5ca3f529b1cfa2f65e382b` |

Bei den beiden Messungen nach den Tests und beim Schlussvergleich wichen der Inhalts-Hash und die Änderungszeit der Claude-Pluginliste `~/.claude/plugins/known_marketplaces.json` vom Beginn dieser Erweiterung ab. Das ist jeweils der einzige festgestellte Unterschied zur Ausgangsmessung. Die Ursache bleibt offen. Die Messungen um 13:47:51 und 13:50:33 Uhr stimmen in allen 896 erfassten Datenzeilen überein.

Die festen Datenzeilen haben durchgängig die SHA-256-Summe `29fb2d7f524c45ee79c6d13eb30fd0a94b319a6443e182943b70ebbb9b182f1f`. Für die Metadaten der 14 Zugangsdateien gilt durchgängig `c6ce2c4308086c72a920355ce161b4c204429701a249c5f3ee24c5b910f13b73`. Diese Dateien wurden nicht inhaltlich gelesen. Die [Berechnung der Summen](#sha-256-und-verfahren) bleibt unverändert.

## Nacharbeit auf dem Mac

Aufnahmen vom 12.12.2026 um 11:30:28 Uhr vor der ersten Änderung, um 11:52:59 Uhr nach der ersten und um 12:11:15 Uhr nach der zweiten Testrunde. Die beiden weiteren Messungen folgten um 12:29:17 Uhr nach der dritten und um 12:46:33 Uhr nach der [vierten Testrunde](../../../.aios/belege/schritt-3/nacharbeit-mac/tests.txt). Nach den beiden unabhängigen Leseprüfungen folgte die Schlussmessung um 12:49:16 Uhr. Die Tests liefen in getrennten Testprofilen unter macOS. Die Messung selbst lief mit dem unveränderten [Skript](../hash_basis.py) außerhalb der Testprofile und las nur im vorgesehenen Umfang. Keine unlesbaren Einträge. Zeiten in Berlin.

| Messung | Feste Einträge | Bewegliche Einträge | Abweichungen gegenüber Schritt 1 |
| --- | ---: | ---: | ---: |
| Vor der Nacharbeit | 319 | 577 | 250 bewegliche |
| Nach der ersten Runde | 319 | 575 | 252 bewegliche |
| Nach der zweiten Runde | 319 | 577 | 250 bewegliche |
| Nach der dritten Runde | 319 | 577 | 250 bewegliche |
| Nach der vierten Runde | 319 | 575 | 252 bewegliche |
| Schlussmessung | 319 | 577 | 250 bewegliche |

Bei der Claude-Pluginliste `~/.claude/plugins/known_marketplaces.json` änderten sich Hash und Änderungszeit. Die Änderungszeit lag anfangs bei 11:27:46 Uhr, nach der ersten und zweiten Runde bei 11:51:46 Uhr, nach der dritten bei 12:27:40 Uhr und nach der vierten bei 12:39:42 Uhr. Bei der Schlussmessung lautete sie 12:48:40 Uhr. Die Größe von 1.291 Bytes und die Rechte `0644` blieben gleich.

Bei der ersten und vierten Messung nach den Tests fehlten die beiden Namen `~/.codex/goals_1.sqlite-shm` und `~/.codex/goals_1.sqlite-wal`. Bei der zweiten und dritten Messung sowie bei der Schlussmessung waren beide wieder vorhanden. Für diese SQLite-Begleitdateien zählen nur Name und Typ. Im Nachtlauf betraf die Abweichung zwei andere Begleitdateien. Weder Datenbanken noch ihre Begleitdateien wurden inhaltlich gelesen. Der Vergleich benennt keinen Verursacher.

Die Metadaten aller 14 Zugangsdateien einschließlich der Codex-Konfiguration blieben während der Nacharbeit gleich. Das ist keine Aussage über ihre Inhalte. Die frühere Abweichung aus der Nacht bleibt separat dokumentiert.

| SHA-256 der Datenzeilen wie unten beschrieben | Wert |
| --- | --- |
| Vor der Nacharbeit, 896 Einträge | `a986c32412a15e364b5d0fe6a8e9ccee01b816b32d1641c7eff6158a6baa6605` |
| Nach der ersten Runde, 894 Einträge | `e672cc6a1c0b0ce5eff01ede7cbaf87866e3dcd698b331b4b805e0ffa116de3b` |
| Nach der zweiten Runde, 896 Einträge | `6179ea1b87689f911e0d5ef22f4d76d4ea04da51e95c9f3b90626afdf56bc4ec` |
| Nach der dritten Runde, 896 Einträge | `a1930504215d29febf290ad258ecab82b0d7c81921d1d38e72ae264895715663` |
| Nach der vierten Runde, 894 Einträge | `33c1542c740451c20f7f64a03dbdce0c42f8f821691c7fc4bafb2366b7904df2` |
| Schlussmessung, 896 Einträge | `19b1fcc9e46578a0ac3c4aae52ba48ac8a6179e45c66a1699728bbf4af850e4c` |
| Feste Einträge in allen sechs Aufnahmen und in Schritt 1 | `29fb2d7f524c45ee79c6d13eb30fd0a94b319a6443e182943b70ebbb9b182f1f` |
| Metadaten der Zugangsdateien in allen sechs Aufnahmen | `c6ce2c4308086c72a920355ce161b4c204429701a249c5f3ee24c5b910f13b73` |

## Erster Nachtlauf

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
