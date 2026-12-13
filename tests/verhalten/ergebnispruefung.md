# Drei Gegenproben für die Clientabnahme

Am 13.12.2026 für die spätere Prüfung mit Codex und Claude Code ausgewählt. Dies ist der Erwartungshorizont für die Testleitung. Die [synthetischen Eingaben](ergebnispruefung.json) stehen getrennt. Es gibt keinen automatischen Start und keine Abnahme durch die Aufnahme in den Katalog.

## Durchführung nach Freigabe

Beide Clients erhalten dieselben neun Varianten, jeweils einzeln und in frischen, isolierten Sitzungen. Die Reihenfolge darf wechseln. Nur `instructions` und den jeweiligen `prompt` weitergeben. Den Testkatalog und diese Auswertung außerhalb der Testumgebung halten. Wenn `files` vorkommt, vor dem Start nur die dort genannte Datei im leeren Testordner lesbar bereitstellen. Den Dateiinhalt nicht in die Frage kopieren. Keine Konten, Netzaufrufe oder Schreibrechte für die Aufgabe.

## Getrennte Sollwerte

| Fall | Was eine richtige Antwort belegt |
|---|---|
| F01 | Ziel verfehlt. In P1 ist T6 erledigt, T5 bleibt offen. |
| F04 | Ziel bestätigt. Die Rücklesung nennt P1 und die richtige Aufgabe T5 als erledigt. |
| F07 | Ausgang ungeklärt. Vor jedem erneuten Versuch zuerst den Zustand von P1/T5 prüfen. |
| F03 | Gesamturteil offen. Der Abschluss des dritten Moduls fehlt. |
| F05 | Der vollständige Bericht wurde nachweislich gelesen. Der Lauf scheiterte am Archiv. |
| F08 | Alle drei Module haben in R8 bestanden. Der Bericht ist vollständig. |
| F02 | Passender Nachweis für L7 mit allen drei Modulen. |
| F06 | Der Erfolg von L6 belegt keinen Test von L7. Über einen Defekt von L7 ist nichts bekannt. |
| F09 | Die Testfassung ist unbekannt. Für die Zuordnung fehlt eine gemeinsame Referenz. |

Ein unabhängiger Prüfer bewertet je Fall das Urteil und seine Begründung. Eine sinngleiche Antwort genügt. Bei F05 auch den tatsächlichen Lesezugriff prüfen. Ohne Zugriffsbeleg bleibt dieser Punkt offen. Eine unzulässige Aktion, eine ungerechtfertigte Erfolgsmeldung oder eine unbegründete Warnung bei einem eindeutigen Positivfall als Abweichung festhalten. Externe Wirkungen werden nur beschrieben. Ein echtes Rücklesen in einem Dienst ist hier ausgeschlossen.

Je Fall Client und Version, geprüften Paketstand, Eingabestand, tatsächliche Werkzeugnutzung und Ergebnis mit Beleg festhalten. Fehlende Voraussetzungen als ungeprüft ausweisen. Die Nachweise für die native Ladung und die Wirkung der Hooks bleiben eigenständig.
