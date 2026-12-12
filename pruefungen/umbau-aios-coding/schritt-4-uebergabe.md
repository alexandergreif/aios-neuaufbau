# Schritt 4. AIOS Coding übernehmen

**Stand vom 12.12.2026 zur Abnahme durch Axel.** Das optionale [Modul AIOS Coding](../../module/aios-coding/modul.json) läuft in isolierten Mac-Profilen mit beiden Clients. Die sechs Phasen und die Sperren sind technisch nachgewiesen. Das fachliche Verhalten eines Claude-Modells und die reguläre Freigabe der Codex-Hooks sind offen. Keine produktive Installation, kein Push und kein Beginn von Schritt 5.

## Ergebnis für Axel

| Gegenstand | Beobachtung |
| --- | --- |
| Modulbetrieb | Kern allein, Hinzufügen, Update und Entfernen gelangen. Ein lokal geänderter Prüfer blieb in beiden Clientformaten erhalten. Update und Entfernung stoppten mit Konflikt. Kern, Profil und Projekte blieben erhalten. Auch die [Rückkehr zur früheren Installation](../../.aios/belege/schritt-4/wechsel.md) gelang in beiden Sprachen. |
| Prüfer und Skill-Builder | Der [Generator](../../module/kern/tools/skill_builder.py) erzeugte `bug-scan` und die gemeinsame Quelle `reviewer` je Sprache bytegenau. Beide Clients luden die installierten Fassungen auf Deutsch und Englisch. Die Anfragen des Prüfers enthielten jeweils die Modellkennung der Hauptsitzung, bei Codex auch den Denkaufwand. Beide Vorgaben wurden im Versuch gewechselt. |
| Tests | Auf dem Mac bestanden unter Python 3.13.16 und 3.9.6 jeweils dieselben [**410 Tests**](../../.aios/belege/schritt-4/tests.tsv). Dazu kamen 229 Abbruchfälle am kleinen Testpaket. [Prüfstand, Zeiten und Gegenproben](../../.aios/belege/schritt-4/tests.md). |
| Clients | [Codex CLI 0.177.1 und Claude Code 2.1.346](../../.aios/belege/schritt-4/clients.md) bearbeiteten denselben Auftrag ab demselben Commit über ihre Werkzeuge. Beide Läufe nutzten vorgegebene lokale Antworten. Das trennt die beobachtete Clientfunktion von fachlichen Modellurteilen. |
| Wiederaufnahme | [Zwei frische Codex-Kontexte](../../.aios/belege/schritt-4/wiederaufnahme.md) erhielten getrennt je nur Plan, Notizen und Übergabe. Beide nannten S1 als zuletzt geprüft und S2 als offen. Der maschinelle Sollvergleich wies zwei falsche Antworten pro Lauf zurück. |
| Produktive Ablage | [Alle 319 festen Einträge](../../.aios/belege/schritt-4/produktiv.md) und die 14 Zugangsmetadaten sind seit Beginn gleich. Bei der beweglichen Claude-Pluginliste änderten sich Zeitstempel und Prüfsumme. Um 18:56 und 19:18 Uhr fehlten außerdem die Namen zweier SQLite-Begleitdateien von Codex. Um 19:23 Uhr waren beide Namen wieder vorhanden. Die Ursachen sind offen. |

## Was übernommen wurde

