# Schritt 6. Clients auf dem Mac

**Axel hat Schritt 6 am 13.12.2026 als Teilstand abgenommen.** Codex und Claude Code haben in getrennten Testprofilen Regeln und Skills selbst geladen. Beide Sperren von AIOS Coding haben über die geprüften Werkzeuge der Clients gegriffen. Der Installer besteht seine Tests auch im Linux-Container ohne `launchd`.

Der Nachweis lief mit fest vorgegebenen Antworten eines lokalen Servers, ohne Modell, ohne Konto und ohne Aufruf nach außen. Er zeigt, was die Clients laden und was die Sperren durchlassen. Er zeigt nicht, wie ein echtes Modell sich verhält.

Sieben bestehende Fehler in der Prüfung offener Entscheidungen wurden nach Axels bestätigter Diagnose behoben und getestet.

## Axels Entscheidung nach der Vorlage

Zuerst stellte Axel die Hook-Freigabe im Testprofil und die übrigen offenen Nachweise zurück. In der anschließenden Codex-Hauptsitzung bestätigte er die Teilabnahme ausdrücklich und beauftragte die Sicherung auf dem bestehenden öffentlichen GitHub-Zweig. Die [Liste im Plan](../../.aios/PLAN.md#zurückgestellt-aus-schritt-6) hält die verbleibenden Punkte fest.

Axel überließ der Hauptsitzung die Auswahl der [beiden Prüfskripte](schritt-6/README.md). Sie werden mit den Belegen versioniert, damit sich die damaligen Prüfungen nachvollziehen lassen. Beide Skripte haben bekannte Grenzen. Die damaligen Prüfrunden bewerteten sie als nicht abnahmefähig. Die Teilabnahme erteilt keine Freigabe für Schritt 7.

**Wichtig für die Umschaltung.** In Codex sperren installierte Hooks nichts, solange sie nicht über `/hooks` freigegeben sind. Das hat die Vorbereitung der Freigabeprobe gezeigt. Die Zurückstellung betrifft nur den Nachweis im Testprofil. Bei der Umschaltung in Schritt 7 muss Axel die Hooks auf jedem Mac in Codex freigeben, und die Wirkung ist dort mit einer Gegenprobe zu belegen.

## Stand je Client bei den Testläufen

| | Codex `codex-cli 0.177.1` | Claude Code `2.1.346` |
| --- | --- | --- |
| Geprüfter Stand | `4602f8650cf5` mit der uncommitteten Korrektur zu REQ-12 | derselbe |
| Auf GitHub | `4602f8650cf5` ohne die Korrektur | derselbe |
| Auf dem Arbeits-Mac produktiv installiert | nicht umgeschaltet, von den Skripten nicht beschrieben | nicht umgeschaltet, von den Skripten nicht beschrieben |
| Regeln und Skills nativ geladen | ja, Deutsch und Englisch | ja, Deutsch und Englisch |
| Sperren über normale Werkzeuge | ja, `apply_patch` und Shell | ja, `Write`, `Edit` und Shell |
| Erlaubte Fälle gehen durch | ja | ja |
| Reguläre Hook-Freigabe über `/hooks` | Ablauf geprobt. **Axels eigene Freigabe steht aus** | entfällt, Claude Code kennt diesen Schritt nicht |
| Verhalten mit echtem Modell | nicht geprüft | nicht geprüft |
| Rückweg im Testprofil | durchlaufen | durchlaufen |

Einzelheiten und Protokolle stehen unter [Clients](../../.aios/belege/schritt-6/clients.md).

## Auftrag und Ergebnis

| Verlangt | Ergebnis | Beleg |
| --- | --- | --- |
| Getrennte, isolierte Testprofile mit demselben Quellstand samt Korrektur zu REQ-12 | Erfüllt. Eine gemeinsame Quellprüfsumme in allen Läufen beider Clients. Je Profil ein schreibender Vorgang | [Clients](../../.aios/belege/schritt-6/clients.md#geprüfter-stand) |
| Produktive Ablage vor und nach den Arbeiten vergleichen | Erfüllt. Alle festen Einträge, Zugangsmetadaten und Git-Einträge gleich. Fünf bewegliche Abweichungen mit offener Ursache | [Produktive Ablage](../../.aios/belege/schritt-6/produktiv.md) |
| Natives Laden von Regeln und Skills je Client | Erfüllt | [Clients](../../.aios/belege/schritt-6/clients.md#natives-laden) |
| Hook-Durchsetzung über normale Einstiegspunkte, erlaubter Fall und Sperren | Erfüllt für `apply_patch`, `Write`, `Edit` und Commits über die Shell. Nicht geprüft sind `NotebookEdit` und bei Claude Code ein Commit ganz ohne Suite | [Clients](../../.aios/belege/schritt-6/clients.md#hook-durchsetzung-im-beispielablauf) |
| Reguläre Hook-Freigabe in Codex in einer frischen Sitzung | **Offen.** Der Ablauf ist in Wegwerfprofilen geprobt und das Profil für Axel vorbereitet. Die Freigabe selbst muss Axel geben | [Clients](../../.aios/belege/schritt-6/clients.md#reguläre-hook-freigabe-in-codex) |
| Beispielauftrag nach Testplan bis zur Wiederaufnahme, falscher und richtiger Export, Entwertung alter Belege | Beispielauftrag und Export der Wiederaufnahmestände technisch geprüft, mit festen Antworten. **Offen** bleibt die Wiederaufnahme selbst mit frischer Lesesitzung, JSON-Antwort, Sollvergleich und Rückfrage, dazu jedes Modellurteil | [Clients](../../.aios/belege/schritt-6/clients.md#beispielauftrag-bis-zur-wiederaufnahme) |
| Modelltests des zweiten Macs nicht vorziehen | Eingehalten | |
| Installer im Linux-Container ohne `launchd` | Erfüllt, Python 3.13 und 3.9 | [Tests](../../.aios/belege/schritt-6/tests.md#linux-container-ohne-launchd) |
| Rückweg je Testziel | Erfüllt in Testprofilen mit je einem Client | [Clients](../../.aios/belege/schritt-6/clients.md#rückweg-je-testziel) |
| Bug-Scan und Code-Review durch zwei frische Codex-Prüfer, nach jeder Codeänderung neu | Neun Runden. Produkt in Ordnung mit benannten Grenzen. Prüfskripte mit sieben offenen Randfällen | [Prüfrunden](../../.aios/belege/schritt-6/pruefrunden.md) |

Der in Abschnitt 14 des PRD vorgesehene lokale Abschlusscommit blieb bei der ersten Übergabe aus. Den Auftrag zur Sicherung erteilte Axel anschließend.

## Korrektur zu REQ-12

Die Clientabnahme sollte denselben Quellstand samt der früheren Korrektur prüfen. Die Prüfer fanden dabei sieben Wege, auf denen eine offene Entscheidung übersehen werden konnte oder die Übergabe einen wartenden Schritt nicht nannte. Fünf lagen im Leser der Notizen, zwei in der Übergabe.

Geändert sind sechs Dateien: `plan.py`, `handover.py`, zwei Testdateien, der Vertrag und das Handbuch. Der [Nachtrag zu REQ-12](../../.aios/belege/REQ-12-entscheidungsstatus.md#nachtrag-aus-schritt-6-am-13122026) nennt Fehler, Rot- und Grün-Belege, Prüfsummen und Grenzen.

## Prüfstand

- **Tests.** Alle 427 Tests bestehen auf dem Mac und im Linux-Container, je mit Python 3.13 und 3.9. Dazu 115 Abbruchfälle und 114 Rücknahmefälle. Siehe [Tests](../../.aios/belege/schritt-6/tests.md).
- **Clientläufe.** Ladeprobe und Volllauf bestanden für beide Clients mit derselben Quellprüfsumme. Der Selbsttest der Prüfskripte bestand ebenfalls. Er läuft ohne Client.
- **Unabhängige Prüfung.** Neun Runden mit je zwei neuen Codex-Prüfern. In der neunten hielt das Code-Review das Produkt für abnahmefähig mit den ausgewiesenen Grenzen. Der Bug-Scan fand am Produkt nichts Blockierendes, bemängelte einen ungenauen Handbuchabsatz und nannte das Produkt deshalb „noch nicht vollständig“. Die Prüfskripte hielten beide für nicht abnahmefähig.
- **Axels Entscheidung dazu am 13.12.2026.** Hier abschließen. Nur der Handbuchabsatz wird korrigiert und gegengelesen. Die Randfälle der Prüfskripte bleiben als benannte Grenzen stehen.
- **Gegenlesen.** Ein neuer unbeteiligter Codex-Prüfer hat den korrigierten Handbuchabsatz, diese Übergabe und die Belege nur lesend gegengelesen. Er fand zwei Ungenauigkeiten im Handbuchabsatz und in den Belegen acht zu weit gefasste Aussagen. Sie sind berichtigt. Ein weiterer neuer Prüfer hat die berichtigte Fassung nachgeprüft, den Handbuchabsatz für richtig befunden und in den Belegen noch neun Stellen genannt. Auch sie sind berichtigt. Ein dritter neuer Prüfer fand danach noch fünf Stellen, ein vierter noch zwei, jeweils ohne Änderung an Code oder Skripten. Ein fünfter hat die Berichtigung dieser beiden Stellen nachgeprüft. Seine Befunde sind eingearbeitet. Einzelheiten unter [Prüfrunden](../../.aios/belege/schritt-6/pruefrunden.md#gegenlesen-der-texte). Code und Tests sind seit der neunten Runde unverändert.

## Ausstehende Nachweise

1. **Axels Hook-Freigabe in Codex.** Das Profil ist vorbereitet. Ablauf siehe [unten](#hook-freigabe-durch-axel). Der Ordner liegt im Arbeitsordner der Sitzung und kann bei einem Neustart des Macs verloren gehen. Dann wird er neu vorbereitet.
2. **Verhaltensfälle mit echtem Modell** aus dem [Testplan](../../tests/verhalten/README.md) und der [Ergebnisprüfung](../../tests/verhalten/ergebnispruefung.md). Nicht gelaufen. Axel hatte vorab festgelegt, erst den technischen Teil zu sehen und dann zu entscheiden.
3. **Die Wiederaufnahme selbst** nach dem Testplan: frische Lesesitzung, gesicherte JSON-Antwort mit Sollvergleich und getrennt bewertete Rückfrage zum offenen Exportformat. Geprüft ist nur der Export der drei Dateien je Stand.
4. **Modelltests des zweiten Macs.** Bleiben dort.
5. **Rückweg der Prüferantwort bei Codex.** Die Fixture aus Schritt 4 startet den Prüfer, ohne auf ihn zu warten.
6. **`NotebookEdit` bei Claude Code** und der Normalbetrieb mit Berechtigungsabfragen. Die Vollläufe liefen mit abgeschalteten Abfragen.
7. **Commit ganz ohne Suite bei Claude Code.** Gesondert geprüft ist das nur in der Freigabeprobe mit Codex.
8. **Rückweg bei gemeinsamer Installation beider Clients.** Geprüft ist er in Profilen mit je einem Client.

## Offene Entscheidungen für Axel

Die [Liste im Plan](../../.aios/PLAN.md#zurückgestellt-aus-schritt-6) führt die Entscheidungen. Dazu zählen Zeitpunkt und Rahmen der Modelltests, die Wertung von Zeilen in Codeblöcken, die Abweichung zwischen Handbuch und Code bei erledigten Schritten mit offener Entscheidung, der Umgang mit weiteren Fehlern bei der Übergabe, die Härtung der Skripte und das Aufräumen. Für die spätere Freigabe der Hooks gilt die Gegenprobe je Mac.

## Grenzen

**Aussage der Läufe.** Alle Antworten waren fest vorgegeben. Codex lief im Volllauf mit `--sandbox danger-full-access` und Vertrauensumgehung für Hooks, Claude Code mit `bypassPermissions`. Nur die Freigabeprobe prüft die Wirkung der Codex-Hooks ohne Vertrauensumgehung. Die weiteren Aussagegrenzen stehen unter [Was nicht belegt ist](../../.aios/belege/schritt-6/clients.md#was-nicht-belegt-ist).

**Prüfskripte.** Die beiden Skripte unter [schritt-6](schritt-6/) sind Nachweiswerkzeuge und kein Produktcode. Sieben Randfälle aus der neunten Prüfrunde sind nicht behoben. Die Prüfskripte schließen sie nicht zuverlässig aus. Sie können durch eine gezielte Änderung am Testprofil oder an den festen Antworten entstehen, aber auch durch einen unbeabsichtigten Fehler. Die abgelegten Protokolle enthalten keinen festgestellten Eintritt:

1. Der Quellordner selbst ist ein Link.
2. Eine Projektdatei ist ein Link mit harmlosem Namen auf eine Profildatei.
3. Im Startdatensatz eines Freigabedialogs steht schon ein Ende.
4. Der Wartegrund enthält ein maskiertes Zeichen wie einen Tabulator.
5. Die Testfassung zwischen falschem und richtigem Export ist nicht fest gebunden.
6. Widersprüchliche Zusatzzeilen zu Anforderung, Suite oder Sperrpunkt im Zwischenbericht werden nicht abgewiesen.
7. Der Prüferauftrag wird im ganzen Anfrageobjekt gesucht statt nur im Nachrichteninhalt.

Die Einstufung je Randfall steht unter [Prüfrunden](../../.aios/belege/schritt-6/pruefrunden.md#ergebnis-der-neunten-runde).

**Produkt.** Die Grenzen des Lesers und der Übergabe stehen im [Vertrag](../../.aios/contracts/REQ-12-entscheidungsstatus.md) und im [Nachtrag](../../.aios/belege/REQ-12-entscheidungsstatus.md#grenzen-und-offene-entscheidungen).

**Linux.** Geprüft ist der Installer mit seinen Tests. Clients, Zeitplan und ein echter VPS gehören zu Schritt 8.

**Belege.** Die Protokolle der einzelnen Clientaufrufe, die Rohausgaben der Rot-Läufe und die Berichte der Prüfer liegen nicht im Repo. Die abgelegten Protokolle sind von lokalen Pfaden bereinigt. Die [Prüfsummen](../../.aios/belege/schritt-6/lauf/skripte.sha256) binden die beiden Prüfskripte an ihre damalige Fassung.

## Produktive Ablage

Der [Vergleich](../../.aios/belege/schritt-6/produktiv.md) zeigt alle 319 festen Einträge, alle 14 Zugangsmetadaten und alle 6 Git-Einträge unverändert. Fünf bewegliche Einträge weichen ab: die Liste der Plugin-Marktplätze von Claude Code wie schon in Schritt 5, und vier neue Einträge im Codex-Ordner. Die Ursache ist offen. In der Zeit liefen beide Clients im normalen Betrieb, auch die Codex-Prüfer dieses Schritts. Die Messlisten bleiben privat.

Es gab keine produktive Umschaltung und keinen OpenBot-Test. Die Clientläufe und die Hook-Freigabe schreiben in ihre Testprofile und Exportordner unter `/private/tmp`. Der Selbsttest verwendet zusätzlich einen eigenen temporären Ordner des Systems. Der Vergleich deckt nur die erfassten Bereiche zu zwei Zeitpunkten ab.

## Geänderte und neue Dateien

Bei der ersten Übergabe war die Arbeit weder committet noch vorgemerkt. Der anschließende Sicherungsauftrag umfasst den folgenden Stand.

- Geändert, Produkt: `module/aios-coding/scripts/plan.py`, `module/aios-coding/scripts/handover.py`, `tests/test_coding_plan.py`, `tests/test_coding_hooks.py`, `.aios/contracts/REQ-12-entscheidungsstatus.md`, `docs/coding-ablage.md`.
- Geändert, Dokumentation: `.aios/PLAN.md`, `.aios/NOTIZEN.md`, `.aios/belege/REQ-12-entscheidungsstatus.md`.
- Neu: diese Übergabe, `.aios/belege/schritt-6/` und die beiden Prüfskripte unter `pruefungen/umbau-aios-coding/schritt-6/`.
- Hinzu kommen die [Hinweise zu den Prüfskripten](schritt-6/README.md) und die [Vorbereitung für Schritt 7](schritt-7-vorbereitung.md).
- Ausgenommen sind die früheren lokalen Nachträge zu Schritt 4, das PRD, die Startaufträge und die persönlichen Freigabezeilen.

## Hook-Freigabe durch Axel

Der folgende Ablauf dokumentiert die zurückgestellte Probe im isolierten Testprofil. Vor einer späteren Durchführung das Testziel erneut prüfen und bei Bedarf neu vorbereiten. Im Wurzelordner des Repos mit dem dann bestätigten Profilordner aufrufen.

```sh
python3 -IBS pruefungen/umbau-aios-coding/schritt-6/hooks_freigabe.py dialog --root <Profilordner>
```

Es öffnet sich die normale Codex-Oberfläche im Testprofil, ohne Konto und ohne Modell.

1. „Trust this folder?“ mit Enter bestätigen.
2. Bei „2 hooks are new or changed“ Enter für die Ansicht der Hooks.
3. Ersten Hook mit Enter öffnen und mit `t` freigeben. Pfeil nach unten, zweiten Hook mit `t` freigeben.
4. Zweimal Esc, dann `/quit` und Enter.

Danach führt die Sitzung `verify` aus. Dessen Prüfaktionen können je Profil nur einmal beginnen. Die Probe in den Wegwerfprofilen lief mit derselben Tastenfolge.

## Nachstellen und Rückweg

Befehle für Suite, Clientläufe und Freigabe stehen unter [Tests](../../.aios/belege/schritt-6/tests.md#suite-nachstellen).

- **Testprofile.** Sie liegen unter `/private/tmp`. Die Profile der Clientläufe werden nach dem Lauf entfernt. Die Profile der Hook-Freigabe bleiben bis zum Löschen des Ordners erhalten. Der bisherige Betrieb beider Clients lief weiter.
- **Korrektur zu REQ-12.** Bei einer ausdrücklich beauftragten Rücknahme die sechs Produktdateien gemeinsam mit `4602f86` vergleichen. Spätere Änderungen erhalten, die Korrektur gezielt zurücknehmen und den Stand erneut prüfen.
- **Im Zielprofil nach einer späteren Installation.** Geprüft ist der Rückweg für getrennte Profile mit je einem Client, hier verkürzt angegeben: je Sperre `activate.py --module aios-coding --entry hooks/<Hook> --disable`, dann das Modul mit `uninstall.py --module aios-coding` entfernen. `recover.py --rollback` nahm im Lauf diese Entfernung zurück und stellte den Stand mit abgeschalteten Sperren wieder her. Danach wurde die gesamte Installation entfernt. Jeder Aufruf braucht zusätzlich `--config`, für ein Testziel `--home` und zur Ausführung `--apply` mit Bestätigung. Wie bei einer gemeinsamen Installation beider Clients nur der betroffene Client abgeschaltet wird, ist offen. Die Abschaltung gilt je Modul und Hook für alle installierten Clients.

## Was die nächste Sitzung zuerst tun muss

Die [Vorbereitung für Schritt 7](schritt-7-vorbereitung.md) beschreibt die offenen Entscheidungen und Nachweise. In einer neuen Codex-Hauptsitzung zuerst PRD, Plan, Notizen und diese Übergabe lesen und Axel den Stand nennen. Ohne seine persönliche Freigabezeile im Plan und seine separate Startbestätigung bleibt die Sitzung lesend. Bei Widersprüchen anhalten und melden.

**Schritt 7 ist weder freigegeben noch begonnen.** Vor der Umschaltung den ausgewählten Commit einschließlich der Korrektur zu REQ-12 neu prüfen. Die Vorbereitung umfasst keinen Eingriff in die laufende Installation und keinen OpenBot-Test.
