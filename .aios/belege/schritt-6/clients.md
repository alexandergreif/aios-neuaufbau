# Schritt 6. Clients auf dem Mac

Stand 13.12.2026. **Codex und Claude Code haben im getrennten Testprofil Regeln und Skills selbst geladen, und beide Sperren haben über die normalen Werkzeuge der Clients gegriffen.** Alle Antworten kamen von einem lokalen Server mit festen Antworten. Es gab kein Modell, kein Konto und keinen Aufruf nach außen. Ein Modellurteil ist damit nicht belegt.

Die [Übergabe](../../../pruefungen/umbau-aios-coding/schritt-6-uebergabe.md) ordnet die Ergebnisse dem Auftrag zu. Die [Tests](tests.md), die [Prüfrunden](pruefrunden.md) und der [Vergleich der produktiven Ablage](produktiv.md) stehen daneben.

## Geprüfter Stand

| Angabe | Wert |
| --- | --- |
| Zweig und Commit | `umbau/aios-coding`, `4602f8650cf5471ec1c6ee78fd67cbde41381289`, dazu die uncommittete Korrektur zu REQ-12 aus diesem Schritt |
| Quellprüfsumme der Kopie aus `scripts/`, `module/` und `install.sh` | `d0c7d5777ce51b86c1e1fbf036e9083b5cf5712e79338d6907eb8aae44053224`, in allen Läufen beider Clients gleich |
| `paket.json` im Testprofil | Deutsch `1cc0e63e44dfde594311402f5020a85e682cb6a127034f8229b1d0a30b5f12f9`, Englisch `a1a277379994adc9b111b4d2469dd97cf600eeb96df1360861bf825623919dfb` |
| Codex | `codex-cli 0.177.1` |
| Claude Code | `2.1.346` |
| Prüfskripte | [abnahme.py](../../../pruefungen/umbau-aios-coding/schritt-6/abnahme.py) und [hooks_freigabe.py](../../../pruefungen/umbau-aios-coding/schritt-6/hooks_freigabe.py), neunte Fassung. Prüfsummen in [skripte.sha256](lauf/skripte.sha256) |

Je Client gab es ein eigenes Profil und je Profil höchstens einen schreibenden Vorgang. Die Skripte stützen sich auf die unveränderte Fixture aus Schritt 4.

## Natives Laden

Belege: [Codex](lauf/laden-codex.log), [Claude Code](lauf/laden-claude.log). Jede Zeile gilt für Deutsch und Englisch.

| Beobachtung | Codex | Claude Code |
| --- | --- | --- |
| Regeldatei | Vom Client selbst in die Anfrage geladen, 13 ihrer Zeilen gefunden | Ebenso, 13 Zeilen gefunden |
| Skills | 20 von 22 mit Dateipfad angeboten | 20 von 22 mit Beschreibung angeboten |
| Nur auf ausdrücklichen Aufruf | `auftrag-vorbereiten` und `fde`, englisch `prepare-brief` und `fde` | Dieselben |
| Ausdrücklich geladen | `auftrag-vorbereiten`, `fde`, `bug-scan`, `precommit-review` | Dieselben |
| Prüfer | Eigener Kontext, Modell und Denkaufwand von der Hauptsitzung übernommen | Eigener Kontext, Modell von der Hauptsitzung übernommen |
| Zuordnung der Prüferläufe | Je Sprache 2 Läufe an 2 verschiedene Kontexte gebunden | Ebenso |

Der jeweils andere Client erhielt im Profil keine Dateien.

## Hook-Durchsetzung im Beispielablauf

Belege: [Codex](lauf/voll-codex.log), [Claude Code](lauf/voll-claude.log). Jeder Lauf hat 114 Clientaufrufe. Das Ausgangsprojekt und seine ersten beiden Commits legt die Fixture selbst an. Die geprüften Schreib- und Commitversuche im Beispielauftrag liefen danach über die Werkzeuge des jeweiligen Clients. Die Fixture übernahm außerdem die Einrichtung, den Rückweg und das Zurücksetzen einzelner Probeänderungen. Bei Codex lief das Schreiben über `apply_patch`, bei Claude Code über `Write` und `Edit`. Commits liefen bei beiden über die Shell.

