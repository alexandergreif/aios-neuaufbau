# Schritt 5. Direkter Vergleich der produktiven Ablage

**Alle 319 festen Einträge sind vor und nach Schritt 5 gleich.** Bei einer beweglichen Datei im Verzeichnis der bekannten Plugin-Marktplätze unterscheiden sich Änderungszeit und Inhaltshash. Größe und Rechte blieben gleich. Es gab keine hinzugekommenen oder entfernten Einträge. Die Messung belegt den erreichten Teilstand. Sie ist keine Abnahme.

## Messzeiten und Umfang

Die Zeitangaben stammen aus den jeweiligen Messköpfen und gelten für Berlin. Der direkte Vergleich verwendet ausschließlich die beiden Messungen für Schritt 5. Die Zeilen für Zugangsmetadaten und Git-Zustände sind in den Gesamtzahlen enthalten.

| Messung | Zeitpunkt | Gesamt | Fest | Beweglich | Zugangsmetadaten | Git | Unbekannt oder unlesbar |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Vorher | 12.12.2026 21:39:31 | 896 | 319 | 577 | 14 | 6 | 0 |
| Nachher | 13.12.2026 09:02:46 | 896 | 319 | 577 | 14 | 6 | 0 |

Alle 14 Zugangsmetadaten und alle sechs Git-Einträge stimmen direkt überein. Das gilt auch für den festen Crontab-Eintrag. Der gesonderte lesende Verfügbarkeitscheck vor der Nachhermessung bestätigte, dass die Auskunft lesbar oder die Tabelle nachweislich leer war. Die beiden Listen liegen getrennt von den Repos im privaten Ordner mit Modus `0700`. Beide Dateien haben Modus `0600`. Der Ordner und die regulären Dateien gehören dem ausführenden Benutzer. Die Dateien haben jeweils nur einen Verzeichniseintrag. Vor dem einmaligen Nachherlauf war das Ziel frei.

## Prüfsummen der Datenzeilen

Das [Messwerkzeug](../../../pruefungen/umbau-aios-coding/hash_basis.py) und die Basisliste waren bytegleich zum Ausgangscommit `2494047`. SHA-256 des Werkzeugs ist `b9e487e88d21c4f1988b30f940fcc811af35a71b6e8487710f4734f19956f9ed`. Für jede Gruppe wurde SHA-256 über die zugehörigen Datenzeilen in Dateireihenfolge einschließlich der Zeilenenden gebildet. Kommentare und Leerzeilen bleiben außen vor. Der Einzelvergleich verwendet je Pfad die vollständige Datenzeile. Alle Schlüssel waren eindeutig.

| Datenzeilen | SHA-256 vorher | SHA-256 nachher |
| --- | --- | --- |
| Alle | `0e88b1cd2080bee2f6ece04d81ac7d0f0b701aa6ee8bb309089cf70ca2fe3f71` | `5f17f8cd2931b461592ca2a485bf65f2fb5810fb6b97d7c87bc9dcaf56269e6a` |
| Fest | `29fb2d7f524c45ee79c6d13eb30fd0a94b319a6443e182943b70ebbb9b182f1f` | `29fb2d7f524c45ee79c6d13eb30fd0a94b319a6443e182943b70ebbb9b182f1f` |
| Beweglich | `af6892b0e4e1c14b51a9d4ba1eb5cf4ab282eeedb23fade175cc48ac85dc7f81` | `172994164f0fef3281efe798a0a6567ff899ea07c57bbdd7bb1512dd3cc73771` |
| Zugangsmetadaten | `12caa317dcef81cd406b153cdaa84ad648cd725ebfea2c0a680ae63ff2f4ed1d` | `12caa317dcef81cd406b153cdaa84ad648cd725ebfea2c0a680ae63ff2f4ed1d` |
| Git | `c3816d006b98684c0b36e4d0e475198eddddda4efe31603f638834017b8dfecf` | `c3816d006b98684c0b36e4d0e475198eddddda4efe31603f638834017b8dfecf` |

## Abgrenzung zur Basis aus Schritt 1

Die Basis vom 07.12.2026 um 16:08:32 Uhr umfasst 883 Datenzeilen, davon 319 feste und 564 bewegliche. Gegenüber dieser Basis bestanden schon vor Schritt 5 genau 250 Abweichungen. Sie betrafen ausschließlich bewegliche Einträge, aufgeteilt in 243 Dateizeilen, sechs Einträge der obersten Ebene und eine Zeile mit Zugangsmetadaten. Diese 250 Abweichungen zählen nicht zum direkten Vergleich von Schritt 5. Auch gegenüber der Basis sind die festen Zeilen unverändert.

## Aussagegrenzen

Beide Aufnahmen zeigen den Zustand zu den Messzeitpunkten im Umfang des Werkzeugs. Sie bestimmen weder die Ursache der beweglichen Abweichung noch einen Verursacher. Zwischenzeitliche und wieder rückgängig gemachte Änderungen lassen sich damit nicht ausschließen. Für Zugangsdateien wurden nur Größe, Änderungszeit und Rechte verglichen. Inhalte blieben ungelesen. Für Verweise gilt das erfasste Ziel, für Sammelzeilen die zusammengefasste Prüfsumme und für Git der erfasste Kopf sowie die Prüfsummen von Status und Differenz. Ausgenommene Bereiche wie Sitzungsprotokolle, Verlauf und nicht erfasste Caches sind durch den Vergleich nicht abgedeckt.

Die [regulären Prüfergebnisse](tests.md) und die [fünfte unabhängige Prüfung](runde-5.md) gelten weiter. Die Zusatzprobe zum Bildkopierweg in REQ-19 bleibt rot. Zwei weitere Videorisiken sind statisch dokumentiert. Die Zurückstellung ist keine produktive Freigabe und hebt die Commitbedingung in B nicht auf. Die [Übergabe](../../../pruefungen/umbau-aios-coding/schritt-5-uebergabe.md) ordnet die offenen Punkte ein.
