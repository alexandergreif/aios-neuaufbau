# Bug-Scan der Zustandsübergänge nach der Mac-Nacharbeit

**Urteil des unabhängigen Prüfers.** Im geprüften Stand fand der Prüfer keinen neuen konkret belegbaren Fehler der Zustandsübergänge. Die Abnahme von Schritt 3 bleibt bei Axel.

## Prüfauftrag und Stand

Schritt 3 auf dem Mac, 12.12.2026. Vierte vollständige Prüfrunde der Nacharbeit nach der [ersten](pruefrunde-1.md), [zweiten](pruefrunde-2.md) und [dritten Prüfung](pruefrunde-3.md). Der Auftrag ging an einen neuen, an der Umsetzung unbeteiligten Codex-Prüfer im eigenen Kontext. Bug-Scan und Code-Review liefen getrennt und nur lesend. Die Hauptsession führte die Tests und den Vergleich der produktiven Ablage aus.

- Ausgangspunkt von Schritt 3 war `48dc0d0`. Der Stand ab `eed9da2` umfasste zusätzlich die Mac-Nacharbeit. Die Prüfer erhielten den gesamten Arbeitsstand einschließlich der neuen Dateien, den [Übergabebericht](../../../../pruefungen/umbau-aios-coding/schritt-3-uebergabe.md), den Antwortentwurf, den [Contract](../../../contracts/schritt-3.md), die [Arbeitsliste](../../../../docs/zielstruktur.md#8-eingaben-für-schritt-3) und die [Vorgaben des PRD](../../../../docs/PRD.md#erster-nachtlauf-für-schritt-3).
- Die Liste erfasst 342 Pfade ab `48dc0d0`. Für 223 vorhandene Dateien enthält sie Prüfsummen, Rechte und relative Namen. Die übrigen 119 Pfade sind als entfernt gekennzeichnet. Die lokale Liste hat SHA-256 `0d74e11d8318b1156b6b44fc6d37a8c979bc4cb65004eae0fa1a44929b4d774f`. Der gesonderte Vergleich der 23 Pfade der Nacharbeit hat SHA-256 `b0d9eb654320f574beb081317451d84df60cb72a0e80d017fd9a37853bb0af50`. Beide Listen beziehen sich auf den Stand vor Ablage der Prüfberichte.
- Die [192 geprüften Dateien](pruefstand.tsv) tragen gemeinsam den Fingerabdruck `dcda72d0a2ef5b6d6e92f7c408320f8b51909e65c35ba5127f9793f7ee40cbea`. Diesen Stand belegen die [Tests beider Python-Versionen](tests.txt), die [beiden Abbruchmatrizen](matrizen.txt), die [Zusatzproben](zusatzproben.txt) und der [Durchlauf mit zwei Abbrüchen](ablauf.txt).

## Ergebnis zu REQ-04, REQ-06 und REQ-07

Der Prüfer bestätigte den Umfang und den Abgleich aller 342 Pfade mit dem Dateisystem. Er las Anforderungen, Übergaben, Belege, Installer, Zustandsprüfung, Journal, Sicherung, Aktivierung und einschlägige Tests. Er prüfte den [Übernahmeweg](../../../../scripts/restored_files.py) zusammen mit der [Journalprüfung](../../../../scripts/operation_proof.py) und den [Gegenproben](../../../../tests/test_restored_files.py).

- Während einer offenen Operation bleibt die Prüfung der konkreten Dateiobjekte verbindlich. Die ausdrückliche Zuordnung einer wiederhergestellten Datei setzt einen abgeschlossenen oder vollständig zurückgenommenen Vorgang voraus. Vorschau, Sicherung und Journalnachweis gehören zusammen.
- Der Status erkennt einen ausgetauschten verwalteten Ordner. Der Schutz beim Anlegen von Sicherungen lässt im dokumentierten Fall eine leere private Datei im verschobenen Originalordner zurück.
- Die bekannte doppelte Sperrvergabe beim Austausch von `betrieb.lock` ist zurückgestellt. Es bleibt bei einem schreibenden Vorgang je Testprofil.

Der Prüfer führte keine Tests aus und las die produktiven Ablagen nicht. Für die entfernten Archivtexte lag der [Nachweis des Nachtlaufs](../archiv.txt) vor. Der Antwortentwurf passt unter der Voraussetzung, dass die Hauptsession die Schlussmessung, die getrennte Prüfung und den tatsächlichen Push nachweist. Die externe Veröffentlichung gehört nicht zum Bug-Scan.
