# Schritt 7 vorbereiten

**Stand 13.12.2026. Schritt 6 ist als Teilstand abgenommen. Schritt 7 ist offen.** Diese Checkliste beschreibt die Vorbereitung. Sie erteilt keine Freigabe. Maßgeblich sind [PRD, Abschnitt 14](../../docs/PRD.md#14-betriebsgrenzen-und-festlegungen-aus-der-unabhängigen-prüfung), die [Reihenfolge der Migration](../../docs/PRD.md#12-migration) und der [Plan](../../.aios/PLAN.md#nächster-schritt).

## Erste Entscheidung vor dem Wechsel

**Wie kann ein Client ausfallen oder zurückgenommen werden, während der andere weiter geschützt arbeitet?** Schritt 6 hat den [Rückweg je Einzelprofil](../../.aios/belege/schritt-6/clients.md#rückweg-je-testziel) gezeigt. Bei gemeinsamer Installation setzt der [Installer](../../scripts/activation.py) die Aktivierung pro Modul, Gruppe und Eintrag. Wer einen gemeinsamen Hook abschaltet, trifft beide Clients.

Empfehlung für Axel ist, zuerst den Umfang festzulegen. Soll nur AIOS Coding für den betroffenen Client ausgesetzt werden oder auch die Anbindung des Kerns? In beiden Fällen muss der andere Client unverändert weiterarbeiten. Eine gemeinsame Deaktivierung oder das Entfernen des ganzen Moduls erfüllt dieses Ziel nicht. Bis der gewählte Rückweg nachgewiesen ist, bleibt die Umschaltung offen.

### Vorgesehene Gegenproben im isolierten Ziel

Noch nicht ausgeführt. Jede Richtung beginnt mit demselben geprüften Ausgangsstand in einem eigenen, synthetischen Testprofil mit beiden Clients. Je Profil schreibt nur ein Vorgang. Keine Konten, echten Profile, privaten Daten oder zusätzlichen Anbieteraufrufe.

| Probe | Beobachtung, die für den Nachweis nötig ist |
| --- | --- |
| Beide Clients aktiv | Beide laden die erwarteten Regeln und Skills. Eine unzulässige Änderung und ein Commit mit fehlgeschlagenen Tests werden jeweils blockiert. Ein zulässiger Fall gelingt. |
| Nur Codex zurücknehmen | Nur die vereinbarten Codex-Einträge ändern sich. Claude Code besteht dieselben Sperr- und Erfolgsfälle in einer frischen Sitzung. |
| Nur Claude Code zurücknehmen | Nur die vereinbarten Claude-Einträge ändern sich. Codex besteht dieselben Fälle mit regulär freigegebenen Hooks. |
| Konflikt oder Abbruch | Eine fremde Änderung bleibt erhalten. Der Installer meldet den Konflikt. Nach einem Abbruch führt der dokumentierte Rückweg zum überprüften Stand. |
| Wiederherstellen | Beide Clients arbeiten wieder wie zu Beginn. Register, verwaltete Dateien, Rechte und Verknüpfungen stimmen mit dem erwarteten Stand überein. Fremde Dateien bleiben erhalten. |

Vor und nach jeder Probe die Werkzeugwirkung an Dateien und Git-Stand prüfen. Bei Codex auch die Wirkung ohne und mit regulärer Freigabe trennen. Die [beiden Prüfskripte](schritt-6/README.md) allein reichen dafür nicht. Fehlende Belege bleiben offen. Erfordert die gewählte Variante eine Änderung am Installer, zuerst Umfang und Abnahmekriterien mit Axel klären.

## Vor dem ersten Eingriff

- [ ] Eine neue Codex-Hauptsitzung liest PRD, Plan, Notizen und [Übergabe](schritt-6-uebergabe.md). Sie meldet Stand und Grenzen. Nur Axel trägt die Freigabezeile im [Plan](../../.aios/PLAN.md#freigaben) ein. Erst nach dieser Zeile und seiner separaten Startbestätigung beginnt Schritt 7.
- [ ] Ausgewählten Commit einschließlich REQ-12, vorgesehene Module, Versionen, Clients und Zielpfade festhalten. Den Stand erneut prüfen. Die [offenen Nachweise](../../.aios/PLAN.md#zurückgestellt-aus-schritt-6) zuordnen. Modelltests bleiben beim zweiten Mac oder bedürfen einer eigenen Entscheidung.
- [ ] Den Rückweg für einen einzelnen Client belegen. Die Wiederherstellung aus der vorgesehenen Sicherung vor der Umschaltung tatsächlich erproben. Bei unklarer Zuordnung oder misslungener Wiederherstellung anhalten.
- [ ] Die [Ausnahmen aus Schritt 5](schritt-5-uebergabe.md) beachten. Den betroffenen Videoablauf mit fehlgeschlagener Schutzprobe ausnehmen. Das neutrale Lernvideo bleibt Beta. Die Lizenzsperre für Excalidraw bleibt bestehen.
- [ ] Vor dem Entfernen von Leonidas den ausstehenden Befehlsnachweis des Skill-Builders einholen. Altbestand je Gerät zuordnen. Einen noch laufenden Forge-Daemon nur nach Freigabe stoppen. Reste erst nach ausdrücklicher Entscheidung entfernen.

## Reihenfolge je Mac

1. **Privates MacBook zuerst.** Nach dem Start die vorhandenen Reste erfassen, die Sicherung prüfen und die Neuinstallation von Grund auf planen. Über jeden Konflikt vor einer Änderung entscheiden. Nur den bestätigten Umfang ausführen.
2. **Je Gerät prüfen.** Vorschau mit tatsächlichen Modulen, Pfaden, Rechten und Register abgleichen. Regeln und Skills in frischen Sitzungen beider Clients prüfen. Axel prüft und bestätigt auf diesem Mac beide Codex-Hooks über `/hooks`. Danach beide Sperren und einen erlaubten Fall über die normalen Werkzeuge nachweisen. Der Installer allein schaltet die Sperren in Codex nicht wirksam.
3. **Arbeits-Mac erst nach erfolgreicher Prüfung des privaten MacBooks.** Sicherung und Wiederherstellung für dieses Gerät gesondert prüfen. Den Wechsel aus einem separaten Terminal ausführen. Die laufende Sitzung stellt ihre eigene Installation nicht um. Danach die Prüfungen aus Punkt 2 wiederholen.

**Bei Abweichungen** den Wechsel stoppen, den letzten verifizierten Stand erhalten und den geprüften Rückweg verwenden. Keine parallele Umstellung. Jobs und Dienste brauchen eine eigene Freigabe. Keine fremden Dateien, Regelkopien oder Sicherungen zur Konfliktlösung löschen.

Pro Gerät den gewählten Commit, die bestätigte Vorschau, die Wiederherstellungsprobe, beide Clientergebnisse, Abweichungen und Axels Entscheidung festhalten. Nur bereinigte Nachweise gehören ins öffentliche Repo. Private Messlisten, Konten, Profile und Sitzungsverläufe bleiben draußen.

## Späterer Einsatz von OpenBot

Strategisch lässt sich jetzt klären, welcher erste lesende Auftrag nützlich wäre und bei welchen Entscheidungen OpenBot warten soll. Der [Testplan für Schritt 8](../../tests/verhalten/README.md#openbot-in-schritt-8-prüfen) gilt erst nach dem Umbau beider Macs und eigener Freigabe. Bis dahin gibt es keinen VPS-Eingriff, keinen OpenBot-Test und keine Übertragung aus diesem Projekt an OpenBot.
