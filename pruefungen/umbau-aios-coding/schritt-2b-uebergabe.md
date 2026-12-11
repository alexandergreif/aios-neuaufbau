# Übergabe Schritt 2b: Zielstruktur und Modulvertrag

Stand: 11.12.2026. Grundlage ist [docs/PRD.md](../../docs/PRD.md), Abschnitt 12 und in Abschnitt 14 der Absatz „Umfang von Schritt 2b“. Ergebnis sind zwei Entwürfe: [zielstruktur.md](../../docs/zielstruktur.md) und [coding-ablage.md](../../docs/coding-ablage.md).

Schritt 2b ist bearbeitet und wartet auf Axels Abnahme. Beide Entwürfe gelten erst mit der Abnahme. Gebaut ist nichts: Paket, Installer und Tests sind unverändert. Die Zweitmeinung von Codex hielt die Entwürfe für nicht abnahmefähig. Neun ihrer zehn Befunde sind eingearbeitet oder offen benannt. Der zehnte betrifft den Stil des bestehenden PRD und liegt Axel als Frage vor. Codex hat die korrigierte Fassung nicht mehr gesehen, siehe Abschnitt 5 und Frage 1 in Abschnitt 7.

## 1. Was erledigt ist

1. **Start.** Axel hat die Freigabezeile am 10.12.2026 eingetragen. Der Vergleich gegen die Hash-Basis meldete zum Start 0 Abweichungen in Klasse `fest` und 245 in Klasse `beweglich`.
2. **Bestandsaufnahme.** Vier Sammler haben lesend gearbeitet. Ergebnis sind vier Beilagen unter `schritt-2b/`: Bestand des Kerns, Bestand der zwei privaten Repos, Bestand des Forge-Materials und die dokumentierten Kontextgrenzen der zwei Clients.
3. **Zielstruktur entworfen.** Repos und Ordner, Aufbau eines Moduls, Modulvertrag `modul.json` mit vier Beispielen, Fähigkeiten, Erweiterungspunkte, Inhalt der Module je Klasse, Kontextgrenzen und die Eingaben für Schritt 3.
4. **Ablage für Coding-Projekte entworfen.** Coding-Teil im Plan, Kennungen, Contract, Stand-Fingerprint mit Prüfwert, Belege, Pfadklassen, drei Sperrpunkte, Projektkonfiguration und die Vorlage in Deutsch und Englisch.
5. **Unabhängig geprüft.** Zwei Erstprüfungen und sechs Nachprüfungen, jede mit einem neu gestarteten Opus-Agenten. Alle blockierenden und wichtigen Befunde sind behoben oder offen benannt.
6. **Zehn Fragen beantwortet.** Axel hat am 11.12.2026 acht Wahlen zu den Entwürfen entschieden, die Zweitmeinung von Codex freigegeben und eine Dauerfreigabe für Pushes erteilt. Die Entscheidungen sind eingearbeitet.
7. **PRD nachgezogen.** Zwei Stellen sind geändert und ein Absatz ist neu. Der Wortlaut steht in Abschnitt 4.
8. **Zweitmeinung von Codex.** Codex hat die Entwürfe, das PRD und die Beilagen gelesen und zehn Befunde gemeldet. Die Hauptsession hat jeden am Text nachvollzogen. Neun sind eingearbeitet oder offen benannt, einer liegt Axel als Frage vor.
9. **Schlussprüfung und Nachprüfung.** Ein neu gestarteter Opus-Agent hat die Fassung nach den Korrekturen zum Codex-Bericht geprüft, ein weiterer die Korrekturen danach, siehe Abschnitt 10.
10. **Private Repos gepusht.** Die drei lokalen Commits auf `umbau/verteilung` liegen auf GitHub.

## 2. Ergebnisse mit Belegen

