# Prüfskripte zur Teilabnahme von Schritt 6

**Nur für isolierte Tests mit erfundenen Daten.** Beide Skripte dokumentieren den technischen Versuch vom 13.12.2026. Sie gehören weder zur Installation noch zur Freigabe einer produktiven Umgebung. Für die Umschaltung reicht ein erfolgreicher Lauf allein nicht aus.

| Skript | Was sich damit nachvollziehen lässt | Wo der Nachweis endet |
| --- | --- | --- |
| [abnahme.py](abnahme.py) | Laden von Regeln und Skills, Schreib- und Commit-Sperren, Export und Rückweg bei einem Client je Profil | Feste Antworten. Kein Modellurteil, keine echte Wiederaufnahme, keine Aussage zum Abschalten eines einzelnen Clients in einer gemeinsamen Installation. |
| [hooks_freigabe.py](hooks_freigabe.py) | Unterschied zwischen installierten und in Codex freigegebenen Hooks in einem aufbewahrten Testprofil | Der geprobte Dialog ersetzt weder Axels eigene Freigabe noch die Gegenprobe auf dem jeweiligen Mac. |

## Sieben bekannte Grenzen

Die [neunte Prüfrunde](../../../.aios/belege/schritt-6/pruefrunden.md#ergebnis-der-neunten-runde) nennt sieben offene Fälle. Ein Teil davon wurde als blockierend eingestuft. Die abgelegten Protokolle zeigen keinen festgestellten Eintritt. Die Skripte schließen ihn auch nicht zuverlässig aus.

1. Ein verlinkter Quellordner kann die Prüfsumme auf einen anderen Bestand beziehen.
2. Ein Link im Testprojekt kann auf eine Profildatei zeigen. Der Name allein schützt deren Inhalt nicht.
3. Ein vorzeitig eingetragener Dialogabschluss kann einen Abbruch verdecken.
4. Ein maskiertes Zeichen kann den Vergleich des Wartegrunds verkürzen.
5. Zwischen falschem und richtigem Export kann sich der Test selbst ändern.
6. Widersprüchliche Zusatzzeilen im Zwischenbericht können unentdeckt bleiben.
7. Ein Treffer außerhalb der eigentlichen Nachricht kann fälschlich als Prüferauftrag zählen.

Die Skripte bleiben in der Fassung der [damaligen Prüfsummen](../../../.aios/belege/schritt-6/lauf/skripte.sha256) erhalten. Bei einer späteren Korrektur neue Prüfsummen und neue Nachweise anlegen. Die damaligen Ergebnisse gelten nur für den damaligen Stand.

## Vor einer Wiederholung

Für den Selbsttest aus der Wurzel einer vertrauenswürdigen Quellkopie genügen die Python-Dateien im Repo. Er startet keinen Client.

```sh
shasum -a 256 -c .aios/belege/schritt-6/lauf/skripte.sha256
python3 -IBS pruefungen/umbau-aios-coding/schritt-6/abnahme.py --part selftest
```

Die [Clientläufe](../../../.aios/belege/schritt-6/tests.md#clientläufe-nachstellen) verwenden eigens angelegte Testprofile und einen lokalen Antwortserver. Im Volllauf sind übliche Berechtigungsabfragen abgeschaltet. Nur eine kontrollierte, von echten Profilen und Zugangsdaten getrennte Umgebung verwenden. Bei unbekannter Herkunft, unerwarteten Verknüpfungen oder fremden Dateien abbrechen. Die Prüfsummen oben erfassen nur die beiden Skripte. Zu den Abhängigkeiten gehören auch die [Testwerkzeuge aus Schritt 4](../schritt-4/).

Für eine spätere Freigabe die Wirkung in einer frischen Sitzung über die normalen Werkzeuge prüfen und den tatsächlichen Zustand der Dateien sowie den Git-Stand unabhängig vom Skript vergleichen. Die [Übergabe](../schritt-6-uebergabe.md) hält fest, was bisher belegt ist.
