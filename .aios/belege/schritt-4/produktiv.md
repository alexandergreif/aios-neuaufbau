# Vergleich der produktiven Ablage

**Am Arbeits-Mac sind alle 319 festen Einträge gegenüber Schritt 1 und seit dem Start von Schritt 4 gleich.** Bei den 14 Einträgen für Zugangsdaten sind die erfassten Metadaten seit dem Start gleich. Bei `~/.claude/plugins/known_marketplaces.json` änderten sich Zeitstempel und SHA-256. Bei den Messungen um 18:56 und 19:18 Uhr fehlten außerdem zwei Namen von SQLite-Begleitdateien unter `~/.codex`. Um 19:23:19 Uhr waren beide Namen wieder vorhanden. Beide Beobachtungen betreffen die bewegliche Gruppe und waren auch in [Schritt 3](../../../pruefungen/umbau-aios-coding/schritt-3/produktiv.md) aufgetreten. Die Ursachen sind ungeklärt.

## Messungen

Die Zeitangaben gelten für den 12.12.2026 in Berlin. Das [Messskript aus Schritt 1](../../../pruefungen/umbau-aios-coding/hash_basis.py) erfasste je nach Vorhandensein der beiden Begleitdateien 894 oder 896 Zeilen, davon 319 fest und 575 oder 577 beweglich. Kein Eintrag war unbekannt oder unlesbar. Die Hashes beziehen sich auf die Datenzeilen der jeweiligen TSV-Datei in ihrer Reihenfolge mit Zeilenende, ohne Kommentare und Leerzeilen. Die vollständigen neuen Listen blieben im privaten temporären Ordner.

| Messzeit | Vergleich mit dem Start | SHA-256 aller Datenzeilen |
| --- | --- | --- |
| 16:39:26, vor der Umsetzung | Ausgangsstand | `dd69af33e5a3f6a0c469d537f53d324375e5c70519f806360ee8feb7f080acd4` |
| 17:43:14 | Nur die Pluginliste | `124f7d7c4efa5fc8d1e1aaa931496dbc92c85d0f35cc549aae1a4d3d9fb4e948` |
| 17:55:54 | Nur die Pluginliste | `d307b0a1acf849f001537e26e7d0d5d222f610d6e0e2cd2547801be4342295e0` |
| 18:24:36, nach den Testläufen | Nur die Pluginliste | `7c647c1e05671320a8d55b03efaee6354a7d7f99c96956b9e3fe28add0149f57` |
| 18:56:18, nach beiden vollständigen Läufen | Pluginliste und zwei fehlende Namen | `9f9b79a971c4b90d7a722ba1fee47eacc9e3d4f4854b04228e9f2e19d5780383` |
| 19:18:08, nach der Korrektur des Git-Aufrufs | Pluginliste und zwei fehlende Namen | `34e337a374402d397222e96177085c84e43a0e2d0b8852a284af46dac11fcf38` |
| 19:23:19, nach den unabhängigen Prüfungen | Nur die Pluginliste | `6b54e20ae7da487e38736aaa48cbc430f67ec245b0d676e2496941fab4674675` |

Die beiden fehlenden Namen sind `~/.codex/goals_1.sqlite-shm` und `~/.codex/goals_1.sqlite-wal`. Für diese Einträge erfasst das Skript nur Name und Typ. Die Datenbank und die Inhalte der Begleitdateien wurden nicht gelesen. Das Messskript und die Proben stellen keine Dateien in produktiven Ordnern wieder her.

Die Summe aller Datenzeilen mit Feld 1 gleich `fest` war durchgehend `29fb2d7f524c45ee79c6d13eb30fd0a94b319a6443e182943b70ebbb9b182f1f`. Für die Zeilen mit Feld 2 gleich `zugang` war es `9a9ec31d194917d6b963a4f5d7f5879382d10445641b5bb1498f1e47488e8d42`. Diese zweite Auswahl überschneidet sich mit den Gruppen der ersten Spalte. Erfasst wurden bei diesen Dateien nur Pfad, Rechte, Größe und Änderungszeit. Aus der Übereinstimmung folgt keine Aussage über den Inhalt.

Die [Basis vom 07.12.](../../../pruefungen/umbau-aios-coding/hash-basis.tsv) enthält 883 Einträge. Schon vor der Umsetzung von Schritt 4 wichen 250 bewegliche Einträge davon ab, darunter einmal Zugangsmetadaten. Für Änderungen während dieses Schritts ist deshalb der direkte Vergleich ab 16:39:26 maßgeblich.

## Schutz und Nachstellen

Vor Beginn zeigte die Liste der laufenden Dienste keinen Eintrag für `com.spartanforge.daemon`. Der Einzelabruf im eigenen GUI-Bereich fand den Dienst nicht und die Liste der deaktivierten Dienste führte ihn als deaktiviert. Die [Notizen](../../NOTIZEN.md) enthalten den früheren Nachweis. Es gab keinen Auftrag zum Ändern von Diensten.

Aus der Projektwurzel vor und nach den [isolierten Tests](../../../pruefungen/umbau-aios-coding/schritt-4-uebergabe.md#nachstellen) messen. Für den Zugriff auf die Crontab braucht das Skript die lokale Leseberechtigung. Die Dateilisten bleiben außerhalb des Repos.

```sh
umask 077
messung=$(mktemp -d /private/tmp/aios4-vergleich.XXXXXXXX)
werkzeug=pruefungen/umbau-aios-coding/hash_basis.py
python3 -IBS "$werkzeug" --ausgabe "$messung/vorher.tsv"
# Hier die isolierten Testläufe aus der Übergabe durchführen.
python3 -IBS "$werkzeug" --ausgabe "$messung/nachher.tsv"
python3 -IBS - "$messung" <<'PY'
from pathlib import Path
import collections, hashlib, sys
def laden(name):
    lines = (Path(sys.argv[1]) / name).read_bytes().splitlines(keepends=True)
    data = [s for s in lines if s.strip() and not s.startswith(b'#')]
    rows = {line.rstrip(b'\n').split(b'\t')[6]: line for line in data}
    if len(rows) != len(data):
        raise SystemExit('Mehrdeutige Pfade')
    print(name, len(rows), hashlib.sha256(b''.join(data)).hexdigest())
    return rows
a, b = laden('vorher.tsv'), laden('nachher.tsv')
delta = [(b.get(p) or a[p]).split(b'\t') for p in a.keys() | b.keys() if a.get(p) != b.get(p)]
print(collections.Counter(row[0] for row in delta))
print('Geänderte Zugangsmetadaten', sum(row[1] == b'zugang' for row in delta))
PY
```

Der Vergleich kann zwischenzeitliche, vollständig rückgängig gemachte Änderungen nicht erkennen. Zusätzlichen Schutz bieten getrennte Homes und die macOS-Sandbox der [Clientproben](clients.md). Sitzungsverläufe und Caches werden gemäß PRD nicht verglichen. Die Messung belegt keine pauschale Unveränderlichkeit der beweglichen Ablage.
