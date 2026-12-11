# Übergabe Schritt 2b: Zielstruktur und Modulvertrag

Stand: 11.12.2026. Grundlage ist [docs/PRD.md](../../docs/PRD.md), Abschnitt 12 und in Abschnitt 14 der Absatz „Umfang von Schritt 2b“. Ergebnis sind zwei Entwürfe: [zielstruktur.md](../../docs/zielstruktur.md) und [coding-ablage.md](../../docs/coding-ablage.md).

Schritt 2b ist bearbeitet und wartet auf Axels Abnahme. Beide Entwürfe gelten erst mit der Abnahme. Gebaut ist nichts: Paket, Installer und Tests sind unverändert. Die Zweitmeinung von Codex hielt die Entwürfe für nicht abnahmefähig. Neun ihrer zehn Befunde sind eingearbeitet oder offen benannt. Der zehnte betrifft den Stil des bestehenden PRD und liegt Axel als Frage vor. Codex hat die korrigierte Fassung nicht mehr gesehen, siehe Abschnitt 5 und Frage 1 in Abschnitt 7.

Nachtrag vom 11.12.2026: Der Absatz oben beschreibt den Stand vor den Nachträgen. Axel hat Schritt 2b am 11.12.2026 abgenommen, siehe Abschnitt 18. Den heutigen Stand beschreiben die Abschnitte 18 bis 20.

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

## 11. Nachtrag vom 11.12.2026: Axels Antworten und Folgearbeiten

Die Abschnitte 1 bis 10 zeigen den Stand des Commits `4c3ff3f`. Danach hat Axel die fünf Fragen aus Abschnitt 7 beantwortet.

### Antworten

| Frage | Antwort | Folge |
| --- | --- | --- |
| 1. Codex nachprüfen lassen | Ja, wie vorgeschlagen | Ein zweiter Auftrag an Codex ist gelaufen, siehe unten |
| 2. Build-Dateien | So, wie mit Wahl 3 entschieden | Es bleibt bei Liste und Review. `coding-ablage.md`, Abschnitt 9, hält die Bestätigung fest |
| 3. Zwei PRD-Stellen zum Commit | Die ältere angleichen | Geändert, siehe unten |
| 4. Stil im PRD | Bereinigen | Geändert, siehe unten |
| 5. Wortlaut der PRD-Änderung | Passt | Keine |

### Weitere Änderungen am PRD

- **Abschnitt 14, „Durchsetzung präzisiert“, Punkt „Sperrpunkte“.** Bisher: „Commit (Suite grün, kein Prüfstand veraltet, keine Datei unter `prototyp/`)“. Jetzt: „Commit (Suite grün für den aktuellen Stand, keine Datei unter `prototyp/`)“.
- **Stil.** In zehn Zeilen ist das Semikolon als Satztrenner durch einen Punkt ersetzt und der Satzanfang angepasst. In der Tabelle von Abschnitt 10 steht statt der Wortfolge mit zwei Halbgeviertstrichen jetzt „die Abfolge Planen, Implementieren, Validieren“. Betroffen sind die Abschnitte 7, 10, 11, 12, 13 und 14. Am Inhalt ist nichts geändert.
- **Abschnitt 14, „Änderungen nach Schritt 2b“.** Zwei neue Punkte halten beides fest. Der Punkt zur Bedingung des Commits ist nach der Prüfung dieses Nachtrags berichtigt. Er sagt jetzt, dass nur der Absatz „Durchsetzung präzisiert“ ausdrücklich „für den aktuellen Stand“ nennt.

Das PRD enthält damit keinen Gedankenstrich und kein Semikolon mehr.

### Nachprüfung durch Codex

Codex hat die korrigierte Fassung mit demselben Modell und demselben Denkaufwand nur lesend geprüft. Sein Urteil: weiter nicht abnahmefähig.

Zu den zehn Befunden der ersten Prüfung sagt Codex: Die Befunde 6 bis 10 sind behoben, bei 6 mit offener Lizenzklärung und bei 7 mit offen benanntem Nachweis in Schritt 4. Befund 5 ist für seine drei ursprünglichen Fragen behoben, am vierten Vertragsbeispiel blieb eine Lücke. Die Befunde 1 bis 4 waren nur teilweise behoben. Aus diesen Resten folgen die neuen Befunde unten. Zu Befund 9 merkt Codex an, dass nur die ältere der zwei PRD-Stellen ausdrücklich „für den aktuellen Stand“ sagt. Inhaltlich hält es die zwei Stellen für gleich, das PRD ist dafür nicht weiter geändert. Den Prüfwert des Fingerprints hat Codex nachgerechnet, alle Werte stimmen. Die Stilbereinigung im PRD ändert nach seinem Urteil keine Vorgabe. Die Änderungen zu Projektvorlage und Entwicklungsbefehlen ergeben nach seinem Urteil keinen neuen Widerspruch im PRD.

Neu gemeldet hat Codex drei blockierende, vier wichtige und einen geringen Befund. Die Hauptsession hat jeden am Text bestätigt.

| Schwere | Befund | Was geändert ist |
| --- | --- | --- |
| blockierend | Eine grüne Suite hing nicht am Testbefehl des Plans. Ein vorübergehend verkürzter Befehl erzeugte einen gültigen Beleg | Ein Beleg zu Tests gilt nur für den Befehl, der im Plan steht. Am Commit zählt der Plan des Commits. Eine committete Änderung des Befehls listet die Übergabe. Der berechnete Stand verwendet nur Belege, die zum Befehl passen. Testbefehle ändern sich in der Regel zwischen zwei Schritten und werden vorher committet. Für eine nötige Änderung während eines Schritts gibt es einen festen Weg |
| blockierend | Der Fingerprint folgt dem Stand, den Git führt. Der Arbeitsbaum kann davon abweichen, etwa beim Ausführungsrecht mit ausgeschaltetem `core.fileMode` oder bei Zeilenenden, die Git umwandelt | Nicht technisch geschlossen. Die Grenze steht jetzt in `coding-ablage.md`, Abschnitt 6, in der Tabelle der offenen Wege und als offener Punkt für Schritt 4. Siehe Frage 1 unten |
| blockierend | In der Prüfsumme der Anforderungen konnte ein Tabulator in einer Zelle die Spaltengrenze verschieben, ohne dass sich die Prüfsumme ändert | Ein Tabulator innerhalb einer Zelle ist unzulässig, das Skript bricht ab |
| wichtig | Die Liste der Build-Dateien ließ offen, ob Zwischenstände, Umbenennungen und Wechsel der Klasse zählen | Die Liste nennt geänderte, gelöschte, umbenannte und umgeordnete Dateien. Alle Listen gehen Commit für Commit vor und nehmen Index und Arbeitsbaum dazu. Eine zurückgenommene Änderung bleibt stehen |
| wichtig | Eine Datei, die das Produkt zur Laufzeit liest, kann als Doku durchgehen, etwa eine Markdown-Datei | Solche Dateien gehören in die Klasse Code. Die Übergabe listet jede geänderte Doku-Datei. Das Review prüft die, die bis zu seinem Lauf geändert waren. Eine spätere Doku-Änderung macht es nicht ungültig. Der Weg steht mit dieser Grenze in der Tabelle der offenen Wege |
| wichtig | Die Übergabe konnte das Ergebnis `error` verdecken, und das Ergebnis der Suite fehlte | Der Vermerk steht bei jedem Stand. Die Übergabe zeigt das letzte Ergebnis der Suite |
| wichtig | Das vierte Vertragsbeispiel erklärte die Dateien nicht, die seine Befehle brauchen | Paketliste, Sperrdatei, Serverordner und Skriptordner sind erklärt, die Programme, die die Befehle starten, stehen unter `requires.runtime` |
| gering | Abschnitt 5 dieser Übergabe behauptet zu viel: Das Format des Fingerprints sei festgelegt und `error` erscheine als `rot` | Abschnitt 5 bleibt als Stand des Commits `4c3ff3f` stehen. Es gelten die Einschränkungen aus dieser Tabelle |

Die Tabelle der offenen Wege hat jetzt 16 Zeilen statt 13. Zwei kamen mit den Befunden von Codex dazu, eine mit der Prüfung dieses Nachtrags, siehe unten. Das Review hat sechs zusätzliche Prüfpunkte statt fünf.

Nicht geprüft hat Codex nach eigener Angabe: die Dokumentation der Clients, die Ausführung von Hooks, den Installer, die privaten Repos, die Lizenzen und die Tests. Seine erste Zweitmeinung kannte es nur aus der Kurzfassung im Auftrag.

### Offene Fragen an Axel

1. **Fingerprint und Arbeitsbaum.** Der Fingerprint beschreibt den Stand so, wie Git ihn committen würde. Das hat einen Grund: So lässt er sich auch für einen Commit berechnen, und das braucht die Zeitbedingung des Rot-Belegs. Der Preis: Was Git nicht führt, sieht er nicht. Das betrifft das Ausführungsrecht bei ausgeschaltetem `core.fileMode` und Inhalte, die Git beim Aufnehmen umwandelt, vor allem Zeilenenden, aber auch Filter. Optionen: A, wie im Entwurf. Die Grenze ist offen benannt. Ob das Skript die Abweichung erkennt und meldet, klärt Schritt 4. B, Vorschlag von Codex. Jeder Beleg trägt zusätzlich eine Prüfsumme über die tatsächlichen Bytes und das tatsächliche Ausführungsrecht im Arbeitsbaum und gilt nur, solange auch sie passt. Das braucht ein zweites Byteformat mit eigenem Prüfwert. C, Vorschlag aus der Prüfung dieses Nachtrags. Das Skript vergleicht vor jedem Beleg, ob Arbeitsbaum und Git-Stand bei Ausführungsrecht oder Bytes abweichen, und schreibt dann keinen Beleg. Das braucht kein zweites Format. In einem Projekt, in dem `core.fileMode` aus ist oder Git Inhalte gewollt umwandelt, entsteht dann ohne erklärte Ausnahme kein Beleg. Ob der Vergleich in allen Fällen trägt, ist nicht belegt und wäre in Schritt 4 nachzuweisen. Empfehlung: C, weil es den Befund für den üblichen Fall schließt, ohne die Festlegung des Fingerprints zu ändern. Codex stuft den Punkt als blockierend ein. Im Entwurf steht bis zu Axels Entscheidung A.
2. **Dritter Lauf von Codex.** Codex hat die Entwürfe zweimal abgelehnt und beim zweiten Mal drei neue blockierende Befunde gefunden. Eine zustimmende Zweitmeinung des anderen Anbieters gibt es damit nicht. Die zwei freigegebenen Aufträge sind verbraucht. Optionen: A, ein dritter Auftrag an Codex, begrenzt auf die Korrekturen dieses Nachtrags. Anbieter wäre wieder OpenAI über den Codex-Zugang in T3, Modell `gpt-6.2-sol` mit hohem Denkaufwand, nur lesend. Codex läse im Kern-Repo die zwei Entwürfe, das PRD, die Beilagen und diese Übergabe. Es wäre ein weiterer Auftrag über das Codex-Kontingent. Bleibt danach kein blockierender Befund, arbeitet die Hauptsession wichtige und geringe Befunde ein oder benennt sie als offene Punkte für Schritt 4 und beginnt keine vierte Runde. B, Abnahme ohne weitere Prüfung durch Codex. Die Regeln der Coding-Ablage werden in Schritt 4 gebaut und dort getestet. Empfehlung: A, nach der Entscheidung zu Frage 1, weil das PRD die Zweitmeinung zur Abnahme von Schritt 2b vorsieht und beide Runden belastbare Befunde gebracht haben.

### Was sich an den Abschnitten 1 bis 10 ändert

- Kopf: Codex hat die korrigierte Fassung inzwischen gesehen und erneut abgelehnt. Nicht gesehen hat Codex die Korrekturen dieses Nachtrags.
- Abschnitt 1, Punkt 7: Am PRD sind seit dem Commit weitere Stellen geändert, siehe „Weitere Änderungen am PRD“ oben.
- Abschnitt 2: Es sind 16 offen benannte Wege, nicht 13.
- Abschnitt 5: Zu Befund 2 gilt die Einschränkung aus Frage 1. Zu Befund 4 steht der Vermerk zu `error` jetzt bei jedem Stand.
- Abschnitt 6, „Codex vor den Korrekturen“: Der Satz gilt jetzt für die Korrekturen dieses Nachtrags. Sie haben nur Opus-Agenten geprüft.
- Abschnitt 6, „Codex-Lauf“: Auch seit dem zweiten Lauf sind unter `~/.codex` Zustands- und Verlaufsdateien des Clients geändert. Die Hauptsession hat dazu nur Ordner und Änderungszeit erfasst. Die Klasse `fest` der Hash-Basis ist unverändert.
- Abschnitt 7: Die Fragen 1 bis 5 sind beantwortet. Offen sind die zwei Fragen dieses Nachtrags.
- Abschnitt 8, „Frische Stellen“: Die Korrekturen zu den acht neuen Befunden von Codex hat nur die Prüfung dieses Nachtrags gesehen, die Korrekturen nach ihrem Bericht nur die Nachprüfung.
- Abschnitt 8: Dazu kommt das Risiko, dass es keine zustimmende Zweitmeinung gibt.

### Prüfung des Nachtrags

Die Änderungen am PRD nach dem Commit `4c3ff3f` hat Codex in seiner Nachprüfung gesehen. Nicht gesehen hat es die spätere Berichtigung eines Satzes im Absatz „Änderungen nach Schritt 2b“.

Alle Änderungen seit diesem Commit hat danach ein neu gestarteter Opus-Agent geprüft: beide Entwürfe, das PRD, Notizen, Plan, diesen Nachtrag und den Entwurf der Antwort an Axel, dazu eine Abschrift des zweiten Berichts von Codex. Die Hauptsession hat ihn mit der Einstellung für hohen Denkaufwand gestartet, bestätigen konnte der Agent sie nicht. Ergebnis: kein blockierender Befund, fünf wichtige und acht geringe.

| Wichtiger Befund | Was geändert ist |
| --- | --- |
| Die neue Bindung an den Testbefehl stand nicht in der Statustabelle der Übergabe, nicht beim Ergebnis der Suite und nicht beim Stand `umgesetzt` | Der Stand einer Kennung und der Stand `umgesetzt` verwenden nur passende Belege. Die Übergabe zeigt den letzten Lauf der Suite mit der Zahl der gelaufenen Tests und kennzeichnet, ob er gilt |
| Die Bindung traf auch den Rot-Beleg. Eine rechtmäßige Änderung des Testbefehls hätte ihn ungültig gemacht, ohne Weg zurück | Für einen Rot-Beleg zählt der Plan des ersten Commits, der ihn enthält. Testbefehle ändern sich in der Regel zwischen zwei Schritten und werden vorher committet. Für eine nötige Änderung während eines Schritts gibt es einen festen Weg. In einem neuen Projekt legt sie der Einrichtungsschritt fest. Diese Fassung stammt aus der Nachprüfung, siehe unten |
| Eine Doku-Datei, die nach dem Review geändert wird, sieht das Review nicht, weil Doku nicht im Fingerprint zählt | Nicht geschlossen. Die Grenze steht in der Tabelle der offenen Wege und als offener Punkt für Schritt 4 |
| Frage 1 nannte die Grenze des Fingerprints enger als der Entwurf und ließ eine dritte Option aus | Frage 1 nennt jetzt auch Filter und die Option C |
| Die Suite lässt sich bei gleichem Befehl und gleichem Fingerprint über die Umgebung des Laufs verkürzen, etwa über eine Umgebungsvariable des Testwerkzeugs | Nicht geschlossen. Neue Zeile in der Tabelle der offenen Wege und offener Punkt für Schritt 4 |