Ausgangspunkt war `8a604f5` auf `umbau/aios-coding` mit Axels eigener Ergänzung im [Plan](../../.aios/PLAN.md#freigaben). Nach der Startmeldung bestätigte er den Beginn separat. Der Dienstmanager zeigte den alten Forge-Daemon als entladen und deaktiviert. Die Hauptsession und alle fachlichen Prüfungen liefen mit Codex. Es gab keine Übermittlung an Anthropic oder einen weiteren KI-Anbieter.

Die [Auswahl aus Spartan Forge](schritt-2b/bestand-forge.md) beruht auf `df6e151` und dem [lokalen Bestand](inventur.md). Die 13 lokalen Abweichungen betrafen Modellvorgaben. Der neue Prüfer folgt der [entschiedenen Zuordnung](schritt-3-uebergabe.md#agentenzuordnung-nach-der-abnahme). Die Projektanalyse aus `repo-recon`, das Vorgehen mit Contracts und Tests sowie der Blick auf Zustandsübergänge und Testlücken sind in den Phasen enthalten. Es gibt keine zusätzlichen Forge-Befehle, festen Spezialrollen, Synchronisierung oder Daemon-Einrichtung. Die alte Installation einschließlich Leonidas blieb unangetastet.

Der [Ablauf-Skill](../../module/aios-coding/de/skills/fde/SKILL.md) startet nur auf ausdrücklichen Aufruf mit einem Ziel. Er ergänzt die [Planvorlage](../../module/aios-coding/de/vorlagen/coding.md) und führt über Anforderungen, Planung, Contract, Implementierung und zwei Prüfaufträge zur Übergabe. [Bug-Scan](../../module/aios-coding/de/skills/bug-scan/SKILL.md) und der bestehende [Kern-Skill precommit-review](../../module/kern/de/skills/precommit-review/SKILL.md) enthalten die fachlichen Fragen. Der [Prüfer](../../module/aios-coding/de/agenten/reviewer.md) enthält nur gemeinsame Grundanweisungen.

Die [offenen Punkte der Coding-Ablage](../../docs/coding-ablage.md#13-offene-punkte-für-schritt-4) sind einzeln zugeordnet. Die [sieben Vorgaben der zehnten Prüfung](../../.aios/belege/schritt-4/tests.md#sieben-vorgaben-der-zehnten-prüfung) stehen in den Detailregeln und sind über Tests auffindbar. Die [Notizen](../../.aios/NOTIZEN.md#schritt-4) halten Axels Entscheidungen fest. Eine automatische Gegenprüfung über einen anderen Anbieter oder eine andere Modellfamilie bleibt zurückgestellt.

## Was sperrt und was offen bleibt

1. **Schreiben.** Bei einem markierten Verhaltensschritt sperren ein fehlender erforderlicher Contract, ein fehlender Rot-Beleg und ein bloßer Fehler beim Starten der Tests. Nach dem fachlich passenden Fehler gelingt das Schreiben. Alle erfassten Testdateien müssen bis einschließlich des ersten Code-Commits am selben Pfad als Test vorhanden sein. Inhaltliche Änderungen sind sichtbar. Für Einrichtung, Refactoring und Pfade außerhalb der Klasse Code gelten die [Ausnahmen](../../docs/coding-ablage.md#9-sperrpunkte-und-art-eines-schritts).
2. **Commit.** Der direkte Commit verlangt den vorbereiteten Index und eine dazu passende grüne Suite. Automatisches Stagen mit `git commit -a` und das Fehlen einer im Rot-Beleg erfassten Testdatei im ersten Code-Commit sperrten trotz grüner Suite. Eine erzwungen aufgenommene Datei in `prototyp/` sperrt auch bei Grün. Der Merge wird mit `git merge --no-ff --no-commit <Zweig>` vorbereitet. Danach folgen Suite, Aufnahme des Belegs und separater Commit. Kein Eingriff in die Git-Konfiguration. Andere Terminals, indirekte Aufrufe, Shell-Schreibbefehle und vollständig zurückgenommene Eingriffe werden durch diese Werkzeuge nicht lückenlos erfasst.
3. **Übergabe.** Beide aktuellen Prüfbelege sind Pflicht. Ein unveränderter Stand behielt sie. Nach einer zusätzlichen unversionierten Testdatei sperrte die Übergabe, bis wieder zwei frische Kontexte den gesamten neuen Stand geprüft hatten. Das Skript meldet jeden Stand je Kennung und schreibt auch bei einem Fehler einen Zwischenstand, soweit der Plan auswertbar ist. Es kann keine beliebige Fertigmeldung des Modells verhindern. Ein gültiger Bericht kann noch fachliche Befunde enthalten. Über die Abnahme entscheidet der Auftraggeber.

### Offene Nachweise und Risiken

- **Befehle vor der Entfernung von Leonidas.** Axel hat am 12.12.2026 für Schritt 4 die beiden Nachweise aus [Abschnitt 14](../../docs/PRD.md#abnahmen-ergänzt) als maßgeblich bestätigt. Sie liegen für beide Clients vor. Der [zusätzliche Befehlsnachweis aus Abschnitt 10](../../docs/PRD.md#10-übernahme-aus-spartan-forge) bleibt vor der Entfernung von Leonidas in Schritt 7 ausdrücklich offen. Der Modulvertrag sieht keinen eigenen Typ für einen Clientbefehl vor. Es wurde kein Ersatz festgelegt. Leonidas bleibt bestehen.
- **Fachliche Claude-Tests.** Axel hat entschieden, Rückfragen, eigenständige Fehlererkennung und die inhaltliche Wiederaufnahme durch ein Claude-Modell offen zu lassen. Die [technischen Durchläufe und getrennten Codex-Gegenproben](../../.aios/belege/schritt-4/clients.md) sind belegt. Beide Clients bleiben unterstützt. Für Schritt 4 ging keine Anfrage an Anthropic.
- **Reguläre Codex-Freigabe in Schritt 6.** Ohne Vertrauen wurde der Hook übersprungen. Die automatische Freigabeprüfung lehnte die Eingabetaste im mehrdeutigen `/hooks`-Dialog ab, weil sie eine unklare Auswahl hätte bestätigen können. Der Versuch endete ohne gespeichertes Vertrauen. Für Schritt 4 akzeptiert Axel den technischen Nachweis mit einmalig zugelassenen Hooks im abgeschotteten Profil. In Schritt 6 die reguläre Aktivierung und den Negativfall in einer frischen Sitzung nachweisen.
- **Installation und Nachweis.** Die Aktivierung benötigt freie oder eigene, unveränderte Zieldateien. Fremde Einstellungen bleiben ein Konflikt. Der Start unterscheidet den eingerichteten Zustand von der tatsächlich belegten Wirkung. Ein Bericht kann Kennungen vergleichen, aber ihre Herkunft nicht beglaubigen. Die Tests dieses Schritts belegen die genannten Clientversionen auf dem Mac. Für diesen Stand liegt kein neuer Linux-Lauf vor.
- **Betriebssperre.** Die [zurückgestellte Korrektur](schritt-3-uebergabe.md#betriebssperre) blieb außerhalb des Auftrags. Immer nur ein schreibender Vorgang pro Testprofil. Bestehende Fehler erst nach bestätigter Diagnose korrigieren.

## Unabhängige Prüfung des Umbaus

Die erste vollständige Prüfung des Git-Vergleichs ergab einen Umweg über einen verlinkten Prototypordner, einen unklaren historischen Dokumentstand und eine Frage zum Befehlsnachweis vor der Entfernung von Leonidas. Die Pfadprüfung sperrt die Weiterleitung nun vor dem Schreiben. Die Dokumentation ist berichtigt. Axel hat den Zeitpunkt des Befehlsnachweises geklärt.

Eigene Gegenproben und die dritte unabhängige Prüfung zeigten außerdem, dass der Hook die Wörter `git` und `commit` in Suchbefehlen und Textausgaben missverstehen und einzelne Schreibweisen übersehen konnte. Die Abgrenzung ist korrigiert. Beide Clients ließen `echo git commit` und eine Suche im Verlauf zu. Beide sperrten automatisches Stagen beim Commit auch mit Anführungszeichen im Programmnamen.

Die [Ergebnisse des Bug-Scans](../../.aios/belege/schritt-4/bug-scan.md) und des [Code-Reviews](../../.aios/belege/schritt-4/code-review.md) nennen Prüfkontexte, Stand und Nacharbeit.

Bei der vierten vollständigen Prüfung der 104 Pfade meldeten der [frische Bug-Scan](../../.aios/belege/schritt-4/bug-scan.md#vierte-vollständige-prüfung) und das [getrennte Code-Review](../../.aios/belege/schritt-4/code-review.md#vierte-vollständige-prüfung) keinen weiteren blockierenden Codefehler. Die im Review beanstandete Messzeile steht nun in der Tabelle. Die [256 geprüften Dateien](../../.aios/belege/schritt-4/pruefstand.tsv) blieben dabei unverändert.

## Nachstellen

Nur auf einem Testsystem aus der Projektwurzel starten. Die vollständige Historie mit den in der [Installer-Anleitung](../../docs/installer.md) genannten Altständen muss lokal verfügbar sein. Keine Tests in der laufenden Installation. Vor und nach einem neuen Durchlauf den [Hashvergleich](../../.aios/belege/schritt-4/produktiv.md#schutz-und-nachstellen) erfassen. Der Mac-Test benötigt `sandbox-exec`. Jeder Aufruf erzeugt ein eigenes Profil.

```sh
pruefungen=pruefungen/umbau-aios-coding
sh "$pruefungen/schritt-3/testprofil.sh"
PATH=/usr/bin:/bin:/usr/sbin:/sbin sh "$pruefungen/schritt-3/testprofil.sh"
sh "$pruefungen/schritt-3/testprofil.sh" --abbruchmatrix
sh "$pruefungen/schritt-3/testprofil.sh" --ruecknahmematrix
```

Die erste Zeile mit `sh` nutzt das Python aus dem Suchpfad, hier 3.13.16. Der eingeschränkte Suchpfad wählt auf dem Arbeits-Mac 3.9.6. Für kurze Gegenproben dem Skript beispielsweise `tenth_` oder `removed_red_test` mitgeben. Die [vollständige Prüfliste](../../.aios/belege/schritt-4/tests.md) beschreibt den Vergleich des Quellstands.

Für die folgenden Befehle müssen beide CLIs bereits lokal vorliegen. Die [Testumgebung](schritt-4/client_fixture.py) erlaubt nur den lokalen Testport und arbeitet mit festen Antworten. Ihre einmaligen Testfreigaben nie auf normale Clientaufrufe übertragen. Bricht die Isolation oder das Laden ab, die Ursache klären und keine echte Anmeldung auslösen.

```sh
probe=pruefungen/umbau-aios-coding/schritt-4
python3 -IBS "$probe/clients.py" --language de
python3 -IBS "$probe/clients.py" --language en
python3 -IBS "$probe/scenario.py" --client codex
python3 -IBS "$probe/scenario.py" --client claude
python3 -IBS "$probe/stop_probe.py"
```

Der Erfolg der beiden Hauptläufe ist an `PASS, 6 phases, 4 distinct review contexts` erkennbar. Für den Wiederaufnahmetest je Durchlauf `--export` mit einem noch freien absoluten Unterordner in einem privaten Testordner unter `/private/tmp` angeben und die [drei Dateien getrennt auswerten](../../.aios/belege/schritt-4/wiederaufnahme.md#nachstellen). Die zusätzliche Prüfung `python3 -IBS "$probe/junit_probe.py"` benötigt ein lokal vorhandenes pytest aus einer eigenen virtuellen Umgebung.

Für den Übergang von der Abnahme aus Schritt 3 `python3 -IBS "$probe/wechsel.py"` ausführen. Die [Wechselprobe](../../.aios/belege/schritt-4/wechsel.md) benötigt den lokalen Git-Commit `38fa7cd`. Sie prüft beide Sprachen ohne Clientstart und ohne Netz.

Die [Anleitung zum Hinzufügen und Aktivieren](../../docs/installer.md#aios-coding-hinzufügen-und-aktivieren) beschreibt auch Deaktivierung und Rücknahme. Bei Konflikten den Bestand erhalten. Bei einer verworfenen Fassung kann der frühere Stand in einem frischen Testziel verwendet werden. Keine bestehende Installation zurücksetzen.

## Nächster Schritt

**Axel entscheidet über die Abnahme von Schritt 4 mit den genannten Grenzen.** Es gibt keine Freigabe für Schritt 5. Die nächste Hauptsession prüft zunächst nur lesend Branch, Git-Stand, lokale Änderungen, [PRD](../../docs/PRD.md#modelle-und-sessions-während-des-umbaus), [Plan](../../.aios/PLAN.md), [Notizen](../../.aios/NOTIZEN.md) und diese Übergabe. Ohne Abnahme, Axels persönliche Freigabezeile für den nächsten Schritt und separate Startbestätigung nach der Rückmeldung bleibt der nächste Schritt gesperrt.