| Ergebnis | Beleg |
| --- | --- |
| Zielstruktur mit elf Abschnitten und Modulvertrag | `docs/zielstruktur.md` |
| Ablage für Coding-Projekte mit 13 Abschnitten | `docs/coding-ablage.md` |
| Vier Beilagen zum Bestand | `pruefungen/umbau-aios-coding/schritt-2b/` |
| Kontextgrenzen gemessen: 19 Skills je Sprache, größte `SKILL.md` 2.823 Zeichen, Beschreibungen zusammen 3.127 Zeichen, Regelkern 9.575 Zeichen | `schritt-2b/bestand-kern.md`. Codex hat 19, 3.127 und 9.575 nachgemessen |
| Prüfwert für den Fingerprint: zwei Dateien, fünf Prüfsummen | `docs/coding-ablage.md`, Abschnitt 6. Die zwei Objektkennungen sind mit `git hash-object` gegengeprüft |
| 13 Wege, die sich technisch nicht erzwingen lassen, sind offen benannt | `docs/coding-ablage.md`, Abschnitt 9 |
| Testsuite: 179 Tests fehlerfrei | `python3 -B -m unittest discover -s tests` am 11.12.2026 |
| gitleaks 8.30.1 im Kern: kein Treffer | `gitleaks dir .` am 11.12.2026 |
| Produktive Ablage: 0 Abweichungen in `fest` | `hash_basis.py --vergleich` am 11.12.2026 |
| `aios-privat` auf GitHub bei `22afc60`, `aios-blockbrain` bei `c986b9a`, beide nur mit dem Branch `umbau/verteilung` | `git ls-remote` am 11.12.2026, Ausführungsspur in `.aios/NOTIZEN.md` |

## 3. Axels Entscheidungen vom 11.12.2026

Die acht Wahlen zu den Entwürfen stehen mit der verworfenen Alternative in `docs/zielstruktur.md`, Abschnitt 9.

| Nr. | Entscheidung |
| --- | --- |
| 1 | Der Kern liegt künftig unter `module/kern/` |
| 2 | Der Coding-Teil des Plans ist eine eigene Vorlagendatei im Modul `aios-coding` |
| 3 | Keine Freigabe je Ausnahme. Die Übergabe listet Ausnahmen und Lockerungen, das Review prüft sie |
| 4 | Die Kontextgrenzen gelten. Liegt die Summe der Beschreibungen aller aktiven Module über 8.000 Zeichen, warnt der Installer nur |
| 5 | Kein Forge-Befehl wird ein eigener Skill |
| 6 | Der Modulschnitt für die zwei privaten Repos ist der Ausgangspunkt für Schritt 5 |
| 7 | Ein Bestandteil mit ungeklärter Lizenz wird auch aus den privaten Repos nicht installiert |
| 8 | Der Erweiterungspunkt für Zeiterfassung gehört zur Referenz `Externes Schreiben`. Zusätzlich weist `wochenreview` auf den Zeitvorschlag hin. Hier hat Axel anders entschieden als empfohlen |
| 9 | Codex darf vor der Abnahme eine Zweitmeinung abgeben. Ein Auftrag |
| 10 | Dauerfreigabe für Pushes auf `umbau/verteilung` in `aios-privat` und `aios-blockbrain`, nie mit Force und nie auf `main` |

## 4. Änderungen am PRD

Axel hat den Änderungen mit den Wahlen 2 und 5 zugestimmt. Den Wortlaut sieht er hier zum ersten Mal.

**Abschnitt 10, Tabellenzeile „Allgemein nutzbare Entwicklungsbefehle“.**

- Bisher: „Übernehmen, als Skill neu fassen“, Ziel „Skills“.
- Jetzt: „Nicht als eigene Skills übernehmen (Entscheidung Axel, 11.12.2026). Der nützliche Teil von `repo-recon` geht in den Ablauf-Skill“, Ziel „Ablauf-Skill“.

**Abschnitt 14, „Umfang von Schritt 2b“, dritter Punkt.** Angehängt ist der Satz: „Die Felder liegen als eigene Vorlagendatei im Modul AIOS Coding, der Ablauf-Skill fügt sie beim Start in `PLAN.md` ein (Entscheidung Axel, 11.12.2026).“

**Abschnitt 14, neuer Absatz „Änderungen nach Schritt 2b“.** Er hält beide Änderungen mit dem bisherigen Stand und der Begründung fest.

## 5. Zweitmeinung von Codex

Codex (Modell `gpt-6.2-sol`, hoher Denkaufwand, nur lesend) urteilte: nicht abnahmefähig. Es meldete drei blockierende, fünf wichtige und zwei geringe Befunde. Die Hauptsession hat jeden Befund am Text bestätigt.