Die acht geringen Befunde betrafen einen Satz im Änderungsabsatz des PRD, eine Zählangabe im Plan, die Liste der überholten Stellen oben, einen Satz zur Kernaussage des Fingerprints und einen im Kopf der Coding-Ablage, der alle Befunde eingearbeitet nannte, die fehlende zweite Laufzeit im vierten Vertragsbeispiel, vier Unschärfen in den Regeln der Listen, den Lesestoff in Frage 2 und Produktcode, der unter ein Test-Muster fällt. Alle dreizehn Befunde sind eingetragen.

Die Einarbeitung hat ein weiterer neu gestarteter Opus-Agent nachgeprüft, mit der vollständigen überarbeiteten Fassung und dem überarbeiteten Entwurf der Antwort. Ergebnis: kein blockierender Befund. Zwölf der dreizehn Befunde sind behoben oder offen benannt. Die Regel zum Rot-Beleg bei geändertem Testbefehl war nur teilweise richtig. Sie hielt einen Schritt über mehrere Commits und die Einrichtung eines neuen Projekts auf. Das waren zwei wichtige Befunde. Dazu kamen sechs geringe: eine Zählangabe in der Antwort, zwei Formulierungen, das vierte Vertragsbeispiel, eine Listenregel und ein Befund zu zwei älteren Unstimmigkeiten in der Regel zum Merge und in der Regel zur Konfiguration. Alle acht sind eingetragen, nach den Vorschlägen des Prüfers.

Diese acht Einträge hat ein dritter neu gestarteter Opus-Agent gegengelesen. Er hat dazu acht Abläufe am Wortlaut der Regel zum Testbefehl durchgespielt, vom neuen Projekt über die Änderung des Befehls während eines Schritts bis zum Missbrauch. Ergebnis: Alle acht Befunde sind behoben, jeder Ablauf läuft durch oder wird zu Recht gesperrt. Es bleibt kein blockierender und kein wichtiger Befund. Er hält fest: Verkürzt der Agent einen Testbefehl und committet das, gilt der Beleg für diesen Commit. Sichtbar wird das nur in der Liste der Befehlsänderungen der Übergabe. Der Weg steht in der Tabelle der offenen Wege.

Seine sechs geringen Befunde zum Wortlaut sind nach seinen Vorschlägen eingetragen und nicht erneut geprüft. Das betrifft in der Coding-Ablage vier Sätze: den Zeitpunkt der Testbefehle in Abschnitt 3, den committeten verkürzten Befehl in Abschnitt 7, den Schlusssatz der Merge-Regel in Abschnitt 9 und die Konfiguration während eines Schritts in Abschnitt 10. Dazu drei Formulierungen in diesem Nachtrag und zwei in der Antwort an Axel.

Läufe der Hauptsession nach dem Nachtrag: 179 Tests grün. gitleaks über den Arbeitsbaum ohne Fund. Hash-Vergleich mit 0 Abweichungen in Klasse `fest`, 245 in Klasse `beweglich`.

### Axels Antworten auf die zwei Fragen des Nachtrags

| Frage | Antwort | Folge |
| --- | --- | --- |
| 1. Fingerprint und Arbeitsbaum | Option A | Es bleibt beim Entwurf. Die Grenze ist offen benannt. Ob das Skript die Abweichung erkennt und meldet, klärt Schritt 4. `coding-ablage.md`, Abschnitt 6, hält die Entscheidung fest. Empfohlen hatte die Hauptsession Option C |
| 2. Dritter Lauf von Codex | Ja. Dazu eine Dauerfreigabe: Codex darf ohne Begrenzung eingesetzt werden, um die Arbeit der Hauptsession zu prüfen | Ein dritter Auftrag an Codex ist nach diesen Antworten gestartet. Die Zusage aus Frage 2, keine vierte Runde zu beginnen, entfällt damit. Weitere Läufe richten sich nach den Befunden |

Die Modelltabelle des PRD nennt Codex nur für die Abnahmen von 2b, 3 und 7. Sie ist für die Dauerfreigabe nicht geändert. Ob sie nachgezogen wird, entscheidet Axel.

## 12. Dritte Prüfung durch Codex am 11.12.2026

Codex hat den Stand des Commits `5673c15` geprüft, mit demselben Modell und hohem Denkaufwand, nur lesend. Sein Urteil: weiter nicht abnahmefähig. Axels Entscheidung zum Fingerprint und die Wahl 3 hat es nicht neu aufgerollt.

### Stand der acht Befunde der zweiten Prüfung

| Nr. | Befund | Stand laut Codex |
| --- | --- | --- |
| 1 | Suite nicht an den Testbefehl gebunden | Geschlossen für die Suite. Die neue Regel zum Rot-Beleg hatte eine eigene Lücke |
| 2 | Git-Abbild gegen Arbeitsbaum | Offen benannt. Option A ist überall gleich festgehalten. Einige pauschale Sätze brauchten noch einen Vorbehalt |
| 3 | Tabulator in einer Zelle | Geschlossen |
| 4 | Build-Liste | Geschlossen für die beschriebene Historie. Offen war der Fall, dass die Linie der ersten Elternteile die Basis nicht erreicht |
| 5 | Laufzeitdateien als Doku | Offen benannt |
| 6 | `error` verdeckt, Ergebnis der Suite fehlt | Nicht geschlossen. Ein später gescheiterter Rot-Lauf hatte keinen Ablageort |
| 7 | Viertes Vertragsbeispiel | Geschlossen für die Dateiliste. Der Aufruf von Python blieb unausgesprochen |
| 8 | Abschnitt 5 der Übergabe | Geschlossen |

### Neue Befunde und was geändert ist

| Schwere | Befund | Was geändert ist |
| --- | --- | --- |
| blockierend | Der erste Commit eines Rot-Belegs konnte gegen den Plan im Arbeitsbaum geprüft werden statt gegen den Plan des Commits | Der Sperrpunkt Commit prüft den Befehl des Rot-Belegs gegen den Plan im Index |
| blockierend | In einem Schritt mit Teilcommit konnte ein später erzeugter Rot-Beleg den ursprünglichen ersetzen, etwa nach einem abgeschwächten Test | Hat der Schritt schon einen Commit mit Code, gilt nur der Rot-Beleg aus dem ersten dieser Commits. Das Skript überschreibt ihn nicht |
| blockierend | Bei einem Commit, der die Konfiguration ändert, war offen, mit welcher Fassung Beleg und Sperrpunkt rechnen | Belege und Sperrpunkt dieses Commits rechnen mit der Fassung im Index. Die Sperre am Schreibwerkzeug bleibt bis zum Commit bei der alten Fassung |
| wichtig | Stand einer Kennung, letzter Lauf und Rot-Beleg waren nicht getrennt. Ein gescheiterter Rot-Versuch hatte keinen Ablageort | Jeder Lauf zur Kennung schreibt `test.json`. `red.json` entsteht nur bei gelungenem Rot-Lauf. Der Stand einer Kennung und der Stand `umgesetzt` folgen allein `test.json` |
| wichtig | Wechselte nur einer der zwei Testbefehle, widersprachen sich die Regeln zur Wiederverwendung | Ein Beleg gilt weiter, solange sein eigener Befehl dem Plan entspricht und sein Stand passt |
| wichtig | Die Umgebung des Laufs kann auch einen falschen Rot-Beleg erzeugen | Nicht geschlossen. Die Zeile in der Tabelle der offenen Wege und der offene Punkt für Schritt 4 nennen das jetzt |
| wichtig | Nach einem Vorspulen kann die Basis außerhalb der Linie der ersten Elternteile liegen | Die Übergabe meldet das, bildet die Listen aus dem Gesamtvergleich mit der Basis und kennzeichnet sie als unvollständig. Die Merge-Regel nennt das Vorspulen |
| wichtig | Die Regel zur Kontextkennung ließ eine frische Hauptsession als Prüfer zu. Das PRD verlangt einen frischen Subagenten | Jeder Prüflauf läuft in einem frischen Subagenten, der den Code nicht geschrieben hat |
| gering | Einige Sätze stellten den Fingerprint weiter als Nachweis der Gleichheit dar | Drei Sätze nennen jetzt den Stand, den Git führt, und die Rechte |
| gering | Der Job im vierten Vertragsbeispiel rief Python nicht ausdrücklich auf | Der Befehl lautet `python3 scripts/wochenlauf.py` |
| gering | Der Nachtrag vermischte Anzeige und Gültigkeit des letzten Laufs der Suite. Der Plan führte die Stilfrage zum PRD noch als Ausnahme | Beide Stellen sind berichtigt |

Die Hauptsession hat jeden Befund am Text bestätigt. Zehn sind eingearbeitet. Der Befund zur Umgebung des Laufs ist offen benannt, wie Codex es vorschlägt. Die Tabelle der offenen Wege hat weiter 16 Zeilen, das Review weiter sechs zusätzliche Prüfpunkte.

Codex bestätigt außerdem: Wahl 3 ist für Build-Dateien richtig wiedergegeben. Der PRD-Punkt zur Bedingung des Commits gibt die zwei Stellen richtig wieder.

Nicht geprüft hat Codex nach eigener Angabe: die Testsuite, Hooks, Installer, Testwerkzeuge und die vier Beispielmodule in der Ausführung, dazu externe Quellen, andere Repos, Lizenzen und produktive Ablagen. Frühere Prüfberichte, Axels Antworten und die Läufe der Hauptsession kennt es nur aus den Angaben im Repo.

### Prüfung dieser Korrekturen

Die Korrekturen dieses Abschnitts prüft Codex in einem vierten Auftrag nach. Das Ergebnis folgt in Abschnitt 13.

## 13. Vierte Prüfung durch Codex am 11.12.2026

Codex hat den Stand des Commits `5bd5479` geprüft, mit demselben Modell und hohem Denkaufwand, nur lesend. Sein Urteil: weiter nicht abnahmefähig. Fast alle Befunde sitzen an einer Stelle, dem Rot-Beleg über den ersten Code-Commit, weitere Teilcommits, einen Merge und einen Wechsel der Konfiguration. Die benannten Grenzen bei Arbeitsbaum, Laufumgebung und Client-Hooks kann nach Codex Schritt 4 untersuchen.

### Stand der elf Befunde der dritten Prüfung

| Nr. | Befund aus Abschnitt 12 | Stand laut Codex |
| --- | --- | --- |
| 1 | Rot-Beleg gegen den Plan im Index | geschlossen. Für spätere Commits blieb der Satz mehrdeutig, siehe neuer Befund 1 |
| 2 | Später erzeugter Rot-Beleg ersetzt den ursprünglichen | nicht geschlossen, siehe neue Befunde 1 und 2 |
| 3 | Fassung der Konfiguration beim Commit, der sie ändert | nicht geschlossen, siehe neuer Befund 3 |
| 4 | Ablage eines gescheiterten Rot-Versuchs | geschlossen |
| 5 | Wiederverwendung bei geändertem Testbefehl | geschlossen |
| 6 | Umgebung des Laufs erzeugt einen falschen Rot-Beleg | offen benannt |
| 7 | Basis außerhalb der Linie der ersten Elternteile | nicht geschlossen, siehe neuer Befund 5 |
| 8 | Frischer Subagent als Prüfer | geschlossen. Der technische Nachweis steht mit Schritt 4 aus |
| 9 | Sätze zum Fingerprint | geschlossen |
| 10 | Aufruf von Python im vierten Vertragsbeispiel | geschlossen |
| 11 | Nachtrag und Plan | geschlossen |

Zwei Aussagen aus Abschnitt 12 schränkt diese Prüfung ein. „Zehn sind eingearbeitet“ beschrieb die Bearbeitung, nicht den Prüfstand: Drei dieser zehn stuft Codex als nicht geschlossen ein. Der Satz, der Stand `umgesetzt` folge allein `test.json`, gilt nur für Schritte mit Kennung. Bei einem Schritt ohne Kennung bestimmt der gültige grüne Beleg der Suite den Stand.

### Neue Befunde und was geändert ist

| Schwere | Befund | Was geändert ist |
| --- | --- | --- |
| blockierend | Für den ersten Code-Commit eines Schritts fehlte ein ausdrücklicher Prüfmaßstab. Der Commit konnte bei seiner eigenen Prüfung schon als erster Code-Commit gelten, dann entfiel der Vergleich mit seinem Vorgänger. Ein späterer Code-Commit konnte einen rechtmäßigen Rot-Beleg zurückweisen, wenn der Testbefehl inzwischen geändert war | Die Bedingung Zeitpunkt nennt drei Lagen: vor dem ersten Code-Commit, am ersten Code-Commit und danach. Am ersten Code-Commit vergleicht der Sperrpunkt für jede Kennung die Teilsumme `code` des Rot-Belegs mit der des Vorgängers. Mit diesem Commit sind die Rot-Belege des Schritts verankert, danach zählt der Plan des verankernden Commits. Abweichend vom Vorschlag von Codex zählt vor der Verankerung immer der Plan bei der Prüfung, auch wenn der Rot-Beleg schon in einem früheren Commit ohne Code liegt. Passt sein Befehl dann nicht mehr, wird er neu erzeugt |
| blockierend | Die Merge-Regel konnte einen rechtmäßigen Schritt festsetzen. Abschnitt 2 verlangte nach jedem Merge neue Belege, ein neuer Rot-Beleg war nach einem Code-Commit aber ungültig. Vor dem ersten Code-Commit sperrte eine Regel das Ersetzen, das eine andere verlangte | Abschnitt 2 verlangt nach einem Merge nur neue Testergebnisse und einen neuen Beleg der Suite. Die Merge-Regel trennt zwei Fälle. Sind die Rot-Belege noch nicht verankert, darf der neue Rot-Lauf sie ersetzen. Sind sie verankert, bleiben sie unverändert. Ein Konflikt wird zugunsten der verankerten Fassung aufgelöst, sonst wird die verbleibende Arbeit ein neuer Schritt. Der Sperrpunkt Commit lehnt jeden Commit ab, der einen verankerten Rot-Beleg des laufenden Schritts ändert oder entfernt, auch einen Merge-Commit. Die Sperre gegen das Überschreiben ist berichtigt |
| blockierend | Nach einer Änderung der Konfiguration ließ sich ein alter Beleg nicht von einem neuen unterscheiden, wenn Befehl und Fingerprint gleich blieben. Offen war auch, ob ein gewöhnlicher Lauf nach dem Stagen schon mit der Fassung im Index rechnet | Jeder Beleg hält die Fassung der Konfiguration fest, Belege zu Tests im neuen Feld `config`, Bug-Scan und Review in der neuen Kopfzeile `Konfiguration`. Ein Beleg gilt nur mit der Fassung, mit der die Prüfung rechnet. Die Sperre am Schreibwerkzeug rechnet mit der Fassung des letzten Commits, das Skript und der Sperrpunkt Commit mit der Fassung im Index. Verankerte Rot-Belege behalten ihren Bezug und ziehen bei einem verlegten Belegordner unverändert mit um. Über den Vorschlag von Codex hinaus gehen zwei Punkte: die Kopfzeile für Bug-Scan und Review und die Regel, dass ein Commit mit geänderter Konfiguration keine Code-Änderung enthält, ausgenommen im Einrichtungsschritt |
| wichtig | Der Vergleich der Teilsumme belegt den Code-Stand des Rot-Laufs, nicht die Reihenfolge der Schreibvorgänge. Code, der vor dem Rot-Lauf geschrieben und vollständig zurückgenommen wurde, bleibt unerkannt | Nicht geschlossen. Der Weg steht neu in der Tabelle der offenen Wege und als offener Punkt für Schritt 4. Drei Sätze in den Abschnitten 7 und 9 sagen jetzt, dass nur der Code-Stand belegt ist |
| wichtig | War die Basis nur über einen weiteren Elternteil erreichbar, konnte der Gesamtvergleich die zugesagten Listen nicht bilden. Der Satz, ein Vorspulen mache die Belege veraltet, stimmte bei reinen Doku-Änderungen nicht | Ist die Basis über einen anderen Elternteil erreichbar, wertet die Übergabe alle Commits aus, die seit der Basis dazugekommen und erreichbar sind. Ist sie nicht erreichbar, nennt die Übergabe jede Liste, die sich aus dem Gesamtvergleich nicht ermitteln lässt. Nach einem Vorspulen gelten Belege nach den üblichen Bedingungen aus Abschnitt 7 |
| wichtig | Ein gewöhnlicher Lauf, in dem ein Test der Kennung scheitert, war nicht eindeutig `red` oder `error`. Statustabelle und Gültigkeitstabelle nannten verschiedene Bedingungen für Grün | Die Ergebnisse `green`, `red` und `error` sind für Läufe zur Kennung und für die Suite festgelegt. Der erwartete Fehlertext zählt nur beim Rot-Lauf. Die Statustabelle nennt für `grün` das gültige grüne Testergebnis. Bei einem Schritt ohne Kennung bestimmt der gültige grüne Beleg der Suite den Stand `umgesetzt` |
| gering | Köpfe der Entwürfe, Übergabe, Notizen und Plan zeigten verschiedene Stände. Der Plan führte von der Nachprüfung direkt zur Abnahme | Die Köpfe beider Entwürfe nennen den Stand nach der vierten Prüfung und verweisen auf diesen Abschnitt. Plan und Notizen sind nachgezogen |

