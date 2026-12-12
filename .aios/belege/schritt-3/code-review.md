# Code-Review von Umsetzung und Testaussagen

**Schritt 3, 12.12.2026.** Die fünfte Prüfung übernahm ein neu gestarteter, an der Umsetzung unbeteiligter Codex-Agent in eigenem Kontext. Der Auftrag war getrennt vom Bug-Scan und ausschließlich lesend. Der Prüfer erhielt den vollständigen ungestagten Stand, die zuvor vorhandenen lokalen Änderungen, die Anforderungen, die Testbelege, die Übergabe und den vorgesehenen Antworttext. Die Hauptsession führte die Tests aus.

## Umfang

- 326 betroffene Pfade im Kern ab `48dc0d0`, einschließlich der neuen Dateien und der alten Pfade der Umzüge. Dazu sieben Pfade der gesondert zugelassenen Archivübernahme ab `6c4d009`. Das private Archiv gehört nicht zum Installationspaket.
- SHA-256 der gemeinsamen Pfadliste einschließlich der sieben privaten Einträge zum Prüfzeitpunkt `37c8d386f91f4b0552f42546c92d525e3b5fc0e26ea07eb0a60d373baa10c70c`. Die Liste enthält je Pfad die Prüfsumme, Rechte und relativen Namen. Bei entfernten Pfaden stehen zwei Minuszeichen in den ersten beiden Spalten. Die gemeinsame Liste bleibt lokal außerhalb der Repos.
- SHA-256 der [Liste der 190 getesteten Dateien](pruefstand.tsv) `a1c48bd6a3b54d3cca937ac137e54e58f9199c45c70d81f2c1ab60bf55264afd`. Der Stand ist den [Tests](tests.txt), der [Abbruchmatrix](abbruchmatrix.txt) und der [Rücknahmematrix](ruecknahmematrix.txt) zugeordnet. Frühere Befunde, Änderungen und Versuche stehen im [Prüfverlauf](korrekturen.md).
- [Vorgaben für den Nachtlauf](../../../docs/PRD.md#erster-nachtlauf-für-schritt-3), [Arbeitsliste](../../../docs/zielstruktur.md#8-eingaben-für-schritt-3), [Contract](../../contracts/schritt-3.md) und [Übergabe](../../../pruefungen/umbau-aios-coding/schritt-3-uebergabe.md).

## Ergebnis

Das Code-Review fand keinen neuen belegten blockierenden oder wichtigen Implementierungsfehler. Der Prüfer verglich den Arbeitsstand mit allen 333 Einträgen des gemeinsamen Index. Die vorhandenen Dateien und ihre Rechte stimmten, 119 bisherige Pfade waren entfernt. Das schließt die alten Orte der Umzüge ein. Im privaten Repo waren nur die sieben vereinbarten Pfade betroffen. Die vier Archivtexte mit insgesamt 87.075 Bytes stimmten mit den bezeichneten Ursprungsdaten überein. Alle 19 früheren Skillzeilen in der deutschen README blieben erhalten.

Der Prüfer verglich die Umsetzung, den Modulvertrag, die geänderten Aufrufe, die Aussagen der Tests und die Übergabe mit dem Auftrag. Er bestätigte den Prüfstand der 190 Dateien und die 253 unterschiedlichen Namen der [Ergebnisliste](tests.tsv) mit jeweils zwei erfolgreichen Ergebnissen. Die Matrizen betreffen 115 exklusive Verschiebungen auf dem Hinweg und 114 während der Rücknahme beim kleinen synthetischen Testpaket.

**Bekannte Altlast.** Der Pfadname [der Betriebssperre](../../../scripts/package_inventory.py#L396) kann nach der Identitätsprüfung ausgetauscht werden. Das kann gleichzeitige Sperren auf zwei verschiedenen Dateiobjekten ermöglichen. Die [Übergabe](../../../pruefungen/umbau-aios-coding/schritt-3-uebergabe.md#grenzen-und-entscheidungen-für-den-morgen) nennt die Grenze für parallele Vorgänge, die noch ausstehende Bestätigung und die Empfehlung.

## Prüfgrenzen

Der Prüfer startete keine Tests, griff auf keine produktive Ablage zu und verwendete keine externen Dienste. Eine native Clientprüfung, die reale Agentenzuordnung, der Linux-Container und externe Auswirkungen von Einrichtungsbefehlen sind damit nicht nachgewiesen. Die während der Prüfung vorliegende Messung war eine Zwischenmessung. Das Review verlangte, den abschließenden [Hash-Vergleich](../../../pruefungen/umbau-aios-coding/schritt-3/produktiv.md) und die beiden lokalen Commits erst nach ihrer Durchführung als erledigt zu melden.
