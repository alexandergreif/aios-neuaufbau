# Schritt 6. Produktive Ablage vor und nach den Arbeiten

Stand 13.12.2026. **Alle festen Einträge, alle Zugangsmetadaten und alle Git-Einträge der produktiven Ablage sind unverändert.** Verändert haben sich fünf bewegliche Einträge. Ihre Ursache lässt sich aus den Messungen nicht ableiten.

Gemessen wurde mit dem [bestehenden Messskript](../../../pruefungen/umbau-aios-coding/hash_basis.py). Die Messlisten bleiben privat und liegen nicht im Repo. Ausgewertet wurden nur Zählwerte, Gruppenprüfsummen und der Name des erfassten Bereichs aus der versionierten Regeltabelle des Skripts. Es wurden keine Inhalte und keine einzelnen Dateinamen gelesen.

| Gruppe | Vorher, 13.12.2026 14:43:59 | Nachher, 13.12.2026 19:14:37 | Ergebnis |
| --- | ---: | ---: | --- |
| Alle Zeilen | 892 | 896 | vier neue Zeilen |
| Feste Einträge | 319 | 319 | Gruppenprüfsumme gleich |
| Zugangsmetadaten | 14 | 14 | Gruppenprüfsumme gleich |
| Git-Einträge | 6 | 6 | Gruppenprüfsumme gleich |
| Bewegliche Einträge | 573 | 577 | fünf Abweichungen |
| Nicht lesbar | 0 | 0 | |

Die Zeilen für Zugangsmetadaten und Git-Einträge sind in den Gesamtzahlen enthalten. Beide Listen haben eindeutige Schlüssel. Die Zeiten stammen aus den Messköpfen und gelten für Berlin.

## Prüfsummen der Datenzeilen

Gebildet wie im [Vergleich zu Schritt 5](../schritt-5/produktiv.md#prüfsummen-der-datenzeilen): SHA-256 über die Datenzeilen der Gruppe in Dateireihenfolge. Das Messskript ist gegenüber dem Commit unverändert, SHA-256 `b9e487e88d21c4f1988b30f940fcc811af35a71b6e8487710f4734f19956f9ed`.

| Datenzeilen | SHA-256 vorher | SHA-256 nachher |
| --- | --- | --- |
| Alle | `ad8b4753e833f69aa148aee11b8604cbb34d01a0a6e9ced602f39c84d6be65ed` | `0e0529791f4dac9586e726f3026ab06d49caee217f526e0019d68ba6c4b3de3e` |
| Fest | `29fb2d7f524c45ee79c6d13eb30fd0a94b319a6443e182943b70ebbb9b182f1f` | `29fb2d7f524c45ee79c6d13eb30fd0a94b319a6443e182943b70ebbb9b182f1f` |
| Beweglich | `51046c70d27b087086123cd5e52764a26064866c3e4919a5bb33e48f08ea94d9` | `31509c1c90ba89e25ea1b652cab9ffc295c1d0b5178ffae234ff05e0d72a41ce` |
| Zugangsmetadaten | `33151453abc168d2b74775a5d1cf6cabfcf2fe218cea5e800281d3bf13e863a9` | `33151453abc168d2b74775a5d1cf6cabfcf2fe218cea5e800281d3bf13e863a9` |
| Git | `c3816d006b98684c0b36e4d0e475198eddddda4efe31603f638834017b8dfecf` | `c3816d006b98684c0b36e4d0e475198eddddda4efe31603f638834017b8dfecf` |

Die Prüfsumme der festen Einträge ist dieselbe wie in Schritt 5.

## Die fünf Abweichungen

| Bereich | Art | Zahl |
| --- | --- | ---: |
| `.claude/plugins/known_marketplaces.json` | Inhalt geändert | 1 |
| Ordner `.codex`, Einträge direkt im Ordner | neu | 4 |

Dieselbe Datei der Plugin-Marktplätze wich schon im [Vergleich zu Schritt 5](../schritt-5/produktiv.md) und im [gesonderten Lauf von Schritt 4](../schritt-4/produktiv.md) ab. Größe und Rechte wurden hier nicht einzeln ausgewertet.

Die vier neuen Zeilen sind Einträge der obersten Ebene im Ordner `.codex`. Das Messskript erfasst dort Namen und Typ, aber keinen Dateiinhalt. Alle vier haben den Typ Datei. Die Schlussmessung von Schritt 5 hatte ebenfalls 896 Zeilen. Ob es dieselben vier Einträge sind, wurde nicht verglichen.

Im Messzeitraum liefen die beiden Hauptclients im normalen Betrieb: diese Claude-Sitzung in T3 Code und die lesenden Codex-Prüfer, die T3 über die reguläre Codex-Installation gestartet hat. Das ist eine mögliche Erklärung für die vier neuen Einträge im Codex-Ordner. Belegt ist sie nicht. Die Namen der Dateien wurden nicht gelesen.

Die Clientläufe und die Hook-Freigabe schreiben in ihre Testprofile und Exportordner unter `/private/tmp`. Der Selbsttest verwendet zusätzlich einen eigenen temporären Ordner des Systems. Der Arbeitsordner der Sitzung liegt ebenfalls unter `/private/tmp`. Ein Schreibzugriff der Skripte auf `~/.claude`, `~/.codex`, `~/.agents`, das AIOS-Profil, die Runtime, `~/Library/LaunchAgents` oder die crontab ist nicht vorgesehen. Die festen Einträge zeigen keinen.

## Grenzen

- Die Gruppenprüfsumme der 14 Zugangsmetadaten ist eine andere als in der Schlussmessung von Schritt 5. Die Änderung lag vor der Vorher-Messung dieses Schritts und ist nicht untersucht. Verglichen werden dort nur Größe, Änderungszeit und Rechte.
- Der Vergleich zeigt zwei Zeitpunkte. Zwischenzeitliche und wieder zurückgenommene Änderungen schließt er nicht aus. Er nennt keinen Verursacher.
- Die Nachher-Messung enthält keine eigene Hook-Freigabe durch Axel. Den Dialog im Testprofil hat er später zurückgestellt.
- Der Vergleich deckt nur die erfassten Bereiche des Messskripts ab.