Die Hauptsession hat jeden Befund am Text bestätigt. Sechs sind eingearbeitet, der Befund zur Reihenfolge der Schreibvorgänge ist offen benannt, wie Codex es vorschlägt. Die Tabelle der offenen Wege hat jetzt 17 Zeilen statt 16, das Review weiter sechs zusätzliche Prüfpunkte.

Codex bestätigt außerdem: Die Zählung von 16 Wegen und sechs Prüfpunkten stimmte am Stand `5bd5479` an allen maßgeblichen Stellen. Wahl 3 ist für Build-Dateien richtig wiedergegeben. Alle vier Vertragsbeispiele sind gültiges JSON, und das vierte Beispiel passt zur Feldtabelle.

Nicht geprüft hat Codex nach eigener Angabe: Hooks, Installer, Testwerkzeuge, Testsuite und Jobs in der Ausführung, dazu frühere Originalberichte, die Läufe der Hauptsession, externe Quellen, Lizenzen, andere Repos und produktive Ablagen. Die Abläufe hat es am Wortlaut durchgespielt.

### Verlauf der vier Prüfungen

| Prüfung | blockierend | wichtig | gering |
| --- | --- | --- | --- |
| Erste, die Zweitmeinung aus Abschnitt 5 | 3 | 5 | 2 |
| Zweite, Abschnitt 11 | 3 | 4 | 1 |
| Dritte, Abschnitt 12 | 3 | 5 | 3 |
| Vierte, dieser Abschnitt | 3 | 3 | 1 |

Die Zahl der blockierenden Befunde ist in vier Runden nicht gesunken. Der Bereich ist enger geworden: Von den elf Befunden der dritten Prüfung sind sieben geschlossen, und die drei blockierenden der vierten betreffen alle den Rot-Beleg und die Konfiguration. Die Hauptsession hat diese Regeln deshalb zusammenhängend neu gefasst, statt weitere Einzelsätze zu ergänzen.

### Prüfung dieser Korrekturen

Die Korrekturen dieses Abschnitts hat bisher nur die Hauptsession selbst gegengelesen. Codex prüft sie in einem fünften Auftrag nach. Das Ergebnis folgt in Abschnitt 14. Danach entscheidet Axel über die Abnahme.

## 14. Fünfte Prüfung durch Codex am 11.12.2026

Codex hat den Stand des Commits `d0a7a3b` geprüft, mit demselben Modell und hohem Denkaufwand, nur lesend. Sein Urteil: weiter nicht abnahmefähig. Die Verankerung der Rot-Belege über mehrere Code-Commits trägt nach seiner Prüfung. Die drei blockierenden Befunde liegen an anderen Stellen: beim Umzug des Belegordners, beim Ergebnis eines Laufs und beim Beleg vor einem Refactoring.

### Stand der sieben Befunde der vierten Prüfung

| Nr. | Befund aus Abschnitt 13 | Stand laut Codex |
| --- | --- | --- |
| 1 | Prüfmaßstab für den ersten Code-Commit | geschlossen |
| 2 | Merge-Regel setzt einen rechtmäßigen Schritt fest | geschlossen. Welche Testergebnisse der Merge-Commit enthalten muss, blieb mehrdeutig, siehe neuer Befund 4 |
| 3 | Alter Beleg nach einer Änderung der Konfiguration | nicht geschlossen. Die Fassung im Beleg trennt alt und neu. Der Umzug des Belegordners stieß aber an das Verbot von Code-Änderungen, siehe neuer Befund 1 |
| 4 | Reihenfolge der Schreibvorgänge | offen benannt |
| 5 | Basis nur über einen weiteren Elternteil erreichbar | nicht geschlossen, siehe neuer Befund 5 |
| 6 | Ergebnis eines gewöhnlichen Fehllaufs | nicht geschlossen. Die Bedingungen für Grün und Rot überschnitten sich, siehe neuer Befund 2 |
| 7 | Verschiedene Stände in Köpfen, Übergabe, Notizen und Plan | geschlossen |

Die drei bewussten Abweichungen aus Abschnitt 13 trägt Codex mit: den Plan bei der Prüfung vor der Verankerung, die Kopfzeile `Konfiguration` für Bug-Scan und Review und den Commit der Konfiguration ohne Code. Für die dritte verlangt es die Regel aus dem neuen Befund 1.

### Neue Befunde und was geändert ist

| Schwere | Befund | Was geändert ist |
| --- | --- | --- |
| blockierend | Der zugesagte Umzug des Belegordners konnte den Commit sperren, der die Konfiguration ändert. Der neue Pfad eines Belegs galt nach der alten Zuordnung als Code, und der Commit durfte nach keiner der beiden Zuordnungen Code ändern | Der Sperrpunkt beurteilt den Stand vor dem Commit nach der alten Fassung und den Stand danach nach der neuen. Ein Beleg oder Contract, der mit seinem Ordner umzieht, ist an beiden Orten Beleg oder Contract und keine Code-Änderung |
| blockierend | Endete ein Befehl trotz eines gescheiterten Tests erfolgreich, trafen die Bedingungen für `green` und `red` zugleich zu. Für die Suite galt dasselbe, obwohl der Commit eine grüne Suite voraussetzt | `green` verlangt einen erfolgreichen Befehl, mindestens einen einschlägigen gelaufenen Test und keinen gescheiterten Test. `red` verlangt einen gescheiterten Befehl. Alles andere ist `error`. Die drei Ergebnisse schließen einander aus. Die Gültigkeitstabelle verlangt das Ergebnis `green` im Feld `result` |
| blockierend | Beim ersten Commit eines Refactorings konnte der Beleg der Suite von vor dem Umbau schon überschrieben sein, weil jeder Lauf dieselbe `suite.json` schreibt. Der Commit konnte die Bedingung dann nicht nachprüfen | Als Beleg vor Beginn zählt der Beleg der Suite im letzten Commit, nicht der im Arbeitsbaum. Der Sperrpunkt Commit prüft dasselbe am Vorgänger des Commits. Fehlt der Beleg dort, committet der Agent ihn zuerst ohne Code-Änderung |
| wichtig | Offen war, ob ein Merge-Commit Testergebnisse für alle Kennungen des laufenden Schritts verlangt, obwohl dessen Tests dabei beiseitegelegt sind | Der Merge-Commit verlangt von den Belegen nur den grünen Beleg der Suite. Rot-Belege und Testergebnisse je Kennung verlangt er nicht. Einen verankerten Rot-Beleg ändert oder entfernt er nicht. Testergebnisse zu zurückgestellten Tests gehen mit dem nächsten Commit des Schritts mit |
| wichtig | War die Basis nur über einen weiteren Elternteil erreichbar, konnten Änderungen, die schon in der Basis liegen, als neue Änderungen eines fremden Merge-Commits erscheinen. Eine Basis, deren Commit lokal fehlt, war nicht geregelt | Die Listen folgen an jedem Commit dem ersten Elternteil, der die Basis ist oder von dem aus sie erreichbar ist, und vergleichen einen Merge-Commit mit diesem Elternteil. Weicht die Linie vom ersten Elternteil ab, meldet die Übergabe das im Kopf. Fehlt das Commit-Objekt der Basis, meldet sie das und bildet keine Listen seit der Basis. Abweichend vom Vorschlag von Codex gibt es keine getrennte Angabe zum Vergleich mit dem ersten Elternteil, weil die eine Linienregel beide Fälle abdeckt |
| gering | Abschnitt 12 der Coding-Ablage nannte das Merge-Verbot und den Commit der Konfiguration ohne Code ohne ihre Ausnahmen | Beide Kurzfassungen nennen die Ausnahme oder verweisen auf die Regel |

Die Hauptsession hat jeden Befund am Text bestätigt. Alle sechs sind eingearbeitet. Die Tabelle der offenen Wege hat weiter 17 Zeilen, das Review weiter sechs zusätzliche Prüfpunkte.

Beim Einarbeiten hat die Hauptsession selbst eine weitere Lücke gefunden, die Codex nicht gemeldet hat. Die Regel aus Abschnitt 13, dass ein Commit mit geänderter Konfiguration keine Code-Änderung enthält, hätte auch einen Merge-Commit gesperrt, der eine Änderung der Konfiguration aus dem anderen Zweig mitbringt. Die Regel lautet jetzt: Ein Commit, der die Konfiguration ändert, gehört zu keinem Schritt der Art `Verhalten` oder `Refactoring`. Ein Merge-Commit und ein Commit eines Einrichtungsschritts dürfen sie zusammen mit Code ändern.

Codex bestätigt außerdem: Die Zählung von 17 Wegen und sechs Prüfpunkten stimmt am Stand `d0a7a3b`. Ein Schritt mit zwei Kennungen über drei Commits läuft durch, auch mit einem Wechsel des Testbefehls je Kennung, und ein späterer Schritt kann für dieselbe Kennung wieder einen eigenen Rot-Beleg anlegen. Ein Wechsel der Konfiguration am unveränderten Belegort läuft im Einrichtungsschritt, zwischen zwei Schritten und während eines Schritts durch. Die vier Vertragsbeispiele sind gültiges JSON, und Wahl 3 ist einschließlich der Build-Dateien stimmig beschrieben.

Nicht geprüft hat Codex nach eigener Angabe: Hooks, Skripte, Installer, Testwerkzeuge, Jobs und Testsuite in der Ausführung, dazu externe Quellen, Lizenzen, frühere Originalberichte, andere Repos und produktive Ablagen.

### Verlauf der fünf Prüfungen

| Prüfung | blockierend | wichtig | gering |
| --- | --- | --- | --- |
| Erste, die Zweitmeinung aus Abschnitt 5 | 3 | 5 | 2 |
| Zweite, Abschnitt 11 | 3 | 4 | 1 |
| Dritte, Abschnitt 12 | 3 | 5 | 3 |
| Vierte, Abschnitt 13 | 3 | 3 | 1 |
| Fünfte, dieser Abschnitt | 3 | 2 | 1 |

Die Zahl der blockierenden Befunde liegt weiter bei drei je Runde. Zwei der drei blockierenden Befunde dieser Runde gehen auf Sätze zurück, die erst die Einarbeitung der vierten Prüfung gebracht hat: die Regel zum Commit der Konfiguration und die Festlegung der Ergebnisse. Der dritte betrifft die ältere Regel zum Refactoring. Jede Korrektur bringt also neue Sätze, an denen die nächste Prüfung ansetzt. Die Regeln, die eine Prüfung bestätigt hat, sind danach stabil geblieben.

### Prüfung dieser Korrekturen

Die Korrekturen dieses Abschnitts hat bisher nur die Hauptsession selbst gegengelesen. Codex prüft sie in einem sechsten Auftrag nach. Das Ergebnis folgt in Abschnitt 15. Danach entscheidet Axel über die Abnahme.

## 15. Sechste Prüfung durch Codex am 11.12.2026

Codex hat den Stand des Commits `e49cc03` geprüft, mit demselben Modell und hohem Denkaufwand, nur lesend. Sein Urteil: weiter nicht abnahmefähig. Alle sechs Befunde der fünften Prüfung nennt es geschlossen. Die Verankerung der Rot-Belege trägt nach seiner Prüfung im Normalablauf. Drei neue Hindernisse bleiben, dazu zwei wichtige Befunde und ein geringer.

Auf die Frage nach der Tragfähigkeit empfiehlt Codex, den Commit einfacher zu fassen: Für jede Art von Commit soll an einer Stelle stehen, welche Belege und welcher Planstand zählen und welche Regel bei einem Merge vorgeht.

### Stand der sechs Befunde der fünften Prüfung

Alle sechs sind laut Codex geschlossen: der Umzug des Belegordners, die Ergebnisse `green` und `red`, der Beleg vor einem Refactoring, die Testergebnisse im Merge-Commit, die Basis über einen weiteren Elternteil und die Kurzfassungen in Abschnitt 12 der Coding-Ablage.

Die eine Linie zur Basis trägt Codex mit. Die Ausnahme für einen Merge-Commit, der die Konfiguration zusammen mit Code ändert, trägt es für einen Merge außerhalb eines laufenden Schritts und für den Einrichtungsschritt. Für einen Merge während eines laufenden Schritts fehlte der Vorrang, siehe neuer Befund 4.

### Neue Befunde und was geändert ist

| Schwere | Befund | Was geändert ist |
| --- | --- | --- |
| blockierend | Der Entwurf nannte einen Rot-Beleg in einem früheren Commit ohne Code. Ein solcher Commit scheitert aber an der grünen Suite, sobald die Suite die neuen Tests ausführt | Der Satz ist gestrichen. Neue Tests und ihre Rot-Belege bleiben bis zum ersten Code-Commit im Arbeitsbaum und gehen mit ihm mit. Der erste Code-Commit macht die Tests aller Kennungen des Schritts grün. Ein zu großer Schritt wird geteilt. Ein eigener Commit nur mit roten Tests bräuchte eine Änderung der PRD-Vorgabe zur grünen Suite und damit Axels Entscheidung |
| blockierend | Bündelt ein Testbefehl mehrere Werkzeuge und kann eines nicht starten, konnte der Lauf trotzdem als Rot-Beleg gelten, wenn ein anderes den erwarteten Fehler meldet | Das Ergebnis eines Laufs entsteht in fester Reihenfolge, die erste zutreffende Bedingung entscheidet. Ein abgebrochener oder nicht gestarteter Teil und ein fehlender oder ungültiger Testbericht ergeben `error`, auch wenn schon ein passender gescheiterter Test gemeldet ist. Woran das Skript das je Testwerkzeug erkennt, ist ein offener Punkt für Schritt 4 |
| blockierend | Fehlt das Commit-Objekt der Basis, war der Vergleich unmöglich, der Sperrpunkt Übergabe aber nicht geregelt | Bug-Scan und Review gelten dann nicht, und der Sperrpunkt Übergabe ist nicht erfüllt. Das Skript schreibt den Zwischenstand mit diesem Grund |
| wichtig | Offen war, welche Regel gilt, wenn ein Merge während eines laufenden Schritts eine Änderung der Konfiguration mitbringt | Für eine eingehende Änderung gilt allein die Merge-Regel. Die Suite läuft mit der Fassung im Index, verankerte Rot-Belege bleiben geschützt. Eine eigene Änderung der Konfiguration geht weiter nur über den getrennten Commit |
| wichtig | Kommt nach dem Review ein Eintrag in den Listen der Übergabe dazu, ohne dass sich der Fingerprint ändert, bleibt das Review gültig, hat den Eintrag aber nicht gesehen. Beispiel ist eine Änderung an einer Build-Datei samt ihrer Rücknahme nach einem Vorspulen | Nicht geschlossen. Der Weg steht neu in der Tabelle der offenen Wege, der offene Punkt für Schritt 4 nennt jetzt alle Listeneinträge nach dem Review. Für Doku war dieselbe Grenze schon benannt |
| gering | Der Satz, nichts erscheine als neu, was schon in der Basis liegt, ging weiter als die Regel | Der Satz gilt jetzt nur für das, was die Übergabe einem Merge-Commit zurechnet |