| Nr. | Schwere | Befund | Was geändert ist |
| --- | --- | --- | --- |
| 1 | blockierend | Verhalten lässt sich über eine Datei der Klasse Build ändern, ohne Rot-Beleg und ohne Eintrag in der Übergabe | Die Klasse ist enger gefasst: Eine Datei mit eigener Programmlogik ist Code. Die Übergabe listet jede geänderte Build-Datei, das Review prüft sie. Der Weg steht in der Tabelle der offenen Wege. Technisch gesperrt ist er nicht, siehe Frage 2 in Abschnitt 7 |
| 2 | blockierend | Der Fingerprint übersieht das Ausführungsrecht und hat kein eindeutiges Byteformat | Der Modus zählt mit, so wie `git add` ihn für den Arbeitsbaum eintragen würde. Das Format ist Byte für Byte festgelegt. Ein Prüfwert mit fünf Prüfsummen liegt bei |
| 3 | blockierend | Ändert der Agent nach dem Review den Text einer Abnahme, gelten Bug-Scan und Review weiter | Beide Belege halten eine Prüfsumme der Tabelle Anforderungen fest und gelten nur, solange sie passt. Die Übergabe zeigt jede Textänderung mit altem und neuem Wortlaut |
| 4 | wichtig | Ein Rot-Beleg kann aus dem Scheitern eines fremden Tests entstehen. Eine Suite ohne Tests kann als grün gelten | Mindestens ein gescheiterter Test trägt die Kennung, und kein gescheiterter Test ist ohne sie. Der erwartete Fehlertext steht in der Fehlermeldung jedes dieser Tests. Die Suite braucht mindestens einen gelaufenen Test. Das Ergebnis `error` zeigt die Übergabe als `rot` mit Vermerk |
| 5 | wichtig | Offen war, was bei einer Erweiterung ohne installiertes Ziel geschieht, wann ein MCP-Server nach einem Einrichtungsschritt eingeschaltet wird und wo Befehle laufen | Drei neue Regeln im Vertrag: Reihenfolge beim Einschalten, Befehle, Erweiterung ohne Ziel |
| 6 | wichtig | Zwei Beispiele verletzten die Feldtabelle bei `origin`. Die Lizenzregel las sich, als dürfe ein ungeklärter Bestandteil auch in den privaten Repos nicht liegen | Bei `own` entfallen Quelle und Stand. Fehlen sie bei fremder oder portierter Herkunft, gilt der Bestandteil wie ungeklärt. Die Angaben zu `humanizer` im Beispiel sind als Platzhalter gekennzeichnet. Die Lizenzregel trennt jetzt Installation und Ablage |
| 7 | wichtig | Eine eingerichtete Hook-Datei belegt in Codex noch keine wirksame Commit-Sperre. Bug-Scan und Review durften dieselbe Kontextkennung tragen | Die Startmeldung nennt getrennt, ob die Hooks aktiv sind und welche Wege als abgedeckt nachgewiesen sind. Bug-Scan und Review tragen verschiedene Kennungen, und keine ist die der schreibenden Sitzung. Ob das Skript das prüfen kann, ist offen und steht in der Tabelle der offenen Wege. Der Nachweis je Client bleibt in Schritt 4 |
| 8 | wichtig | Wahl 8 nannte zwei Auslöser: Modul installiert und Beitrag im Erweiterungspunkt | Ein Auslöser: Der Kern erkennt das Modul daran, dass im Punkt ein Beitrag liegt. Axels Entscheidung ist inhaltlich unverändert, ein erläuternder Satz ist dazugekommen. Ob nur ein Modul für Zeiterfassung den Punkt befüllt, prüft der Installer nicht |
| 9 | gering | Die Coding-Ablage schrieb dem PRD beim Commit eine Bedingung zu, die es erst zur Übergabe verlangt | Der Satz ist berichtigt. Das PRD selbst nennt die Regel an zwei Stellen verschieden, siehe Frage 3 in Abschnitt 7 |
| 10 | gering | Im bestehenden PRD stehen Semikolons als Satztrenner in zehn Zeilen und zwei Halbgeviertstriche in Zeile 145 | Nicht geändert, siehe Frage 4 in Abschnitt 7 |

Bei den Wahlen 1, 2, 4, 5 und 6 fand Codex keine belastbare Abweichung. Die zwei neuen PRD-Änderungen hält es für inhaltlich stimmig.