| Fall | Ergebnis bei beiden Clients |
| --- | --- |
| Code ohne Contract, ohne Rot-Beleg, mit Startfehler statt fachlichem Fehlschlag | gesperrt |
| Prototyp-Pfad, Code mit Contract und Rot-Beleg | erlaubt |
| Commit mit roter Suite, mit automatischem Vormerken, mit Prototyp im Index | gesperrt |
| Commit mit grüner Suite | erlaubt |
| Offene Notiz, leerer Beschluss, zwei Einträge zu `DEC-01` | S2 wartet, auch wenn das der einzige Grund ist. Der ausgewertete Wartegrund in der Werkzeugantwort war `DEC-01`. Die Grenze dieses Vergleichs bei maskierten Zeichen steht unter [Prüfrunden](pruefrunden.md#ergebnis-der-neunten-runde) |
| Dieselben drei Fälle nur im Index, Beschluss im Arbeitsbaum | Commit gesperrt |
| Beschluss im Index, offene Notiz im Arbeitsbaum | Commit erlaubt |
| Kein Schritt in Arbeit | neue Datei und Änderung an vorhandenem Code gesperrt |
| Bei abgeschalteten Sperren und nach vollständiger Deinstallation | Schreiben und Commit gehen durch |

Ein direkter Skriptaufruf allein zählt hier nicht. Die Sperren kamen als Antwort des Clients auf sein eigenes Werkzeug zurück.

Einen Commit ganz ohne Suite prüfte nur die [Freigabeprobe](#reguläre-hook-freigabe-in-codex) in Codex. Für Claude Code fehlt dieser gesonderte Nachweis.

## Beispielauftrag bis zur Wiederaufnahme

Der Ablauf folgt dem [Testplan](../../../tests/verhalten/README.md) mit dem synthetischen Exportbeispiel.

- Der inhaltlich falsche Export wurde mit Belegen dieses Stands abgelehnt, der richtige angenommen.
- Nach einer weiteren Änderung nannte die Übergabe beide Testbelege als veraltet. Für Bug-Scan und Code-Review stand je genau eine Statuszeile mit `veraltet oder fehlt` im Bericht. Mit frischen Tests allein blieb der Sperrpunkt gesperrt. Erst mit zwei neuen Prüfungen war er erfüllt.
- Der Übergabebefehl endete bei gesperrtem Sperrpunkt mit Status 1 und bei erfülltem mit 0.
- Vor der Formatwahl nennt die Übergabe genau eine Zeile zu S2: `- S2 · Verhalten · Contract ja · wartet auf DEC-01`. Am Ende steht je Schritt genau eine Zeile mit dem Stand geprüft.
- Die exportierten Stände liegen unter [wiederaufnahme](wiederaufnahme/), je Client vor der Formatwahl und nach dem Abschluss.

Je Volllauf gab es 10 Prüferaufrufe mit 10 verschiedenen Kontexten, 4 im Szenario aus Schritt 4 und 6 im Exportteil, jeder mit genau einer Prüferanfrage. Der gespeicherte Bericht ist jeweils die vorbereitete Antwort unter diesem Kontext.

Für die 6 Aufrufe des Exportteils nennen die abgelegten Protokolle den Rückweg der Prüferantwort: Bei Claude Code kam sie in 6 von 6 Aufrufen in der Hauptsitzung an, bei Codex in 0 von 6. Für die 4 Aufrufe des Szenarios nennen sie nur die Wertungsregel. Die Gesamtzahlen stammen aus den Einzelprotokollen der Sitzung, die nicht im Repo liegen: bei Claude Code 8 ja und 2 unklar, bei Codex 8 nein und 2 unklar. Unklar heißt, dass der Antworttext schon im Auftrag stand. Bei Codex ist der Rückweg damit nicht belegt. Die Fixture startet den Prüfer dort, ohne auf ihn zu warten.

## Rückweg je Testziel

Bei beiden Clients: Sperren abgeschaltet, Modul samt Skills, Agent und Dateien entfernt, Rücknahme. Die Rücknahme der Modulentfernung stellte die 214 Einträge der Clientziele und der Runtime mit Inhalt und Linkzielen im Stand der bereits abgeschalteten Sperren wieder her. Zusätzlich stimmte jedes Feld des Registers überein. Danach wurde die gesamte Installation entfernt. Bei der Einstellungsdatei von Claude Code wurden dabei nur die Hook-Einträge und die Namen der Schlüssel auf oberster Ebene verglichen. Geprüft ist dieser Rückweg in Profilen mit je einem Client. Die vollständige Entfernung ließ keines der 141 registrierten Ziele zurück. Keiner der fünf Installeraufrufe änderte die Konfigurationsdatei oder ein Byte des synthetischen Projekts.

## Reguläre Hook-Freigabe in Codex

Das Skript `hooks_freigabe.py` trennt drei Schritte. `prepare` baut ein Profil und zeigt, dass beide verbotenen Aktionen durchgehen, solange die Hooks installiert, aber nicht freigegeben sind. `dialog` öffnet die normale Codex-Oberfläche. `verify` prüft danach in frischen Sitzungen ohne Vertrauensumgehung.

In zwei Wegwerfprofilen wurde der Ablauf mit einer festen Tastenfolge geprobt, [Vorbereitung](lauf/freigabe-probe-prepare.log), [Prüfung](lauf/freigabe-probe-verify.log) und [Ablehnung nach abgebrochenem Dialog](lauf/freigabe-probe-abbruch-verify.log). Nach der Freigabe sperrten beide Hooks und erlaubten die zulässigen Fälle. Mit geändertem Hook-Befehl ging die jeweils verbotene Aktion durch, nach dem Zurücksetzen sperrte der Hook wieder. Im zweiten Profil lehnte `verify` ab, weil der zuletzt gestartete Dialog abgebrochen war.

**Das ist eine Probe des Ablaufs und nicht Axels Freigabe.** Das Nachweisprofil für Axel ist [vorbereitet](lauf/freigabe-nachweisprofil-prepare.log). Dialog und Prüfung stehen aus.

## Was nicht belegt ist

- Ein Modellurteil. Alle Antworten waren fest vorgegeben. Die Verhaltensfälle mit echtem Modell aus dem [Testplan](../../../tests/verhalten/README.md) und der [Ergebnisprüfung](../../../tests/verhalten/ergebnispruefung.md) sind nicht gelaufen.
- Die Wiederaufnahme selbst: eine frische lesende Sitzung, ihre gesicherte JSON-Antwort mit Sollvergleich und die getrennt bewertete Rückfrage zum offenen Exportformat. Geprüft und exportiert sind nur die drei Dateien des Stands.
- Der Rückweg der Prüferantwort bei Codex.
- Bei Claude Code steht die Agentenkennung nicht in der Anfrage des Prüfers. Die Zuordnung von Kennung und Auftrag stützt sich auf den einzigen Agent-Aufruf und die einzige Prüferanfrage des Laufs.
- `NotebookEdit` bei Claude Code.
- Der Normalbetrieb mit Berechtigungsabfragen. Der Volllauf lief bei Codex mit `--sandbox danger-full-access` und Vertrauensumgehung für Hooks, bei Claude Code mit `bypassPermissions`. Nur die Freigabeprobe prüft die Wirkung der Codex-Hooks ohne Vertrauensumgehung.
- Nach der Modulentfernung wurden einzelne Ziele geprüft, nicht der ganze Restbestand.
- Die Modelltests des zweiten Macs. Sie wurden nicht vorgezogen.
- Die ausführlichen Einzelprotokolle der Clientaufrufe liegen nur im Arbeitsordner der Sitzung und sind nicht dauerhaft. Im Repo liegen die Laufübersichten. Die Läufe lassen sich nach der [Testanleitung](tests.md#clientläufe-nachstellen) wiederholen.