Die Hauptsession hat jeden Befund am Text bestätigt. Fünf sind eingearbeitet, der Befund zu Listeneinträgen nach dem Review ist offen benannt. Die Tabelle der offenen Wege hat jetzt 18 Zeilen statt 17, das Review weiter sechs zusätzliche Prüfpunkte.

Der Empfehlung von Codex folgt ein neuer Unterabschnitt „Der Commit je Art“ in Abschnitt 9 der Coding-Ablage. Er nennt eine Grundregel für jeden Commit und je Art, was der Commit darüber hinaus verlangt und ob er die Konfiguration ändern darf. In diesen Fragen geht er anderen Stellen des Entwurfs vor. Für einen Merge-Commit gilt allein seine Zeile.

Zwei Sätze hat die Hauptsession dabei ohne Befund von Codex ergänzt. Testergebnisse des Schritts gehen in seinen Code-Commit mit, ihr Ergebnis prüft der Sperrpunkt Commit aber nicht, darüber entscheidet die Suite. Und ein Scheitern wegen fehlenden Codes zählt nur als erwartet, wenn das Testwerkzeug den Test als gescheitert meldet.

Codex bestätigt außerdem: Die Zählung von 17 Wegen und sechs Prüfpunkten stimmte am Stand `e49cc03`. Ein Refactoring mit vorbereitendem Beleg, mehreren Läufen, zwei Code-Commits und einem Wechsel des Testbefehls läuft durch. Die Ergebnisse der Läufe sind für alle durchgespielten Paare aus Rückgabewert und Testausgang eindeutig. Ein Merge vor der Verankerung, die Verankerung über zwei Code-Commits und ein neuer Rot-Beleg in einem späteren Schritt laufen durch. Die Listenregel trägt beim Vorspulen auf einen fremden Merge-Commit, bei einer Basis außerhalb der Ahnenlinie und bei der Basis `leer`.

Nicht geprüft hat Codex nach eigener Angabe: Hooks, Skripte, Installer, Testwerkzeuge, Testsuite und Jobs in der Ausführung, dazu frühere Originalberichte, externe Quellen, Lizenzen, andere Repos und produktive Ablagen.

### Verlauf der sechs Prüfungen

| Prüfung | blockierend | wichtig | gering |
| --- | --- | --- | --- |
| Erste, die Zweitmeinung aus Abschnitt 5 | 3 | 5 | 2 |
| Zweite, Abschnitt 11 | 3 | 4 | 1 |
| Dritte, Abschnitt 12 | 3 | 5 | 3 |
| Vierte, Abschnitt 13 | 3 | 3 | 1 |
| Fünfte, Abschnitt 14 | 3 | 2 | 1 |
| Sechste, dieser Abschnitt | 3 | 2 | 1 |

Die Zahl der blockierenden Befunde liegt weiter bei drei je Runde. Anders als in der dritten bis fünften Runde sind diesmal alle Befunde der vorigen Prüfung geschlossen. Zwei der drei blockierenden Befunde setzen wieder an Sätzen an, die erst eine der letzten zwei Korrekturen gebracht hat: am Rot-Beleg in einem früheren Commit und an der Regel zur fehlenden Basis. Der dritte betrifft einen Randfall bei zusammengefassten Testbefehlen.

### Prüfung dieser Korrekturen

Die Korrekturen dieses Abschnitts hat bisher nur die Hauptsession selbst gegengelesen. Codex prüft sie in einem siebten Auftrag nach. Das Ergebnis folgt in Abschnitt 16. Danach entscheidet Axel über die Abnahme.

## 16. Siebte Prüfung durch Codex am 11.12.2026

Codex hat den Stand des Commits `91e6380` geprüft, mit demselben Modell und hohem Denkaufwand, nur lesend. Sein Urteil: weiter nicht abnahmefähig. Es bestätigt den Standardablauf für Rot-Belege, den Vorrang von `error` bei abgebrochenen Testläufen und die Regel für ein fehlendes Objekt der Basis. Drei neue Hindernisse bleiben, dazu drei wichtige Befunde und ein geringer.

Zum Stand insgesamt sagt Codex: Die drei blockierenden Fälle betreffen Entscheidungen der Spezifikation und gehören vor die Abnahme. Die Erkennung von Werkzeugfehlern und die Hook-Anbindung können in Schritt 4 geklärt werden.

### Stand der sechs Befunde der sechsten Prüfung

| Nr. | Befund aus Abschnitt 15 | Stand laut Codex |
| --- | --- | --- |
| 1 | Rot-Beleg in einem früheren Commit ohne Code | geschlossen |
| 2 | Teilweise abgebrochener zusammengefasster Testbefehl | geschlossen |
| 3 | Fehlendes Commit-Objekt der Basis | geschlossen. Für die Basis `leer` entstand eine neue Unstimmigkeit, siehe neuer Befund 2 |
| 4 | Merge mit Konfiguration und Code während eines Schritts | geschlossen |
| 5 | Listeneinträge nach dem Review | offen benannt |
| 6 | Satz zu dem, was einem Merge-Commit zugerechnet wird | nicht geschlossen. Der Satz versprach weiter zu viel |

Zur Übersicht „Der Commit je Art“ sagt Codex: Die Grundregel und die Zeilen für Merge-Commit, Commit ohne Code, Einrichtung und Code ohne passenden Schritt liefern in den durchgespielten Fällen ein eindeutiges Ergebnis. Bei den zwei Zeilen zu `Verhalten` trägt die Wahl des Plans. Offen waren der Planstatus beim abschließenden Commit und der Erhalt der Kennungen beim Refactoring, siehe neue Befunde 1 und 4.

### Neue Befunde und was geändert ist

| Schwere | Befund | Was geändert ist |
| --- | --- | --- |
| blockierend | Der Code-Commit, der einen Schritt auf `erledigt` setzt, hatte keinen eindeutigen Planstatus für die Nachprüfung. Die Bedingung des ersten Sperrpunkts verlangt einen Schritt `in Arbeit` | Der Sperrpunkt Commit prüft den Schritt im Plan des Commits. Ein Schritt, den der Commit neu auf `erledigt` setzt, zählt dabei wie `in Arbeit`. Er wartet nicht und erfüllt die Bedingung seiner Art |
| blockierend | Die Regeln zur Basis widersprachen sich in zwei Fällen. Bei der Basis `leer` verlangte der Sperrpunkt Übergabe ein Commit-Objekt. Lag die Basis außerhalb der Ahnenlinie, fehlte die Linie, auf der der erste Code-Commit eines Schritts gesucht wird | `leer` bezeichnet den leeren Ausgangsstand und braucht kein Commit-Objekt. Der erste Code-Commit eines Schritts wird ohne die Basis gesucht: auf der Linie der ersten Elternteile zurück bis zum ersten Commit, in dessen Plan der Schritt nicht `in Arbeit` ist. Codex ließ die Wahl zwischen einer eigenen Regel für die Historie und einem geregelten Stopp. Gewählt ist die eigene Regel |
| blockierend | Ein Commit ohne Code konnte die Modus-Zeile entfernen und damit die Hooks abschalten, obwohl Abschnitt 1 der Coding-Ablage das Gegenteil zusagt | Der Sperrpunkt Commit lehnt jeden Commit ab, der die Zeile entfernt oder ändert, solange sie im letzten Commit steht. Den Modus beendet nur der Auftraggeber selbst, mit einem Commit außerhalb des Clients |
| wichtig | Der Erhalt der Kennungen in den Testnamen fehlte in der Zeile zum Refactoring | Die Zeile nennt ihn. Der Sperrpunkt prüft ihn an jedem Code-Commit des Schritts gegen dessen Vorgänger |
| wichtig | Eine grüne Suite ließ offen, ob die Tests je Kennung am Endstand grün belegt sind. Ein Schritt konnte `erledigt` sein, ohne umgesetzt zu sein | Der Agent setzt einen Schritt erst auf `erledigt`, wenn die Tests jeder Kennung am Endstand gelaufen sind und ihr Stand `grün` ist. Der Sperrpunkt Commit prüft das nicht, er prüft die Suite. Die Übergabe zeigt einen Schritt, der `erledigt`, aber nicht umgesetzt ist |
| wichtig | Für einen Testbefehl, den ein Merge mitbringt, fehlte der Vorrang | Für eingehende Testbefehle gilt wie für die Konfiguration allein die Merge-Regel |
| gering | Die Kurzfassung zur Lesart des Rot-Belegs nannte die Voraussetzung nicht | Abschnitt 12 der Coding-Ablage nennt sie und verweist auf Abschnitt 7 |
| gering | Aus der sechsten Prüfung nicht geschlossen: der Satz zu dem, was einem Merge-Commit zugerechnet wird | Der Satz lautet jetzt, dass die Übergabe einem Merge-Commit die Unterschiede zum gewählten Elternteil zurechnet |

Die Hauptsession hat jeden Befund am Text bestätigt. Alle sind eingearbeitet. Die Tabelle der offenen Wege hat weiter 18 Zeilen, das Review weiter sechs zusätzliche Prüfpunkte.

Ohne Befund von Codex hat die Hauptsession eine Auffangregel ergänzt: Passt ein Commit zu keiner Art oder lässt sich eine Prüfung nicht durchführen, lehnt der Sperrpunkt ab, und der Agent legt den Fall dem Auftraggeber vor.

Zwei dieser Korrekturen sind Festlegungen, die so nicht im PRD stehen und Axel mit der Abnahme vorliegen: Der Modus endet nur durch den Auftraggeber außerhalb des Clients. Und ein Schritt wird erst nach grünen Läufen je Kennung auf `erledigt` gesetzt. Beide stehen in Abschnitt 12 der Coding-Ablage.

Codex bestätigt außerdem: Die Zählung von 18 Wegen und sechs Prüfpunkten stimmt am Stand `91e6380`. Ein Schritt der Art `Verhalten` mit zwei Kennungen läuft durch, auch mit einem Wechsel des Testbefehls vor und nach der Verankerung. Die Ergebnisse zusammengefasster Testbefehle aus zwei Werkzeugen sind eindeutig. Ein Merge mit Code und Konfiguration, der Umzug des Belegordners mit verankerten Rot-Belegen und ein Refactoring ohne Beleg der Suite im letzten Commit laufen durch. Die Übergabe bei einer Basis außerhalb der Ahnenlinie ist bestimmt.

Nicht geprüft hat Codex nach eigener Angabe: Hooks, Skripte, Installer, Testwerkzeuge, Testsuite und Jobs in der Ausführung, dazu frühere Originalberichte, externe Quellen, Lizenzen, andere Repos und produktive Ablagen.

### Verlauf der sieben Prüfungen

| Prüfung | blockierend | wichtig | gering |
| --- | --- | --- | --- |
| Erste, die Zweitmeinung aus Abschnitt 5 | 3 | 5 | 2 |
| Zweite, Abschnitt 11 | 3 | 4 | 1 |
| Dritte, Abschnitt 12 | 3 | 5 | 3 |
| Vierte, Abschnitt 13 | 3 | 3 | 1 |
| Fünfte, Abschnitt 14 | 3 | 2 | 1 |
| Sechste, Abschnitt 15 | 3 | 2 | 1 |
| Siebte, dieser Abschnitt | 3 | 3 | 1 |

Die Zahl der blockierenden Befunde liegt auch nach sieben Runden bei drei. Was eine Runde als geschlossen bestätigt, ist danach geschlossen geblieben, und die Liste der bestätigten Abläufe wächst. Jede Runde findet aber neue Stellen, zuletzt den Schutz der Modus-Zeile, den Planstatus am abschließenden Commit und die Basis `leer`. Ob eine weitere Runde ohne blockierenden Befund endet, ist offen. Ob weiter geprüft oder mit einer Liste offener Punkte abgenommen wird, entscheidet Axel.

### Prüfung dieser Korrekturen

Codex hat die Korrekturen dieses Abschnitts im achten Auftrag nachgeprüft und alle acht Befunde als geschlossen bestätigt. Das Ergebnis steht in Abschnitt 17.

## 17. Achte Prüfung durch Codex am 11.12.2026

Codex hat den Stand des Commits `5e71956` geprüft, mit demselben Modell und hohem Denkaufwand, nur lesend. Sein Urteil: weiter nicht abnahmefähig. Alle acht Befunde der siebten Prüfung nennt es geschlossen. Neu sind vier blockierende, zwei wichtige und ein geringer Befund.

Auf Bitte der Hauptsession hat Codex die neuen Befunde in zwei Gruppen geteilt. Vor dem Bau zu klären sind die vier blockierenden und einer der wichtigen. Auf die Liste für Schritt 4 können der zweite wichtige und der geringe. Im Urteil nennt Codex für diese Liste außerdem den Nachweis der Hook-Anbindung. Er steht schon in Abschnitt 13 der Coding-Ablage.

Zum Stand insgesamt sagt Codex: Es rechnet mit weiteren Befunden der ersten Gruppe, vor allem dort, wo Arbeitsbaum, Index und Git-Historie verschiedene Planstände zeigen.

### Stand der acht Befunde der siebten Prüfung

| Nr. | Befund aus Abschnitt 16 | Stand laut Codex |
| --- | --- | --- |
| 1 | Planstatus am Code-Commit, der einen Schritt auf `erledigt` setzt | geschlossen. Das Wiederöffnen eines Schritts ist ein eigener Fall, siehe neuer Befund 2 |
| 2 | Basis `leer` und Basis außerhalb der Ahnenlinie | geschlossen. Die Folgen eines Vorspulens für die Suche sind ein eigener Fall, siehe neuer Befund 3 |
| 3 | Modus-Zeile ließ sich per Commit entfernen | geschlossen. Die erste Aktivierung im Index blieb offen, siehe neuer Befund 1 |
| 4 | Erhalt der Kennungen in der Zeile zum Refactoring | geschlossen |
| 5 | Grüne Läufe je Kennung vor `erledigt` | geschlossen |
| 6 | Testbefehl, den ein Merge mitbringt | geschlossen |
| 7 | Kurzfassung zur Lesart des Rot-Belegs | geschlossen |
| 8 | Satz zu dem, was einem Merge-Commit zugerechnet wird | geschlossen |

### Neue Befunde und was geändert ist