Nicht geprüft hat Codex nach eigener Angabe: die Live-Dokumentation der Clients, die tatsächliche Ausführung von Hooks, die Trennung der Kontexte, die zwei privaten Repos und deren Lizenzen. Tests hat es nicht ausgeführt.

## 6. Abweichungen

### Vom PRD

- **Keine neue Hauptsession.** Schritt 2b lief nach einer Kontextverdichtung in der Session von Schritt 2. Das ist Axels ausdrückliche Wahl.
- **Freigabezeile.** Die Zeile für Schritt 2b weicht vom Format des PRD ab. Die Hauptsession hat sie als gültig gelesen und nicht verändert.
- **Modelle am 10.12.2026.** Drei der vier Sammler liefen mit Opus statt Sonnet. Axel hatte das für diesen Tag erlaubt. Seit dem 11.12.2026 gilt wieder die Modelltabelle des PRD.
- **Ergänzungen zum PRD.** Beide Entwürfe gehen an benannten Stellen über das PRD hinaus. Die Listen stehen in `zielstruktur.md`, Abschnitt 10, und in `coding-ablage.md`, Abschnitt 12. Sie gelten erst mit der Abnahme.
- **Codex vor den Korrekturen.** Das PRD sieht die Zweitmeinung zur Abnahme vor. Codex hat die Fassung vor den Korrekturen gesehen und sie abgelehnt. Die korrigierte Fassung haben nur Opus-Agenten geprüft, die Schlussprüfung und die Nachprüfung der Korrekturen danach.

### Von den harten Grenzen

- **Sammler.** Der Sammler für die zwei privaten Repos hat im Kern-Repo geprüft, ob sechs Linkziele existieren. Sein Auftrag gab nur die zwei Repos frei. Geöffnet hat er dort nichts. Der Sammler für das Forge-Material hat im Scratchpad kurz eine Hilfsdatei angelegt und wieder gelöscht.
- **Proben eines Prüfers.** Der Logikprüfer hat nach eigener Angabe Proben nur unter `/private/tmp` angelegt. Ob sie im Scratchpad der Sitzung lagen, ist nicht belegt.
- **Codex-Lauf.** Der Codex-Client hat während des Laufs seine eigenen Verlaufsdateien unter `~/.codex` geschrieben. Das ist der Betrieb des Clients. Die Klasse `fest` der Hash-Basis ist unverändert. Was Codex im Einzelnen gelesen hat, belegt nur sein Bericht.
- **Hilfsdatei der Schlussprüfung.** Der Prüfagent hat im Scratchpad kurz eine Hilfsdatei für die Testausgabe angelegt und wieder gelöscht. Erlaubt war ihm dort nur sein Bericht.
- **Testordner im Home.** Die Testsuite legt ihre Testordner unter `~` an und räumt sie wieder ab. Der ältere Ordner vom 23.10.2026 liegt weiter dort und ist nicht angefasst.
- **Pushes.** Zwei Pushes auf `umbau/verteilung` nach Axels Dauerfreigabe, ohne Force. Vorher waren beide Arbeitsbäume sauber, gitleaks meldete für die drei Commits keinen Treffer.

## 7. Offene Fragen an Axel

Die ersten zwei hängen an der Abnahme.

