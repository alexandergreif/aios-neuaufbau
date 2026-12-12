# Code-Review nach der Mac-Nacharbeit

**Urteil des unabhängigen Prüfers.** Kein neuer belegter Fehler, der die Mac-Nacharbeit blockiert. Die Prüfung deckt den freigegebenen Einsatz in isolierten Testprofilen ab. Die Abnahme von Schritt 3 bleibt bei Axel.

## Prüfauftrag und Stand

Schritt 3 auf dem Mac, 12.12.2026. Vierte vollständige Prüfrunde der Nacharbeit nach der [ersten](pruefrunde-1.md), [zweiten](pruefrunde-2.md) und [dritten Prüfung](pruefrunde-3.md). Der Auftrag ging an einen neuen, an der Umsetzung unbeteiligten Codex-Prüfer im eigenen Kontext. Bug-Scan und Code-Review liefen getrennt und nur lesend. Die Hauptsession führte die Tests und den Vergleich der produktiven Ablage aus.

- Ausgangspunkt von Schritt 3 war `48dc0d0`. Der Stand ab `eed9da2` umfasste zusätzlich die Mac-Nacharbeit. Die Prüfer erhielten den gesamten Arbeitsstand einschließlich der neuen Dateien, den [Übergabebericht](../../../../pruefungen/umbau-aios-coding/schritt-3-uebergabe.md), den Antwortentwurf, den [Contract](../../../contracts/schritt-3.md), die [Arbeitsliste](../../../../docs/zielstruktur.md#8-eingaben-für-schritt-3) und die [Vorgaben des PRD](../../../../docs/PRD.md#erster-nachtlauf-für-schritt-3).
- Die Liste erfasst 342 Pfade ab `48dc0d0`. Für 223 vorhandene Dateien enthält sie Prüfsummen, Rechte und relative Namen. Die übrigen 119 Pfade sind als entfernt gekennzeichnet. Die lokale Liste hat SHA-256 `0d74e11d8318b1156b6b44fc6d37a8c979bc4cb65004eae0fa1a44929b4d774f`. Der gesonderte Vergleich der 23 Pfade der Nacharbeit hat SHA-256 `b0d9eb654320f574beb081317451d84df60cb72a0e80d017fd9a37853bb0af50`. Beide Listen beziehen sich auf den Stand vor Ablage der Prüfberichte.
- Die [192 geprüften Dateien](pruefstand.tsv) tragen gemeinsam den Fingerabdruck `dcda72d0a2ef5b6d6e92f7c408320f8b51909e65c35ba5127f9793f7ee40cbea`. Diesen Stand belegen die [Tests beider Python-Versionen](tests.txt), die [beiden Abbruchmatrizen](matrizen.txt), die [Zusatzproben](zusatzproben.txt) und der [Durchlauf mit zwei Abbrüchen](ablauf.txt).

## Abgleich mit Auftrag und Belegen

Der Prüfer bestätigte den Umfang aller 342 Pfade einschließlich der unversionierten Dateien. Die Prüfsummen und Rechte der 223 vorhandenen Dateien sowie die fehlenden 119 Pfade stimmten. Der Prüfer verglich auch die 192 Dateien des Prüfstands mit der Liste und deren SHA-256 mit dem Testbeleg. In der [Ergebnisliste](tests.tsv) standen 273 eindeutige Testnamen mit jeweils zwei erfolgreichen Ergebnissen.

Der Abgleich gegen den Contract und REQ-01 bis REQ-09 ergab keinen neuen belegten Widerspruch. Der Prüfer verfolgte besonders die Aufrufstellen für Übernahme, Sicherung, Journaltausch, Rücknahme und Status. Die [Tests zu wiederhergestellten Dateien und Ordnerwechseln](../../../../tests/test_restored_files.py) passen zu diesen Kontrollflüssen.

## Grenzen

- Beim Austausch von `betrieb.lock` bleibt die gleichzeitige Vergabe zweier Sperren möglich. Axel hat die Korrektur zurückgestellt.
- Die Pfadprüfung unmittelbar vor einem Schreibzugriff verhindert keine spätere gleichzeitige Verschiebung des Ordners. Die alte installierte Statusabfrage versteht den zusätzlichen Nachweis erst nach dem Update.
- Native Clientfunktionen und ein tatsächlicher Linux-Lauf sind in dieser Prüfung nicht belegt. Aus den beweglichen Abweichungen des [Produktivvergleichs](../../../../pruefungen/umbau-aios-coding/schritt-3/produktiv.md) lässt sich kein Verursacher ableiten.

Der Prüfer führte keine Tests aus. Er las weder produktive Ablagen noch das private Archiv. Die geplante Antwort setzt eine gesonderte Kontrolle von Push, Übereinstimmung des lokalen und veröffentlichten Commits und sauberem Arbeitsbaum durch die Hauptsession voraus. Das Code-Review hat diese Schritte nicht ausgeführt.