| Schwere | Gruppe | Befund | Was geändert ist |
| --- | --- | --- | --- |
| blockierend | vor dem Bau | Der erste markierte Commit konnte an der Sperre vorbeigehen. Der Modus galt nur, wenn die Zeile im letzten Commit oder im Arbeitsbaum stand. Stand sie nur im Index, blieb der Hook still | Der Modus gilt, wenn die Zeile im letzten Commit, im Index oder im Arbeitsbaum steht. Am Sperrpunkt Commit gilt er damit auch, wenn nur der Plan des anstehenden Commits sie enthält |
| blockierend | vor dem Bau | Ein Schritt, der `erledigt` ist, ließ sich nicht in einem Commit erneut beginnen und abschließen. Vorgänger und Commit zeigten beide `erledigt`, der Sperrpunkt fand keinen passenden Schritt | Ein erledigter Schritt kann erneut begonnen werden. Der Agent committet den Wechsel auf `in Arbeit` ohne Code-Änderung, bevor er neue Tests oder neuen Code schreibt. Der Schritt beginnt damit für die Sperrpunkte neu und braucht bei der Art `Verhalten` neue Rot-Belege. Das ist der Vorschlag von Codex. Nach der Nachprüfung unten listet die Übergabe jeden erneut begonnenen Schritt |
| blockierend | vor dem Bau | Ein Vorspulen auf einen fremden Merge-Commit konnte den verankernden Commit aus der Linie der ersten Elternteile nehmen. Die Suche fand die Verankerung nicht mehr, obwohl Abschnitt 7 der Coding-Ablage sie weiter als maßgeblich nannte | Ob Rot-Belege verankert sind, entscheidet allein die Suche. Solange ein Schritt der Art `Verhalten` `in Arbeit` ist, spult der Agent nicht vor, auch nicht über einen Pull. Einen nötigen Merge führt er als Merge-Commit aus, dessen erster Elternteil der bisherige letzte Commit ist. Geschieht ein Vorspulen doch und erfüllen die Rot-Belege danach die Bedingung Zeitpunkt nicht mehr, lehnen beide Sperrpunkte Code-Änderungen ab, und die verbleibende Arbeit wird ein neuer Schritt. Das ist strenger als der Vorschlag von Codex, der ein Vorspulen unter Bedingungen zuließ |
| blockierend | vor dem Bau | Der letzte geprüfte Schritt ließ sich nicht immer bestimmen, etwa wenn ein Commit ohne Code-Änderung zwei Schritte abschließt | Die Reihenfolge folgt den Commits auf der Linie der ersten Elternteile. Es zählt der jüngste Commit, der den Schritt neu auf `erledigt` setzt. Ein noch nicht committeter Abschluss zählt als der jüngste und trägt in der Übergabe den Vermerk „vorläufig“. Bei Gleichstand zählt der Schritt, der in der Tabelle Schritte weiter unten steht |
| wichtig | vor dem Bau | Die Übersicht „Der Commit je Art“ nannte die Pflicht zu mindestens einer Kennung bei `Verhalten` nur mittelbar. Bei einer leeren Liste lief die Prüfung „für jede Kennung“ leer durch. Bei `Einrichtung` stand „Nichts“, obwohl der Schritt keine Anforderung tragen darf | Beide Zeilen zu `Verhalten` verlangen mindestens eine Kennung. Der weitere Code-Commit verlangt für jede Kennung des Schritts den verankerten Rot-Beleg. Die Zeile zu `Einrichtung` nennt, dass der Schritt keine Anforderung trägt |
| wichtig | Liste für Schritt 4 | Wie das Skript je Testwerkzeug vollständige Berichte, Testnamen, Fehlertext und den Abbruch eines Teilbefehls erkennt, ist nicht nachgewiesen. Die Regel selbst steht fest | Abschnitt 13 der Coding-Ablage verlangt dafür Prüffälle je unterstütztem Werkzeug |
| gering | Liste für Schritt 4 | Die Übergabe verlangte Commit-Datum und Betreff der Basis, auch bei der Basis `leer`, die keinen Commit hat | Gleich eingearbeitet: Bei der Basis `leer` steht in der Übergabe nur „leerer Ausgangsstand“ |

Die Hauptsession hat jeden Befund am Text bestätigt. Alle sind eingearbeitet. Die Tabelle der offenen Wege hat weiter 18 Zeilen, das Review weiter sechs zusätzliche Prüfpunkte.

Ohne eigenen Befund von Codex, aber wegen seiner Erwartung zu den Planständen, hat die Hauptsession einen offenen Punkt für Schritt 4 ergänzt: Prüffälle für beide Hooks und das Übergabe-Skript, in denen Arbeitsbaum, Index und letzter Commit verschiedene Planstände zeigen. Zeigt ein Prüffall eine Lücke im Entwurf, legt der Agent sie dem Auftraggeber vor.

### Festlegungen, die Axel mit der Abnahme vorliegen

Vier dieser Korrekturen stehen so nicht im PRD. Sie stehen in Abschnitt 12 der Coding-Ablage.

- **Modus über den Index.** Der Modus gilt auch, wenn die Zeile nur im Index steht.
- **Erneut begonnener Schritt.** Ein erledigter Schritt kann wieder auf `in Arbeit` gesetzt werden, mit einem eigenen Commit ohne Code-Änderung. Die Alternative wäre, das Wiederöffnen zu verbieten und jede Korrektur als neuen Schritt zu planen. Gewählt ist der Vorschlag von Codex, weil er ohne neue Sperre auskommt und ein vorschnell gesetztes `erledigt` sich so berichtigen lässt.
- **Kein Vorspulen im laufenden Verhaltensschritt.** Das ist eine Ablaufregel für den Agenten. Ein Hook sieht ein Vorspulen nicht. Geschieht es doch, entscheidet die Suche, und die Sperrpunkte lehnen Code-Änderungen ab, wenn die Rot-Belege die Bedingung Zeitpunkt nicht mehr erfüllen. Codex hatte ein Vorspulen unter Bedingungen vorgeschlagen. Gewählt ist das Verbot, weil es ohne Fallunterscheidung auskommt.
- **Reihenfolge der geprüften Schritte.** Das PRD verlangt den letzten geprüften Schritt, nennt aber keine Reihenfolge.

### Was Codex bestätigt und nicht geprüft hat

Codex bestätigt: Die Zählung von 18 Wegen und sechs Prüfpunkten stimmt am Stand `5e71956`. Der reguläre Start trägt, im leeren Repo mit einem Einrichtungsschritt und im sauberen Bestandsprojekt mit grüner Suite. Eine spätere Entfernung der Modus-Zeile per Commit scheitert. Der erstmalige Abschluss eines Schritts der Art `Verhalten` trägt in einem und in zwei Code-Commits. Ein Merge mit Code, Konfiguration und Testbefehl trägt vor und nach der Verankerung, wenn der laufende Schritt auf der Linie der ersten Elternteile bleibt. Beim Merge mit einem Zweig ohne Modus-Zeile kann der Agent die Zeile im Ergebnis erhalten. Ein Refactoring mit gültigem Beleg der Suite im Vorgänger darf einen Test umbenennen, wenn die Kennung bleibt. Verschwindet sie, lehnt der Hook ab. Die Auffangregel greift bei einem unlesbaren Plan. Beim wieder geöffneten Schritt greift am Stand `5e71956` die Ablehnung für Code ohne passenden Schritt.

Nicht geprüft hat Codex nach eigener Angabe: Hooks, Skripte, Installer, Testwerkzeuge, Testsuite und Jobs in der Ausführung, dazu frühere Originalberichte, externe Quellen, Lizenzen, andere Repos und produktive Ablagen.

### Verlauf der acht Prüfungen

| Prüfung | blockierend | wichtig | gering |
| --- | --- | --- | --- |
| Erste, die Zweitmeinung aus Abschnitt 5 | 3 | 5 | 2 |
| Zweite, Abschnitt 11 | 3 | 4 | 1 |
| Dritte, Abschnitt 12 | 3 | 5 | 3 |
| Vierte, Abschnitt 13 | 3 | 3 | 1 |
| Fünfte, Abschnitt 14 | 3 | 2 | 1 |
| Sechste, Abschnitt 15 | 3 | 2 | 1 |
| Siebte, Abschnitt 16 | 3 | 3 | 1 |
| Achte, dieser Abschnitt | 4 | 2 | 1 |

Die Zahl der blockierenden Befunde ist in acht Runden nicht gesunken, zuletzt waren es vier. Nach Lesart der Hauptsession ist geschlossen geblieben, was eine Runde als geschlossen bestätigt hat, und die Liste der bestätigten Abläufe wächst. Drei der vier neuen blockierenden Befunde betreffen Randfälle: eine Modus-Zeile nur im Index, ein Vorspulen auf einen fremden Merge-Commit und zwei Abschlüsse in einem Commit ohne Code. Der vierte betrifft einen gewöhnlichen Ablauf: die Korrektur an einem erledigten Schritt, etwa nach einem Befund aus dem Review. Auch nach acht Runden war also ein gewöhnlicher Ablauf noch nicht geregelt. Codex rechnet mit weiteren Befunden.

### Die zwei Wege

Die Entscheidung liegt bei Axel.

- **Weiter prüfen.** Codex prüft die Korrekturen dieses Abschnitts in einem neunten Auftrag und sucht weiter. Das schließt Lücken vor dem Bau, hat aber kein absehbares Ende.
- **Mit Liste abnehmen.** Axel nimmt Zielstruktur und Modulvertrag mit den offenen Punkten aus Abschnitt 13 der Coding-Ablage ab. Die Regeln, um die es in den letzten fünf Runden ging, baut erst Schritt 4. Schritt 3 prüft den Installer mit Testmodulen ohne echten Inhalt und hängt an ihnen nicht. Lücken, die erst beim Bau der Hooks auffallen, fängt die Auffangregel: Der Sperrpunkt lehnt ab, und der Agent legt den Fall vor. Das Risiko ist, dass eine solche Lücke eine Regel dieses Entwurfs ändert und Schritt 4 dafür anhält.

Die Hauptsession empfiehlt den zweiten Weg. Die Nachprüfung unten bestätigt die Korrekturen. Die Prüffälle in Schritt 4 spielen die Abläufe am laufenden Hook durch und finden Lücken zu den Planständen verlässlicher als eine weitere Leserunde. Die Auffangregel hält den Schaden einer Lücke klein. Gegen den zweiten Weg spricht, dass die achte Runde noch einen gewöhnlichen Ablauf ungeregelt fand. Wer das höher gewichtet, lässt vor Schritt 4 noch einmal prüfen. Das geht auch nach der Abnahme, während Schritt 3 läuft.

### Prüfung dieser Korrekturen

Ein unbeteiligter Prüfagent (Opus 5.5, hoher Denkaufwand, nur lesend) hat die Korrekturen dieses Abschnitts eng nachgeprüft: ob sie die Befunde der achten Prüfung schließen, ob die geänderten Sätze dem übrigen Entwurf widersprechen, ob dieser Abschnitt den Bericht von Codex richtig wiedergibt und ob Zählungen und Stil stimmen. Das ist keine neunte Prüfung des ganzen Entwurfs, und Codex hat diese Korrekturen nicht gesehen.

Ergebnis der Nachprüfung: Die Korrekturen tragen. Alle sieben Befunde der achten Prüfung nennt der Prüfagent geschlossen. Einen harten Widerspruch zum übrigen Entwurf findet er nicht. Er meldet an den neuen Sätzen einen wichtigen und vier geringe Punkte und merkt einen weiteren nebenbei an. Die Zählung von 18 Wegen und sechs Prüfpunkten und den Stil der geänderten Zeilen bestätigt er.

| Schwere | Punkt der Nachprüfung | Was geändert ist |
| --- | --- | --- |
| wichtig | Ein erneut begonnener Schritt bekommt neue Rot-Belege. Der Vergleich, ob sich Testdateien seit dem Rot-Beleg geändert haben, beginnt damit neu, und das erneute Beginnen stand nur in der Git-Historie | Die Übergabe listet jeden Schritt, dessen Status seit der Basis von `erledigt` auf einen anderen gewechselt hat, mit seinen Kennungen. Das Review prüft die Tests dieser Kennungen wie nachträglich geänderte Tests. Die Zeile zum abgeschwächten Test in der Tabelle der offenen Wege nennt das. Die Tabelle hat weiter 18 Zeilen, das Review weiter sechs zusätzliche Prüfpunkte |
| gering | Der Satz zum Vorspulen sagte mehr zu, als die Hooks durchsetzen. Sie lehnen nur Code-Änderungen ab, und ein neuer Rot-Lauf wäre technisch möglich | Der Satz nennt Code-Änderungen. Dass der Agent dann keine neuen Rot-Belege für den Schritt erzeugt, steht als Ablaufregel da |
| gering | Es fehlte, was gilt, wenn die Suche nach einem Vorspulen einen fremden Commit findet | Dessen Fassung der Rot-Belege gilt als verankert. Ob er unter den Sperrpunkten entstanden ist, lässt sich nicht prüfen |
| gering | Der Verweis „wie vor dem ersten Code-Commit“ nannte für den Sperrpunkt Commit die falsche Lage | Der Satz nennt die ersten zwei Lagen der Bedingung Zeitpunkt |
| gering | Der Satz zur Ablehnung beim erneut begonnenen Schritt setzte voraus, dass kein anderer Schritt `in Arbeit` ist | Der Satz nennt die Voraussetzung |
| nebenbei | Die Übergabe zeigt bei einem erneut begonnenen Schritt den früheren Rot-Beleg als vorliegend, solange der neue fehlt | Offener Punkt in Abschnitt 13 der Coding-Ablage |

An diesem Abschnitt hat der Prüfagent vier geringe Punkte gemeldet. Alle sind eingearbeitet: der Hinweis auf die Hook-Anbindung im Urteil von Codex, drei fehlende Bestätigungen, die Abweichung vom Vorschlag von Codex beim Vorspulen und die Einordnung der neuen Befunde als Randfälle. Die Zahlen, die Zuordnung zu den zwei Gruppen, die Verlaufstabelle und die Aussagen darüber, was geändert ist, hat er bestätigt.

Nicht belegen konnte der Prüfagent die Angaben zu Modell und Denkaufwand von Codex und die Bitte um zwei Gruppen. Beide sind Angaben der Hauptsession aus ihrem Auftrag an Codex, sie stehen nicht im Bericht. Die Prüfagenten hatten diesen Auftrag nicht vorliegen. Den eigenen Denkaufwand konnte er ebenfalls nicht belegen. Auch das ist eine Angabe der Hauptsession aus ihrem Auftrag.

Nicht geprüft hat der Prüfagent: den übrigen Entwurf außerhalb der geänderten Sätze und ihrer direkten Gegenstellen, frühere Abschnitte dieser Übergabe außer 16 und 17, das PRD außer dem Absatz zum Wiederaufnahmetest und die Ausführung von Hooks, Skripten und Tests.

Die Folgekorrekturen aus dieser Tabelle und an diesem Abschnitt, die Fortschreibung in den Notizen und im Plan sowie Zählungen und Stil hat ein zweiter, neu gestarteter Prüfagent (Opus 5.5, nur lesend, hoher Denkaufwand laut Auftrag der Hauptsession) eng nachgeprüft.

Ergebnis der zweiten Nachprüfung: Die Folgekorrekturen tragen. Alle Punkte der ersten Nachprüfung nennt der zweite Prüfagent geschlossen oder offen benannt. Einen harten Widerspruch zu den unveränderten Regeln findet er nicht. Es bleibt bei 18 Zeilen in der Tabelle der offenen Wege und nach seiner Einschätzung bei sechs zusätzlichen Prüfpunkten. Er meldet drei geringe Punkte an Abschnitt 9 der Coding-Ablage und nach eigener Zählung vier geringe an der Fortschreibung.

| Schwere | Punkt der zweiten Nachprüfung | Was geändert ist |
| --- | --- | --- |
| gering | Der Satz, nach einem Vorspulen keine neuen Rot-Belege zu erzeugen, traf auch den Fall vor der Verankerung. Dort werden Rot-Belege nach dem Weg „Noch nicht verankert“ gerade neu erzeugt | Der Satz gilt nur, wenn der Schritt vor dem Vorspulen schon einen Code-Commit hatte. Sonst gilt der Weg „Noch nicht verankert“ |
| gering | Der Verweis auf „die Tabelle unten“ war unscharf, die nächste Tabelle ist eine andere | Der Verweis nennt die Tabelle „Was sich technisch nicht erzwingen lässt“ und ihre Zeile zum Commit außerhalb des Clients |
| gering | Die Ablaufregel zum Vorspulen ist nicht erzwungen. Erzeugt der Agent danach doch neue Rot-Belege für einen verankerten Schritt, beginnt der Vergleich der Testdateien neu, ohne dass die Übergabe es zeigt | Die Zeile zum abgeschwächten Test in der Tabelle der offenen Wege nennt das offen. Die Tabelle hat weiter 18 Zeilen |