1. **Soll Codex die korrigierte Fassung nachprüfen?** Die Freigabe galt für einen Auftrag. Codex hat drei blockierende und fünf wichtige Befunde gefunden. Die meisten standen schon in der Fassung, die acht Prüfläufe desselben Anbieters gesehen hatten. Optionen: A, ein zweiter Auftrag an Codex, begrenzt auf die Korrekturen und die zehn Befunde. Anbieter wäre wieder OpenAI über den Codex-Zugang in T3, Modell `gpt-6.2-sol` mit hohem Denkaufwand. Codex läse im Kern-Repo die zwei Entwürfe, das PRD, die Beilagen und diese Übergabe. Es wäre ein weiterer Auftrag über das Codex-Kontingent. B, Abnahme ohne Nachprüfung durch Codex. Empfehlung: A.
2. **Build-Dateien.** Die Entwürfe listen jede geänderte Build-Datei in der Übergabe und lassen das Review sie prüfen. Das folgt Wahl 3. Strenger wäre: Ein Commit mit Build-Änderungen gehört wie ein Commit mit Code zu einem Schritt, und dessen Bedingung muss erfüllt sein. Dann braucht auch eine reine Änderung am Manifest einen Schritt. Optionen: A, Liste und Review wie im Entwurf. B, Build am Commit wie Code behandeln. Empfehlung: A, weil sonst jede Abhängigkeit einen eigenen Schritt oder einen Rot-Beleg braucht.
3. **Zwei PRD-Stellen zum Commit.** Im Absatz „Durchsetzung präzisiert“ verlangt der Commit „kein Prüfstand veraltet“. Im Absatz „Sperrpunkte genauer“ verlangt er nur die grüne Suite und keinen Prototyp, Bug-Scan und Review erst zur Übergabe. Die Entwürfe folgen der zweiten Stelle. Vorschlag: Die erste Stelle lautet dann „Commit (Suite grün für den aktuellen Stand, keine Datei unter `prototyp/`)“.
4. **Stil im PRD.** Sollen die zehn Zeilen mit Semikolon und die Zeile 145 bereinigt werden? Empfehlung: ja, in einem eigenen kleinen Schritt ohne inhaltliche Änderung.
5. **Wortlaut der PRD-Änderung.** Passt der Wortlaut aus Abschnitt 4?

Weiter offen und nicht dringend: der Push von `umbau/aios-coding`, der Forge-Daemon vor Schritt 4, die Lizenzdateien für die Video-Skills und `excalidraw-diagram` vor Schritt 5 und die offenen Punkte aus den Übergaben der Schritte 1 und 2.

## 8. Risiken

- **Ungetestete Regeln.** Die Regeln der Coding-Ablage sind Text. Erst die Skripte und Hooks aus Schritt 4 zeigen, ob sie sich so umsetzen lassen. Abschnitt 13 der Coding-Ablage nennt die bekannten offenen Punkte.
- **Weitere Lücken.** Acht Prüfläufe desselben Anbieters haben die meisten Befunde übersehen, die Codex gefunden hat. Weitere Lücken sind deshalb nicht ausgeschlossen.
- **Frische Stellen.** Die Einarbeitung von Axels Entscheidungen haben Codex und die Schlussprüfung gesehen. Die Korrekturen nach dem Codex-Bericht hat nur die Schlussprüfung gesehen, die Korrekturen nach der Schlussprüfung nur die Nachprüfung und die Einträge danach nur das Gegenlesen.
- **Commit-Sperre in Codex.** Die Beilage nennt für Codex kein eigenes Ereignis vor einem Commit. Ob die Sperre dort nativ geht, zeigt erst Schritt 4.
- **Kosten der Prüfung.** Jede Änderung an der Tabelle Anforderungen macht Bug-Scan und Review ungültig, auch eine neue Anforderung für den nächsten Schritt oder die Korrektur eines Tippfehlers. Bis zur nächsten Prüfung nennt die Übergabe dann keinen geprüften Schritt.
- **Lizenzen.** Ohne Lizenzdateien lassen sich die zwölf Video-Skills, `excalidraw-diagram` und damit auch `lernvideo` nach der Umstellung nicht installieren.
- **`humanizer`.** Der Skill überschreitet Grenze 1 und muss für den Kern gekürzt oder aufgeteilt werden.

## 9. Erster Schritt der nächsten Session

Schritt 3 beginnt erst, wenn Axel Schritt 2b abgenommen und die Freigabezeile für Schritt 3 eingetragen hat. Dann:

1. PRD, Plan, Notizen und diese Übergabe lesen. Startmeldung nach PRD geben, Hash-Vergleich laufen lassen.
2. `docs/zielstruktur.md`, Abschnitt 8, ist die Arbeitsliste für Schritt 3: Umzug nach `module/kern/`, `modul.json` für den Kern, mehrere Modulquellen, Zielpfade, Mapping-Dateien, das vollständige Schema, Tests für Kontextgrenzen und Vollständigkeit, die Stellen mit Firmenbezug und der Erweiterungspunkt `kern/timetracking`.
3. Der Installer entsteht in Testprofilen. Die produktive Ablage bleibt bis Schritt 7 gesperrt.

## 10. Prüfung