Die drei Sätze in dieser Tabelle folgen den Formulierungsvorschlägen des zweiten Prüfagenten. Ein dritter Prüfagent hat sie nicht gesehen, sie sind also nicht erneut geprüft.

An diesem Abschnitt hat der zweite Prüfagent gemeldet: Die Beschreibung seines Auftrags war zu eng, sie ist oben erweitert. Die Aussage, Modell, Denkaufwand und die Bitte um zwei Gruppen stammten aus dem Auftrag an Codex, war aus seinen Quellen nicht belegt, sie ist jetzt als Angabe der Hauptsession gekennzeichnet. Dieselben Angaben stehen im Kopf dieses Abschnitts und in den Notizen weiter als Tatsache, das bleibt so.

Die Einordnung von drei der vier blockierenden Befunde als Randfälle nennt er vertretbar, mit zwei Einschränkungen: Ein Vorspulen entsteht schon durch einen gewöhnlichen Pull. Und die Regel zum letzten geprüften Schritt betrifft auch den Abschluss, der noch nicht committet ist, und der ist nicht selten. Die Aussage, dass Schritt 3 an den Regeln der Coding-Ablage nicht hängt, nennt er einen Schluss, der zum PRD passt, aber dort nicht wörtlich steht.

Nicht geprüft hat der zweite Prüfagent: den übrigen Entwurf außerhalb der Folgekorrekturen und ihrer Gegenstellen, die Abschnitte 13 bis 16 dieser Übergabe, das PRD außer einzelnen Zeilen, den Auftrag der Hauptsession an Codex und die Ausführung von Hooks, Skripten und Tests.

## 18. Axels Entscheidungen im Dialog am 11.12.2026 und Abnahme

Axel ist am 11.12.2026 nachmittags alle offenen Punkte im Dialog durchgegangen, in fünf Fragerunden mit Auswahl. Die Hauptsession hat je Frage den Zusammenhang und die Optionen vorgelegt und nichts geändert, bevor er geantwortet hatte. Die Tabelle nennt seine Wahl im Wortlaut der gewählten Option.

### Antworten

| Nr. | Frage | Axels Wahl | Folge |
| --- | --- | --- | --- |
| 1 | Schutz der Modus-Zeile, Modus auch über den Index | „So annehmen“ | Entwurf unverändert |
| 2 | Neue Tests bis zum ersten Code-Commit | „Lokal bleiben“ | Entwurf unverändert, keine PRD-Änderung |
| 3 | Wann ein Schritt `erledigt` wird | „Ablaufregel reicht“ | Entwurf unverändert |
| 4 | Ungeregelter Fall am Commit | „Im Zweifel ablehnen“ | Entwurf unverändert |
| 5 | Korrektur an einem erledigten Schritt | „Wiederöffnen mit Commit“ | Entwurf unverändert. Verworfen: jede Korrektur als neuer Schritt |
| 6 | Vorspulen im laufenden Schritt | „Verbot im Schritt“ | Entwurf unverändert. Verworfen: der Vorschlag von Codex, es unter Bedingungen zu erlauben |
| 7 | Reihenfolge der geprüften Schritte | „Ein Abschluss je Commit“, auf die Folgefrage „Sperre plus Planreihenfolge“ | Entwurf geändert, siehe unten |
| 8 | Abnahme von Schritt 2b | „Abnehmen, Codex vor Schritt 4“, zum Zeitpunkt „Gleich im Anschluss“ | Abnahme mit Liste offener Punkte. Die neunte Prüfung durch Codex folgt in dieser Hauptsession nach dem Push, die Abnahme wartet nicht darauf |
| 9 | Zeile zu Codex in der Modelltabelle des PRD | „Angleichen“ | PRD geändert, siehe unten |
| 10 | Offene Punkte für Schritt 4 einzeln durchgehen | „Kurzliste am Ende“ | Keine Änderung |
| 11 | Push von `umbau/aios-coding` in das öffentliche Kern-Repo | „Öffentlich pushen“, nach der Prüfung unten „Dauerfreigabe für den Branch“ | Push nach `origin`, zuerst nach dem Einarbeiten, danach ohne Rückfrage, nie mit Force und nie auf `main` |
| 12 | Lizenzdateien der zwölf Video-Skills und von `excalidraw-diagram` | „Ich recherchiere“ | Die Hauptsession legt vor Schritt 5 eine Liste mit Belegen vor, Axel entscheidet je Skill |
| 13 | Quelle von `humanizer` | „Ich suche die Quelle“ | Die Hauptsession sucht die Vorlage und legt den Fund zur Bestätigung vor |
| 14 | Forge-Daemon | „Jetzt durch mich“ | Am 11.12.2026 um 15:51 Uhr entladen und deaktiviert, siehe unten |
| 15 | Änderungszeit von `~/.codex/config.toml` | „Hinnehmen“ | Geschlossen, die Ursache bleibt ungeprüft |

In vier Fragen ist Axel der Empfehlung der Hauptsession nicht gefolgt. Sie hatte bei Frage 7 die Reihenfolge allein nach dem Plan empfohlen, bei Frage 8 die Abnahme ohne weitere Runde von Codex, bei Frage 11 die private Sicherung und bei Frage 14 den Beginn von Schritt 4.

### Was geändert ist

- **Ein Abschluss je Commit.** Die Grundregel in Abschnitt 9 der Coding-Ablage hat einen neuen Punkt: Ein Commit, der kein Merge-Commit ist, setzt höchstens einen Schritt neu auf `erledigt`. Abschnitt 3 nennt die Folge: Die Reihenfolge der geprüften Schritte ist die der Commits. Ist bei mehreren geprüften Schritten derselbe Commit der jüngste, der sie neu auf `erledigt` setzt, oder sind ihre Abschlüsse noch nicht committet, entscheidet die Reihenfolge im Plan. Unter den Commits betrifft das Merge-Commits und Commits, die die Sperre nicht geprüft hat, etwa weil sie außerhalb des Clients, ohne aktiven Modus oder in einem vorgespulten Zweig entstanden sind. Abschnitt 12 nennt die Regel als Ergänzung zum PRD.
- **Ergänzung der Hauptsession, von Axel nicht einzeln entschieden.** Axel hat die Reihenfolge im Plan für zwei Restfälle gewählt: den Merge-Commit und mehrere nicht committete Abschlüsse. Der Prüfagent hat einen dritten Fall gezeigt: einen Commit, den die Sperre nicht geprüft hat und der mehrere Schritte abschließt. Die Hauptsession hat dieselbe Regel auf ihn ausgedehnt, damit das Skript der Übergabe in jedem Fall eine Reihenfolge hat.
- **Abschnitt 12 der Coding-Ablage** kennzeichnet die Punkte, die Axel einzeln entschieden hat. Neu ist dort der Punkt zu neuen Tests, die bis zum ersten Code-Commit lokal bleiben.
- **PRD.** Die Zeile zu Codex in der Modelltabelle nennt jetzt die Dauerfreigabe. Die Änderung steht im PRD unter „Änderungen nach Schritt 2b“. „Nur lesend“ ist eine Lesart der Hauptsession, sie engt die Freigabe ein.
- **Köpfe.** Zielstruktur und Coding-Ablage nennen die Abnahme vom 11.12.2026 mit der Liste offener Punkte.
- **Plan und Notizen** führen die Entscheidungen, den Stand von Schritt 2b und die neuen Grenzen zum Push und zum Forge-Daemon.

### Forge-Daemon

Vor der Aktion war der Job `com.spartanforge.daemon` geladen und nicht deaktiviert. Die Hauptsession hat ihn mit `launchctl disable` und `launchctl bootout` deaktiviert und entladen, beide Befehle endeten ohne Fehler. Beleg nach dem PRD: Der Job erscheint nicht mehr unter den geladenen Jobs, und die Liste der deaktivierten Jobs führt ihn als deaktiviert. Die plist-Datei ist unverändert, gelöscht wurde nichts. Der Rückweg steht in den Notizen und braucht Axels Auftrag. Die Voraussetzung für Schritt 4 aus dem PRD ist damit erfüllt.

### Prüfung vor dem öffentlichen Push

Lokal und nur lesend geprüft, am Stand `3747025`: 20 Commits und 76 Dateien gegenüber `origin/main`. gitleaks meldet für die Historie des Branches keinen Treffer. Der Commit mit diesem Abschnitt kam danach dazu. Ihn prüft gitleaks vor dem Push gesondert. Das Ergebnis trägt die Hauptsession nach dem Push in die Ausführungsspur in den Notizen ein. In den neuen Zeilen stehen keine E-Mail-Adressen, keine Namen von Sitzungs- oder Projektordnern und als Domains nur öffentliche Anbieter. Eine Gegenprobe mit Suchbegriffen aus einer privaten Kundenliste ergab keinen Treffer.

Öffentlich werden rund 760 Pfade und Dateinamen der produktiven Ablage mit Prüfsummen, Rechten und Zeitstempeln, der Benutzerordner, eine Ordnerkennung einer Profilsicherung, der Firmenname in 302 neuen Zeilen und die Arbeitsnotizen. Das hat die Hauptsession Axel vor seiner zweiten Antwort vorgelegt. Schon die erste Frage nannte ihm, dass Inventar, Dateiliste und Hash-Basis mit Pfaden und Dateinamen der produktiven Ablage veröffentlicht würden.

Grenze: Die Gegenprobe deckt nur einen Kunden ab. Andere Kunden- und Personennamen lassen sich maschinell nicht ausschließen. Die Hauptsession hat sie beim Schreiben nie aufgenommen.

### Abweichungen vom PRD und Lesarten

- **Inventar erst nach Durchsicht pushen.** Abschnitt 14 des PRD verlangt Axels Durchsicht, bevor das Inventar gepusht wird. Axel hat Schritt 1, dessen Ergebnis das Inventar ist, am 10.12.2026 abgenommen. Ob er das Inventar dabei vollständig durchgesehen hat, ist nicht belegt. Vor dem Push hat er eine Zusammenfassung dessen gesehen, was öffentlich wird. Die Hauptsession wertet seine zwei Antworten „Öffentlich pushen“ und „Dauerfreigabe für den Branch“ als diese Durchsicht. Das ist ihre Lesart. Der Push lässt sich nicht sicher zurücknehmen.
- **Die Sitzung läuft nach der Übergabe weiter.** Das PRD sagt, die Session stoppe nach der Übergabe und committe lokal. Axel hat mit „Dauerfreigabe für den Branch“ gewählt, dass sie nach dem Einarbeiten pusht, und mit „Gleich im Anschluss“, dass die neunte Prüfung durch Codex in dieser Hauptsession startet.
- **Forge-Daemon.** Keine Abweichung. Das PRD lässt zu, dass Axel die Hauptsession ausdrücklich beauftragt.

### Offen nach diesem Abschnitt

- Die Freigabezeile für Schritt 3 trägt Axel selbst in den Plan ein. Schritt 3 beginnt in einer neuen Hauptsession.
- Die neunte Prüfung durch Codex und ihre Befunde.
- Die Liste zu den Lizenzen vor Schritt 5 und die Quelle von `humanizer`.
- Die 13 offenen Punkte für Schritt 4 in Abschnitt 13 der Coding-Ablage.

### Prüfung dieses Abschnitts

Ein unbeteiligter Prüfagent (Opus 5.5, nur lesend, hoher Denkaufwand laut Auftrag der Hauptsession) hat die Änderungen dieses Abschnitts gegengelesen: die neue Regel zum Abschluss je Commit gegen den übrigen Entwurf, die Änderung am PRD, die Wiedergabe von Axels Antworten in dieser Übergabe, in den Notizen, im Plan und in den Kennzeichnungen von Abschnitt 12 der Coding-Ablage, die Köpfe und die Abnahme, Verweise und Zählungen, Aussagen über Künftiges und die Sprachregel. Die Antworten selbst lagen ihm als Abschrift der Hauptsession vor.

Urteil: „tragen mit Korrekturen“, mit zwei wichtigen und sechs geringen Punkten. Eine Freigabezeile hat er im Diff nicht gefunden, und keine Datei behauptet, Codex finde nichts mehr.

| Nr. | Einstufung | Befund | Was daraus wurde |
| --- | --- | --- | --- |
| 1 | wichtig | Dritter Fall von Gleichstand: ein Commit an der Sperre vorbei, der mehrere Schritte abschließt. Für ihn hatte das Skript der Übergabe keine Regel | Regel in Abschnitt 3 und 12 der Coding-Ablage allgemein gefasst, als Ergänzung der Hauptsession gekennzeichnet |
| 2 | wichtig | Die Lesart zur PRD-Regel „Inventar erst nach Durchsicht pushen“ fehlte in der Übergabe | Unterabschnitt „Abweichungen vom PRD und Lesarten“ ergänzt |
| 3 | gering | Einige Stellen geben Künftiges als geschehen aus: Push, neunte Prüfung, Abnahme | Zeile zur neunten Prüfung berichtigt. Die Sätze zum Push im Plan bleiben und gelten mit dem Push, die Hauptsession liest ihn nach |
| 4 | gering | Die Prüfung vor dem Push deckt den neuen Commit nicht ab | Stand `3747025` genannt, gitleaks läuft vor dem Push über den neuen Commit |
| 5 | gering | „nur lesend“ stand im PRD als Teil von Axels Dauerfreigabe | Zeile in der Modelltabelle umgestellt. Der Eintrag unter „Änderungen nach Schritt 2b“ nennt „nur lesend“ nach der Nachprüfung als Lesart der Hauptsession |
| 6 | gering | Der Satz zu seinem Auftrag war zu eng | Satz oben erweitert |
| 7 | gering | Zwei Einträge in den Notizen nennen Zusätze, die nicht in der Abschrift stehen | Nicht geändert. Nach dem Vergleich der Hauptsession mit dem Protokoll der Sitzung stehen die Zusätze in der Beschreibung der Optionen, die Axel gewählt hat. Die Abschrift war an diesen Stellen gekürzt |
| 8 | gering | In der neuen Regel fehlte der Commit ohne Vorgänger | Satz in Abschnitt 9 ergänzt |

Nicht prüfen konnte er, ob die Abschrift Axels Antworten richtig wiedergibt. Die Hauptsession hat die Abschrift deshalb selbst mit dem Protokoll der Sitzung verglichen, also mit den Fragen und Optionen, wie Axel sie gesehen hat. Sie stimmt in der Sache überein und ist an einigen Stellen gekürzt. Die Frage zur Auffangregel nannte Axel auch den Fall, dass sich eine Prüfung nicht durchführen lässt. Die Frage zur Sicherung nannte Inventar, Dateiliste und Hash-Basis. Die Frage zum Push hatte keine empfohlene Option. Dieser Vergleich ist eine Eigenprüfung und keine unabhängige.

Ebenfalls nicht geprüft hat er: die Zahlen 302 und rund 760, den Lauf von gitleaks und die Gegenprobe, die Angaben zum Forge-Daemon, die nicht in der Abschrift stehen, und die Coding-Ablage außerhalb der Abschnitte 1, 3, 7, 9, 12 und 13.

### Nachprüfung der Korrekturen

Ein neu gestarteter Prüfagent (Opus 5.5, nur lesend) hat die Korrekturen zu den Befunden 1 bis 5 und 8, die Kennzeichnung zu Befund 7, den Satz zu den nicht gefolgten Empfehlungen, den neuen Unterabschnitt zu den Abweichungen, die Tabelle der Befunde und die zwei neuen Einträge in den Notizen nachgeprüft.

Urteil: „tragen mit Korrekturen“, mit acht geringen Punkten. Keiner blockiert, keiner ist wichtig. Bestätigt hat er: Die Regel zum Gleichstand ist lückenlos, das Skript kann immer entscheiden. Die Ergänzung widerspricht Axels Wahl nicht und ist als Ergänzung gekennzeichnet. Der Satz zum Commit ohne Vorgänger passt zu den Abschnitten 3 und 7. Die Lesart zum Inventar gibt das PRD richtig wieder. Keine Freigabezeile ist geschrieben oder geändert.

Seine acht Punkte:

1. Die Aufzählung, wann unter den Commits ein Gleichstand vorkommt, war zu eng. Sie nannte nicht den Commit ohne aktiven Modus und nicht den vorgespulten Zweig.
2. Gleichstand war als Eigenschaft eines Commits beschrieben und nicht als Gleichstand in der Reihenfolge.
3. Der Eintrag im PRD unter „Änderungen nach Schritt 2b“ nannte „nur lesend“ weiter ohne Kennzeichnung.
4. Der Satz zum Lauf von gitleaks gab einen künftigen Eintrag als vorhanden aus.
5. In den Notizen fehlte der Hinweis, dass die Begründung zu Befund 7 auf einer Eigenprüfung beruht.
6. Die Abweichung zur Sitzung nach der Übergabe nannte den Push nicht.
7. Der Satz zu seinem Auftrag war zu eng.
8. „Nach der Prüfung“ in Abschnitt 12 der Coding-Ablage war mehrdeutig.

Die Hauptsession hat zu allen acht Punkten seine Formulierungsvorschläge übernommen. Diese Stellen sind danach nicht erneut unabhängig geprüft: die zwei Sätze zum Gleichstand in Abschnitt 3 der Coding-Ablage und ihre Wiedergabe in Abschnitt 12, der Satz zur Lesart im PRD, in dieser Übergabe die Sätze zu gitleaks, zur Sitzung nach der Übergabe und zum Vergleich mit dem Protokoll, und der letzte Eintrag in den Notizen. Die Sätze zum Gleichstand liest Codex in der neunten Prüfung mit.

Nicht geprüft hat er: die Abschrift selbst, die Zahlen 302 und rund 760, die Läufe von gitleaks, die Gegenprobe, die Angaben zum Forge-Daemon, die Coding-Ablage außerhalb der Abschnitte 3, 7, 9, 12 und 13 und das PRD außerhalb von Abschnitt 14.

## 19. Neunte Prüfung durch Codex, Axels Entscheidungen dazu und die Lizenzrecherche

### Neunte Prüfung

Codex hat die Coding-Ablage am 11.12.2026 am Stand `bff045d` zum neunten Mal geprüft, nur lesend. Urteil: „Vor Schritt 4 zu klären“. Axels Abnahme von Schritt 2b bleibt bestehen, das sagt auch der Bericht. Die Hauptsession hat die Befunde Axel vorgelegt und vorher nichts geändert. Die vier blockierenden hat er einzeln entschieden.

| Nr. | Einstufung | Befund | Axels Wahl | Umsetzung in der Coding-Ablage |
| --- | --- | --- | --- | --- |
| 1 | blockierend | Es fehlt eine verbindliche Quelle für den Status eines Schritts, wenn Index und Arbeitsbaum verschiedene Fassungen des Plans zeigen | „Vorschlag annehmen“ | Neuer Absatz in Abschnitt 3: Der erste Sperrpunkt und die Übergabe lesen Plan und Notizen im Arbeitsbaum, der Sperrpunkt Commit liest den anstehenden Commit. Ein Abschluss ist vorläufig, bis er committet ist. Er hebt das Verbot des Vorspulens erst mit seinem Commit auf (Abschnitt 9) |
| 2 | blockierend | Die Sperren können den Neubeginn mit frischen Rot-Belegen nach einer Wiederöffnung nicht sicher nachweisen | „Beides annehmen“ | Neue Grundregel in Abschnitt 9: Ein Commit mit Code-Änderung öffnet keinen erledigten Schritt wieder, auch kein Merge-Commit. Neues Feld `reopen_commit` im Rot-Beleg, und die Bedingung Schritt in Abschnitt 7 verlangt es |
| 3 | blockierend | Bei einer Bestandsänderung ist der Contract für `Einrichtung` zugleich Pflicht und nicht anlegbar, und für `Refactoring` prüft ihn keine Sperre | „Vorschlag annehmen“ | Bei Contract `ja` verlangen beide Sperrpunkte den vollständigen Contract, bei jeder Art. Ohne Anforderung wird er über die Schrittnummer zugeordnet (Abschnitte 5 und 9) |
| 4 | blockierend | Eine Wiederöffnung in einem hereingemergten Zweig fehlt in der Liste der Übergabe | „Als offenen Weg führen“ | Neue Zeile in der Tabelle „Was sich technisch nicht erzwingen lässt“, sie hat jetzt 19 Zeilen. Verworfen ist der Vorschlag von Codex, die hereingeholten Commits zu durchsuchen |
| 5 | wichtig | Kennungen in tatsächlichen Testnamen nachweisen, nicht nur per Textsuche | ohne Rückfrage | Neuer Punkt in Abschnitt 13 |
| 6 | gering | Die Kurzfassung „Commit prüft mehr“ in Abschnitt 12 war weiter gefasst als die Detailregel | ohne Rückfrage | In Abschnitt 12 berichtigt. Angekündigt hatte die Hauptsession einen Punkt für die Liste, die Berichtigung war kleiner |

Von den sieben Befunden der achten Prüfung nennt Codex fünf geschlossen (1, 2, 3, 5, 7) und einen offen benannt (6). Den vierten nennt es nicht geschlossen: Für einen Abschluss, der nur im Index steht, fehlte die maßgebliche Fassung des Plans. Das deckt Befund 1 oben ab.

Bestätigt hat Codex die Zählungen am Stand `bff045d` und die drei Stellen zum letzten geprüften Schritt in den Abschnitten 3, 9 und 12. Diese Stellen waren nach der Nachprüfung in Abschnitt 18 nicht erneut unabhängig gelesen. Das ist damit nachgeholt.

### Festlegungen der Hauptsession über Axels Antworten hinaus

Axels Antworten nennen die Regel, aber nicht jede Einzelheit. Diese Einzelheiten hat die Hauptsession beim Einarbeiten festgelegt. Axel hat sie nicht einzeln entschieden.

- **Wie die jüngste Wiederöffnung bestimmt wird.** Auf der Linie der ersten Elternteile: vom jüngsten Commit, in dessen Plan der Schritt `in Arbeit` ist, zurück bis zum ersten Commit, in dessen Plan er es nicht ist. Fehlt der Elternteil, zählt der leere Stand. Der Feldname ist `reopen_commit`.
- **Wiederöffnung, die nicht committet ist.** Steht der Schritt im letzten Commit auf `erledigt` und nur im Arbeitsbaum auf `in Arbeit`, schreibt das Skript keinen Rot-Beleg, und der erste Sperrpunkt lehnt Code-Änderungen ab, bei jeder Art. Das ist eine Ausnahme von der Regel, dass der erste Sperrpunkt den Arbeitsbaum liest.
- **Merge-Commit.** Die neue Grundregel gilt auch für Merge-Commits, als Vorgänger zählt der erste Elternteil. Axels Wahl nennt keine Ausnahme. Der erste Entwurf nahm Merge-Commits aus, das hat der Prüfagent beanstandet. Nicht ausgearbeitet ist, wie ein Zweig hereinkommt, in dem ein hier erledigter Schritt noch `in Arbeit` ist. Naheliegend ist, ihn dort zuerst abzuschließen. Dann gilt der offene Weg aus der Tabelle.
- **Contract ohne Anforderung.** Die Zuordnung über die Schrittnummer gilt für jeden Schritt ohne Anforderung, also auch für ein Refactoring ohne Kennung. Axel hat sie für den Einrichtungsschritt gewählt. Der Kopf trägt dann die Zeile „Schritt“, englisch `Step`, und der Dateiname beginnt mit der Schrittnummer.
- **Was vollständig heißt.** Zu jeder Kennung des Schritts gibt es einen Contract, der sie nennt und dessen vier Abschnitte vorhanden und nicht leer sind. Ohne Anforderung gibt es einen solchen Contract mit der Schrittnummer.
- **Vorspulen.** Das Verbot gilt, solange der Schritt im letzten Commit oder im Arbeitsbaum `in Arbeit` ist. Ein Abschluss hebt es erst mit seinem Commit auf.
- **Was der Arbeitsbaum umfasst.** Der erste Sperrpunkt und die Übergabe lesen dort Plan und Notizen ganz, also auch die übrigen Spalten der Schritte, die Tabelle Anforderungen und die Basis. Der Befund von Codex betraf den Status der Schritte.
- **Ausnahmen von der Fassung im Arbeitsbaum.** Modus-Zeile, Testbefehle und Konfiguration folgen weiter den Abschnitten 1, 7 und 10. Bei einer nicht committeten Wiederöffnung liest der erste Sperrpunkt den letzten Commit.
- **Rot-Beleg in der Übergabe.** Die Übergabe vermerkt je Kennung, ob ein Rot-Beleg vorliegt, dessen Feld `reopen_commit` zur jüngsten Wiederöffnung passt. Ohne Wiederöffnung muss das Feld leer sein.
- **Offener Punkt entfällt.** Der Punkt in Abschnitt 13 zur Unterscheidung des früheren vom neuen Rot-Beleg ist durch das neue Feld erledigt und gestrichen.

### Zählungen nach dem Einarbeiten

Die Tabelle „Was sich technisch nicht erzwingen lässt“ hat 19 Zeilen. Das Review hat weiter sechs zusätzliche Prüfpunkte. Abschnitt 13 nennt weiter 13 offene Punkte: Einer ist entfallen, einer ist dazugekommen.

Verlauf der neun Prüfungen nach blockierenden, wichtigen und geringen Befunden: 3, 5, 2. Dann 3, 4, 1. Dann 3, 5, 3. Dann 3, 3, 1. Dann 3, 2, 1. Dann 3, 2, 1. Dann 3, 3, 1. Dann 4, 2, 1. Dann 4, 1, 1.

### Wie es mit Codex weitergeht

Axel hat „Noch eine Runde, dann Schluss“ gewählt. Codex prüft den neuen Stand in dieser Hauptsession ein zehntes Mal, die Befunde gehen an Axel. Danach gibt es vor Schritt 4 keine weitere Runde. Was dann offen ist, kommt auf die Liste für Schritt 4.

### Lizenzrecherche

Die Hauptsession hat Herkunft und Lizenz von `humanizer`, den zwölf Video-Skills und `excalidraw-diagram` nur lesend über die öffentliche GitHub-API geklärt und über Prüfsummen verglichen. Das ist keine Rechtsberatung.

| Gegenstand | Quelle und Stand | Lizenz | Axels Wahl | Was getan ist |
| --- | --- | --- | --- | --- |
| `humanizer` | `blader/humanizer`. Die installierte Fassung 2.8.2 ist bytegleich mit der `SKILL.md` am Commit `1b48564898e999219882660237fde01bf4843a0f` vom 29.06.2026 | MIT. Urheberzeile und Erlaubnistext gehen in jeder Kopie mit | „Bestätigt, neuer Stand 4.0.0“ | Quelle in der Zielstruktur eingetragen. Grundlage für den Kern wird der heutige Stand der Quelle. Er wird vor der Aufnahme neu gelesen und geprüft |
| Zwölf Video-Skills | `heygen-com/hyperframes`. Jeder Ordner in `aios-privat` hat den Git-Baum-Hash aus der Herkunftsdatei, und jedes Baum-Objekt gibt es im öffentlichen Repo | Apache-2.0 seit dem 01.04.2026. Eine Kopie der Lizenz muss mitgehen | „LICENSE beilegen“ | Die `LICENSE` der Quelle liegt unverändert in `aios-privat` unter `skills/LICENSE-hyperframes`, Commit `6c4d009`, gepusht auf `umbau/verteilung` |
| `excalidraw-diagram` | `coleam00/excalidraw-diagram-skill`. Sieben der neun Dateien sind gleich, zwei sind lokal in je einer Zeile geändert | Keine. Ohne Lizenz ist kein Recht zum Kopieren, Ändern oder Weitergeben eingeräumt | „Vorerst so lassen“ | Nichts geändert. Der Skill gilt als ungeklärt, entschieden wird in Schritt 5. Solange die Lizenz ungeklärt ist, installiert der neue Installer ihn nicht |

Fremdmaterial in zwei Ordnern der Video-Skills: `hyperframes-creative` bringt drei Lizenztexte der SIL Open Font License 1.1 zu sechs Schriften mit. `media-use` bringt 19 Tondateien mit, die laut der beiliegenden `CREDITS.md` unter der Pixabay Content License stehen. Deren Bedingungen sind nicht gelesen. Ob sie die Weitergabe der einzelnen Dateien decken, ist vor jeder Weitergabe von `aios-privat` an andere zu klären. Der Punkt steht in den Notizen von `aios-privat`.

Abweichung von der Ankündigung: Der Verweis auf die Lizenzdatei steht im README und in den Notizen von `aios-privat` und nicht in `skills/HERKUNFT-video-skills.json`. Diese Datei ist unverändert aus der Quelle übernommen, und ihre Prüfsumme ist festgehalten.

Ein unbeteiligter Prüfagent (Opus 5.5) hat die Angaben vor Axels Entscheidung über die API und die lokalen Prüfsummen nachgeprüft. Urteil: „trägt mit Korrekturen“. Quelle, Commit, Prüfsummen und Lizenz hat er bei allen drei Gruppen bestätigt. Ein wichtiger Befund: Der Entwurf sagte, in den zwölf Ordnern liege keine Lizenzdatei. Das war falsch, die Suche der Hauptsession hatte die Lizenztexte der Schriften und die `CREDITS.md` übersehen. Dazu kamen sechs geringe Punkte. Alle sind nach seinen Vorschlägen eingearbeitet und danach nicht erneut geprüft. Er hat zwei Abweichungen von seinen Grenzen selbst gemeldet: eine kurz angelegte und wieder gelöschte temporäre Datei mit lokalen Dateipfaden unter `/tmp` und drei zusätzliche lesende Befehle in `aios-privat`.

Nicht geprüft sind der Wortlaut der Pixabay Content License, Fremdlizenzen der Quelle außerhalb der zwölf Ordner und ob die heutige Fassung von `humanizer` inhaltlich in den Kern passt.

### Prüfung dieses Abschnitts

Ein neu gestarteter, unbeteiligter Prüfagent (Opus 5.5, nur lesend) hat die Änderungen an der Coding-Ablage nach der neunten Prüfung und diesen Abschnitt gegengelesen: die Umsetzung der vier Entscheidungen gegen Axels Antworten und gegen den übrigen Entwurf, die Festlegungen der Hauptsession, die Zählungen und die Wiedergabe in Notizen und Plan. Axels Antworten lagen ihm als Abschrift der Hauptsession vor.

Ergebnis: „tragen mit Korrekturen“, mit zwei blockierenden, drei wichtigen und fünf geringen Befunden. Bestätigt hat er die durchgespielten Abläufe an den Sperrpunkten, die Zuordnung des Contracts, die Zählungen (19 Zeilen, 13 offene Punkte, sechs Prüfpunkte), die Verweise und die Wiedergabe von Axels acht Antworten bis auf eine Stelle.

Blockierend waren zwei Stellen. Die Suche nach der jüngsten Wiederöffnung versagte bei einem erledigten Schritt, und der Vermerk der Übergabe hing daran. Abschnitt 12 schrieb Axel die Zuordnung über die Schrittnummer für jeden Schritt ohne Anforderung zu, gewählt hat er sie für den Einrichtungsschritt.