Die Entwürfe haben vor Axels Antworten zwei Erstprüfungen und sechs Nachprüfungen durch je einen neu gestarteten Opus-Agenten durchlaufen. Die Befundzahlen stehen in `.aios/NOTIZEN.md` unter „Schritt 2b“. Die vier geringen Befunde der sechsten Nachprüfung sind im Wortlaut des Prüfers eingetragen und nicht einzeln nachgeprüft.

Am 11.12.2026 hat Codex die Fassung mit Axels Entscheidungen geprüft, siehe Abschnitt 5.

Die Schlussprüfung hat am 11.12.2026 ein neu gestarteter Opus-Agent übernommen. Die Hauptsession hat ihn mit der Einstellung für hohen Denkaufwand gestartet, er selbst konnte die Einstellung nicht bestätigen. Er hatte beide Entwürfe, die PRD-Änderung, Notizen, Plan, diese Übergabe, den Entwurf der Antwort an Axel und eine Abschrift des Berichts von Codex. Ergebnis: kein blockierender Befund, drei wichtige und zwölf geringe. Wichtig waren drei Punkte. Der Fingerprint ließ offen, ob der Modus aus dem Index oder aus dem Arbeitsbaum kommt. Zwei Vertragsbeispiele nannten bei fremder Herkunft keinen Stand. Die Kontextkennung schloss die schreibende Sitzung nicht aus. Den Prüfwert des Fingerprints hat der Agent unabhängig nachgerechnet, alle Werte stimmen. Die 179 Tests liefen bei ihm fehlerfrei. Die drei wichtigen Befunde und elf geringe sind eingearbeitet. Der zwölfte geringe erledigt sich mit dem Commit: Der Antwortentwurf nannte den Stand schon committet.

Die Nachprüfung hat ein weiterer neu gestarteter Opus-Agent übernommen, gestartet mit derselben Einstellung. Auch er konnte sie nicht bestätigen. Er hatte die überarbeitete Fassung derselben Unterlagen und den Bericht der Schlussprüfung. Ergebnis: kein blockierender Befund. Die drei wichtigen Befunde der Schlussprüfung sind behoben. Von den zwölf geringen sind neun erledigt, einer ist offen benannt, einer erledigt sich mit dem Commit, und einer war nur teilweise behoben. Aus diesem ergab sich ein neuer wichtiger Befund: Zwei Sätze zum Rot-Beleg widersprachen sich darin, ob der erwartete Fehlertext in der Meldung eines oder jedes gescheiterten Tests stehen muss. Jetzt gilt überall: jedes. Dazu kamen vier geringe Befunde zum Wortlaut. Den Prüfwert des Fingerprints hat auch dieser Agent nachgerechnet, alle Werte stimmen.

Die Einträge zu diesen fünf Befunden hat ein dritter neu gestarteter Opus-Agent gegengelesen, dazu einen offenen Punkt, den die Hauptsession danach in Abschnitt 13 der Coding-Ablage ergänzt hat: ob ein Rot-Beleg mehrere erwartete Fehlertexte tragen darf. Er hatte beide Entwürfe, diese Übergabe, Notizen, Plan, den Antwortentwurf und die Berichte der zwei Prüfungen davor. Ergebnis: Die fünf Befunde sind behoben. Neu kamen kein blockierender und kein wichtiger Befund, nur vier geringe zum Wortlaut und zu einer Zählangabe. Sie sind im Wortlaut des Prüfers eingetragen und nicht erneut geprüft. Zwei Vermutungen des Prüfers bleiben offen und gehören zu Schritt 4: ob `git hash-object <pfad>` und `git add` bei besonderen Zeilenenden immer denselben Wert liefern, und dass ein Fehler beim Einsammeln der Tests zu `error` statt zu einem Rot-Beleg führt.

Nicht unabhängig geprüft sind: die Webquellen in `client-grenzen.md`, die nur der Recherche-Agent gelesen hat. Die vier Beilagen als Ganzes. Die zwei privaten Repos, die die Prüfer nur aus der Beilage kennen. Die Größe der HyperFrames-Skills, die nicht gemessen ist. Der Inhalt der gepushten Commits über gitleaks hinaus. Die Läufe von gitleaks, den Hash-Vergleich und den Stand auf GitHub hat nur die Hauptsession ausgeführt. Den Bericht von Codex kennen die Prüfer nur als Abschrift der Hauptsession, Axels Antworten nur aus den Notizen.