Wichtig waren drei Stellen. Die neue Sperre nahm Merge-Commits aus, das steht weder in Axels Wahl noch im Vorschlag von Codex. Die maßgebliche Fassung war nur für Status und Entscheidungen geregelt. Zwei Sätze zum Vorspulen widersprachen sich.

Gering waren fünf Stellen: die unvollständige Liste der Festlegungen oben, ein fehlender Satz in der neuen Zeile der Tabelle und drei Formulierungen zu `humanizer` und `excalidraw-diagram`.

Alle zehn sind eingearbeitet, bis auf zwei Stellen nach seinem Wortlaut. Der Vermerk der Übergabe in Abschnitt 7 der Coding-Ablage trägt eine eigene Formulierung der Hauptsession, die das Feld `reopen_commit` auch bei einem nicht erneut begonnenen Schritt prüft. Bei der Merge-Ausnahme schlug er vor, die Worte zu streichen. Die Hauptsession hat zusätzlich ausgeschrieben, dass die Regel für Merge-Commits gilt und der erste Elternteil als Vorgänger zählt, und die zwei Stellen zum Merge-Commit in Abschnitt 9 daran angepasst.

Diese Korrekturen sind nicht erneut unabhängig geprüft. Das betrifft vor allem die Suche nach der jüngsten Wiederöffnung, die Regel für Merge-Commits, die erweiterte Fassung im Arbeitsbaum und die Liste der Festlegungen. Die Nachprüfung übernimmt die zehnte Prüfung durch Codex, die den ganzen Stand liest. Axels Antworten hat der Prüfagent gegen die Abschrift der Hauptsession gelesen, nicht gegen das Protokoll.

## 20. Zehnte und letzte Prüfung durch Codex und Axels Entscheidungen dazu

### Zehnte Prüfung

Codex hat die Coding-Ablage am 11.12.2026 am Stand `0a76948` zum zehnten Mal geprüft, nur lesend. Urteil: „Vor Schritt 4 zu klären“. Axels Abnahme von Schritt 2b bleibt bestehen, das sagt auch der Bericht. Die Prüfung war zugleich die Nachprüfung der Korrekturen, die Abschnitt 19 unter „Prüfung dieses Abschnitts“ als nicht erneut geprüft nennt.

Von den sechs Befunden der neunten Prüfung nennt Codex drei geschlossen (1, 3, 6) und zwei offen benannt (4, 5). Den zweiten nennt es nicht geschlossen, siehe B1.

| Nr. | Einstufung | Befund | Laut Codex betrifft er eine Entscheidung von Axel | Was daraus wird |
| --- | --- | --- | --- | --- |
| B1 | blockierend | Wird ein erledigter Schritt erst auf `entfällt` oder `offen` und dann auf `in Arbeit` gesetzt, greift die Sperre gegen die Wiederöffnung mit Code nicht, und ein früherer Rot-Beleg kann wieder zählen | ja | Axels Wahl „Als Vorgabe für Schritt 4“. Vorgabe in Abschnitt 13 der Coding-Ablage |
| B2 | blockierend | Der Vermerk der Übergabe zum Rot-Beleg kann bei einer Wiederöffnung, die nicht committet ist, einen alten Beleg als passend lesen | ja | Korrektur in Abschnitt 13, ohne Frage an Axel. Die Stelle ist eine Formulierung der Hauptsession aus den Korrekturen nach Abschnitt 19 |
| B3 | blockierend | Ein Commit ohne Code kann einen wartenden Schritt auf `in Arbeit` setzen | ja | Axels Wahl „Als Vorgabe für Schritt 4“. Vorgabe in Abschnitt 13 |
| B4 | blockierend | Die Contract-Prüfung hat bei einem Einrichtungsschritt ohne Änderung einer Code-Datei keinen Prüfpunkt | ja | Axels Wahl „Als Vorgabe für Schritt 4“. Vorgabe in Abschnitt 13 |
| W1 | wichtig | Der Ablauf für einen Zweig, in dem ein auf der Ziellinie erledigter Schritt noch `in Arbeit` ist, ist gangbar, aber nicht beschrieben | nein | Korrektur in Abschnitt 13. Die Lücke hatte Abschnitt 19 selbst genannt |
| W2 | wichtig | Die Zeile zum Seitenzweig in der Tabelle der Wege verspricht einen Vermerk zum fehlenden Rot-Beleg, den die Übergabe nicht immer meldet | nein | Korrektur in Abschnitt 13. Der Satz stammt aus den Korrekturen nach Abschnitt 19 |
| G1 | gering | Die Liste der Festlegungen in Abschnitt 19 ist unvollständig | nein | Unten ergänzt |
| G2 | gering | Abschnitt 12 der Coding-Ablage kürzt drei Detailregeln zu stark | nein | Korrektur in Abschnitt 13 |

### Axels Entscheidungen

Die Hauptsession hat Axel die acht Befunde als Übersicht gezeigt. Ihr Wortlaut steht in der Abschrift der Hauptsession, die nicht im Repo liegt. Dem ersten Prüfagenten lag die Übersicht nicht vor, dem zweiten lag sie vor. Zu B1, B3 und B4 hat sie je drei Optionen vorgelegt: „Als Vorgabe für Schritt 4“, „Als offenen Weg führen“ und „In Schritt 4 entscheiden“. Die Antworten kamen nicht als Ergebnis des Abfragewerkzeugs, sondern als Nachricht von Axel mit dem Wortlaut der drei Fragen und je der gewählten Option. Bei allen drei hat er „Als Vorgabe für Schritt 4“ gewählt. Die Beschreibung dieser Option lautete bei B1: „Der Vorschlag gilt als entschieden und steht als Vorgabe auf der Liste. Der Regeltext bleibt bis Schritt 4 so, wie Codex ihn geprüft hat. Schritt 4 arbeitet die Regel ein und belegt sie mit Prüffällen.“

Die Fragen gaben die Vorschläge von Codex verkürzt wieder. Bei B1 fehlten die fehlende Planzeile, die Wiederherstellung von `erledigt` vor der Wiederöffnung und der Code-Commit zum erneuten Abschluss. Bei B4 fehlten die Angaben Arbeitsbaum und Index und der Satz zu den Pfadklassen. Die gewählte Option nennt den Vorschlag als entschieden, der volle Wortlaut steht in Abschnitt 13 der Coding-Ablage. Diese Einzelheiten hat Axel damit nicht einzeln gesehen.

B2 hat die Hauptsession nicht als Frage vorgelegt, obwohl Codex den Befund mit „betrifft eine Entscheidung von Axel“ kennzeichnet. Die ersten drei Sätze der Korrektur folgen aus der Bedingung Schritt in Abschnitt 7 der Coding-Ablage. Der letzte Satz folgt erst zusammen mit der Vorgabe zu B1, die Axel entschieden hat. Axels Entscheidung bleibt bestehen. In der Übersicht stand, dass B2, W1, W2, G1 und G2 ohne Rückfrage als Korrekturen eingetragen werden. Axel hat dem nicht widersprochen. Eine ausdrückliche Zustimmung dazu gibt es nicht.

### Was geändert ist

Der Wortlaut der Abschnitte 1 bis 12 der Coding-Ablage ist seit dem Stand `0a76948` unverändert. Geändert sind ihr Kopf und Abschnitt 13. Dort stehen unter den 13 offenen Punkten jetzt sieben Punkte aus der zehnten Prüfung: drei Vorgaben und vier Korrekturen, je mit dem Vorschlag von Codex im Wortlaut. Im letzten der 13 Punkte ist ein Halbsatz zu den Merge-Fällen ergänzt. Dazu kommen der Kopf der Zielstruktur, die Notizen und der Plan.

Bekannte Folge: Bis Schritt 4 die sieben Punkte einarbeitet, weichen einzelne Stellen der Abschnitte 3, 5, 7, 8, 9 und 12 der Coding-Ablage von ihnen ab oder lassen den Fall offen. Wer in Schritt 4 baut, liest Abschnitt 13 zuerst. Die Vorschläge von Codex sind von keinem weiteren Prüfer inhaltlich geprüft.

### Ergänzung der Festlegungen aus Abschnitt 19

Die Liste in Abschnitt 19 nennt vier Einzelheiten nicht, die die Coding-Ablage über Axels Antworten hinaus regelt. Nach dem Wortlaut von Codex, mit einem Verweis der Hauptsession im letzten Punkt:

- **Endpunkt der Suche.** Die Suche liefert den Beginn der gefundenen Arbeitsphase als Wiederöffnung, wenn dessen erster Elternteil den Schritt als `erledigt` führt. Sonst liefert sie keine.
- **Vorläufiger Abschluss.** Ein Abschluss im Arbeitsbaum ist vorläufig, wenn der letzte Commit den Schritt noch nicht als `erledigt` führt.
- **Zuordnung des Contracts.** Der Contract wird nur mit im Plan vorhandenen Kennungen oder Schrittnummern zugeordnet.
- **Anzeige beim Seitenzweig.** Die Anzeige bei einem Seitenzweig folgt der in Abschnitt 7 festgelegten Auswertung des übernommenen Belegs. Der Satz dazu in der Tabelle der Wege ist zu weit gefasst, siehe W2.

### Nachprüfung der Korrekturen aus Abschnitt 19

Ohne Befund durchgespielt hat Codex: die maßgebliche Fassung beim Schreiben und beim Code-Commit (zum Commit ohne Code siehe B3) und das Vorspulen bei verschiedenen Planständen, die reguläre Wiederöffnung mit der neuen Suche (auch beim nie wieder geöffneten Schritt, beim ersten Commit des Repos mit einem Schritt `in Arbeit` und bei zwei Wiederöffnungen), die drei Stellen zur Wiederöffnung mit Code samt Merge-Commit und die Zuordnung der Contracts in beiden Sprachen. Bestätigt hat es die Zählungen: 19 Wege, sechs Prüfpunkte, 13 offene Punkte.

Beanstandet hat es drei der Korrekturen: den Vermerk der Übergabe (B2), den Satz in der Tabelle der Wege (W2) und die Liste der Festlegungen (G1). Dazu trägt die neue Suche bei einem Zwischenstatus nicht (B1). Ohne Befund angemerkt hat es: Ein Schritt, der nur im Index `in Arbeit` ist, löst das Verbot des Vorspulens nach dem Wortlaut nicht aus.

### Verlauf und Ausblick

Verlauf der zehn Prüfungen nach blockierenden, wichtigen und geringen Befunden: 3, 5, 2. Dann 3, 4, 1. Dann 3, 5, 3. Dann 3, 3, 1. Dann 3, 2, 1. Dann 3, 2, 1. Dann 3, 3, 1. Dann 4, 2, 1. Dann 4, 1, 1. Dann 4, 2, 2.

Die meisten weiteren Unstimmigkeiten erwartet Codex in den Abschnitten 3, 7 und 9 der Coding-Ablage: wenn Arbeitsbaum und Index verschiedene Status zeigen und zugleich Rot-Belege aus der Historie gelten, und bei Merge-Fällen, in denen der erste Elternteil und der Elternteil auf der Linie zur Basis auseinanderfallen. Der Punkt zu Prüffällen in Abschnitt 13 nennt beides.

Nach Axels Entscheidung vom 11.12.2026 („Noch eine Runde, dann Schluss“) gibt es vor Schritt 4 keine weitere Prüfrunde durch Codex.

### Nicht geprüft

Codex hat die Abläufe am Text geprüft. Hooks, Skripte und Testsuite hat es nicht ausgeführt. Axels Antworten hat es an den Einträgen im Repo geprüft, nicht am Protokoll des Dialogs. Die Lizenzrecherche und der Zustand des Daemons waren nicht Gegenstand.

### Prüfung dieses Abschnitts

Ein neu gestarteter, unbeteiligter Prüfagent (Opus 5.5, nur lesend) hat geprüft, ob Abschnitt 13 der Coding-Ablage und dieser Abschnitt den Bericht von Codex und Axels drei Antworten richtig wiedergeben, ob der Wortlaut der Abschnitte 1 bis 12 unverändert ist und ob Zählungen, Notizen und Plan dazu passen. Der Bericht von Codex lag ihm im Wortlaut vor, Axels Antworten als Abschrift der Hauptsession aus dem Protokoll. Die Übersicht der Hauptsession an Axel lag ihm nicht vor.

Ergebnis: „Trägt mit Korrekturen“, ohne blockierenden Befund, mit zwei wichtigen und elf geringen. Bestätigt hat er: Die sieben Zitate in Abschnitt 13 stimmen mit dem Bericht überein, bei zweien sind nur die inneren Anführungszeichen einfach gesetzt. Einordnung, Tabelle, Stand der neunten Prüfung, Verlauf und Zählungen stimmen. Der Wortlaut der Abschnitte 1 bis 12 der Coding-Ablage ist unverändert. Keine Freigabezeile ist berührt.

Wichtig waren zwei Stellen. Die Fragen an Axel gaben die Vorschläge zu B1 und B4 verkürzt wieder, Abschnitt 13 schrieb ihm aber den vollen Wortlaut zu. Das steht jetzt offen oben und in Abschnitt 13. Dazu war die Übersicht an Axel in den Unterlagen nicht belegt. Sie steht jetzt in der Abschrift.

Die elf geringen betrafen die Genauigkeit der Wiedergabe: eine fehlende Bedingung bei B1, die Zusage aus Abschnitt 5 bei B4, das zu weite Wort „widersprechen“, die mehrdeutige Wendung „auf der eigenen Linie“, die Köpfe, die alle acht Befunde in Abschnitt 13 verorteten, die Begründung zu B2 und einzelne Formulierungen in diesem Abschnitt, im Plan und in den Notizen. Alle sind eingearbeitet, bis auf einen nach seinen Vorschlägen. Die Notiz zu B1 gibt weiter die Frage wieder und nennt danach, was der volle Wortlaut von Codex zusätzlich enthält. Nebenbei hat er den überholten Absatz im Kopf dieser Übergabe genannt, dort steht jetzt ein Nachtrag.

Nicht geprüft hat er die Regeln der Coding-Ablage selbst und den Inhalt der Vorschläge von Codex. Das war nicht sein Auftrag.

### Nachprüfung der Korrekturen

Ein weiterer neu gestarteter Prüfagent (Opus 5.5, nur lesend) hat die Korrekturen aus dieser Prüfung nachgelesen, mit der ergänzten Abschrift.

Ergebnis: „Trägt mit Korrekturen“. Alle dreizehn Befunde nennt er behoben, Rückschritte hat er nicht gefunden. Die Zitate in Abschnitt 13 sind weiter wörtlich, der Wortlaut der Abschnitte 1 bis 12 der Coding-Ablage ist unverändert, und die Übersicht in der Abschrift trägt die zwei Aussagen dazu oben. Die Frage zu B3 gab den Vorschlag von Codex vollständig wieder.

Bei B4 nennt die Aufzählung oben zwei Verkürzungen nicht. In der Frage fehlte das Wort „vollständigen“. Und sie sprach nur vom Einrichtungsschritt, während der Vorschlag jeden Schritt mit Contract `ja` meint, der keine Datei der Klasse Code ändert. Der Prüfagent hält dafür keine Korrektur für nötig, weil die Beschreibung der gewählten Option von Schritten ohne Code-Datei spricht.

Zwei geringe neue Punkte und ein Hinweis sind nach seinem Wortlaut eingearbeitet und danach nicht erneut geprüft: der Satz zu den elf geringen Befunden, die Angabe, dass die Abschrift nicht im Repo liegt, und ein Satz in den Notizen. Dieser Absatz und der davor sind ebenfalls nicht geprüft.

Nicht geprüft hat er, ob die Abschrift das Sitzungsprotokoll richtig wiedergibt. Die Hauptsession hat sie per Skript aus dem Protokoll erzeugt und selbst gegengelesen.
