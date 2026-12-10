# Schritt 2: Auswahl des allgemeinen Bestands

Stand: 10.12.2026. Grundlage ist [docs/PRD.md](../../docs/PRD.md), Abschnitt 12 (Schritt 2) und Abschnitt 14 („Abnahme von Schritt 2 ergänzt“, „Repos für Klasse B und Klasse C“). Geprüft wurde der Stand `c94f98b` des Branches `umbau/aios-coding`. Die Abschnitte 1 bis 6 zeigen den Stand des ersten Commits von Schritt 2. Was sich danach durch Axels Antworten geändert hat, steht in Abschnitt 7.

Diese Datei fasst zusammen. Die Einzelheiten stehen in den Beilagen:

| Beilage | Inhalt |
| --- | --- |
| [schritt-2-auswahl.tsv](schritt-2-auswahl.tsv) | eine Zeile je getrackter Datei des Kern-Repos (374) mit Bereich, Urteil, Entscheidung und Quelle des Urteils |
| [schritt-2/kern-de.md](schritt-2/kern-de.md) | Klasse-A-Prüfung der 62 Dateien unter `de/` |
| [schritt-2/kern-en.md](schritt-2/kern-en.md) | Klasse-A-Prüfung der 62 Dateien unter `en/` |
| [schritt-2/paritaet.md](schritt-2/paritaet.md) | Vergleich des fachlichen Umfangs von Deutsch und Englisch, 62 Paare |
| [schritt-2/kern-code-doku.md](schritt-2/kern-code-doku.md) | Klasse-A-Prüfung von Installer, Tests und Wurzeldateien, Einordnung der Dokumentation, 74 Folgestellen |
| [schritt-2/pr-review-abgleich.md](schritt-2/pr-review-abgleich.md) | Abgleich von `external-pr-review` mit `pr-review` |
| [schritt-2/kandidaten.md](schritt-2/kandidaten.md) | die zwei Kandidaten aus dem alten AIOS und `humanizer` |
| [verteilung_schritt2.py](verteilung_schritt2.py) | Skript, das die Verteilung auf B und C ausgeführt hat und sie nachprüft |

Die sechs Berichte unter `schritt-2/` stammen von sechs unabhängigen Opus-Prüfagenten. Die Hauptsession hat sie nicht umgeschrieben. In `kern-en.md` ist nur ein Pfad mit Nutzernamen gekürzt.

## 1. Ergebnis je Abnahmepunkt

| Abnahmepunkt aus dem PRD | Ergebnis | Beleg |
| --- | --- | --- |
| Jede Datei als A geprüft | erfüllt mit drei Einschränkungen, siehe Abschnitt 2 | Auswahlliste, drei Berichte |
| Deutsch und Englisch gleicher Umfang | erfüllt. 60 von 62 Paaren sind deckungsgleich, eine Abweichung ist gewollt, ein Paar ist nicht geöffnet | `paritaet.md` |
| Steuerweg, Knowledge-MCP und Secrets-Datei nicht im Bestand | erfüllt. Unter `de/`, `en/`, `scripts/` und `tests/` liegt nichts davon | `kern-de.md`, `kern-en.md`, `kern-code-doku.md` |
| Inhalt des Erweiterungsrepos auf B und C verteilt | erfüllt, lokal committet und nicht gepusht | Abschnitt 5 |
| Die vier Zeiterfassungs-Skills aus dem Kern entfernt | erfüllt | Abschnitt 3 |
| Tests und Dokumente, die 21 Skills zählen, angepasst | erfüllt für Tests und für Dokumente zum aktuellen Stand. Datierte Belege sind nicht angepasst | Abschnitt 3 |

## 2. Klasse-A-Prüfung des Kerns

Zum allgemeinen Bestand zählen hier das Paket (`de/`, `en/`), der Installer (`scripts/`, `install.sh`) und die Tests. Die übrigen Dateien des Repos sind Dokumentation, Verlauf und Prüfbelege.

| Bereich | Dateien | A sauber | A mit Stelle | nicht A | offen |
| --- | --- | --- | --- | --- | --- |
| Paket `de/` und `en/` | 124 | 104 | 10 | 8 | 2 |
| Installer | 21 | 19 | 2 | 0 | 0 |
| Tests | 18 | 15 | 3 | 0 | 0 |
| Wurzeldateien, `tasks/`, `inventar/` | 12 | 1 | 7 | 4 | 0 |

„A mit Stelle“ heißt: Die Datei ist allgemein, enthält aber einzelne Stellen mit Firmen- oder Personenbezug. Die acht Dateien „nicht A“ im Paket sind die vier Zeiterfassungs-Skills. Sie sind entfernt. Offen sind die zwei Vorlagen `.env.example`.

### Stellen im Paket, die ab Schritt 3 zu neutralisieren sind

Jede Stelle gibt es in beiden Sprachen an derselben Zeile.

| Datei deutsch | Datei englisch | Zeile | Art |
| --- | --- | --- | --- |
| `de/referenzen/externes-schreiben.md` | `en/references/external-writes.md` | 24 | eigene Grenzregel für Planhat als Zielsystem |
| `de/referenzen/verbindungen.md` | `en/references/connections.md` | 3, 16, 20 | Firmenname des Arbeitgebers, Planhat als Verbindung, Blockbrain mit Atrio als Verbindung |
| `de/skills/pr-review/SKILL.md` | `en/skills/pr-review/SKILL.md` | 8 | Botticelli, zwei firmeninterne Review-Skills mit lokalem Pfad, Name eines weiteren internen Projekts |
| `de/skills/pr-review/references/prueffaelle.md` | `en/skills/pr-review/references/test-cases.md` | 8 | Prüffall 2 ist ein Firmenfall |
| `de/werkzeuge/unterlagen/render.py` | `en/tools/materials/render.py` | 258 | Firmenname als Standardwert der Farbpalette |

Schritt 2 schreibt keine Inhalte um. Diese Stellen bleiben deshalb stehen und gehen als Liste in Schritt 3.

### Stellen in Installer und Tests

| Datei | Zeile | Art |
| --- | --- | --- |
| `scripts/setup_profile.py` | 150, 151, 153, 195, 196 | fragt einen Blockbrain-Schlüssel ab und schreibt ihn in die `.env` |
| `scripts/check_local_installation.py` | 36 | Firmenname im Namen einer Variablen, der Wert ist ein Platzhalter |
| `tests/test_setup_profile.py` | 27, 56, 57, 122 | Kurzname und Rolle des Nutzers als Testwerte, Firmenname in einem Schlüsselnamen |
| `tests/test_profile_transfer.py` | 18, 96, 109, 225, 233 | Kurzname des Nutzers als Testwert |
| `tests/test_build_package.py` | 188 | Firmenname in einer synthetischen Vorlage |

Einen echten Key oder ein Token hat kein Prüfagent gefunden. gitleaks 8.30.1 meldet für den aktuellen Stand des Kern-Repos keinen Treffer.

### Drei Einschränkungen

1. **Zwei Vorlagen nicht geöffnet.** `de/konfiguration/.env.example` (311 Bytes) und `en/configuration/.env.example` (285 Bytes) tragen einen Namen, der unter die Regel für Zugangsdaten fällt. Erfasst sind nur Pfad, Größe, Änderungszeit, Rechte und Zeilenzahl (je 5). Eine Wortzählung findet den Firmennamen des Arbeitgebers in jeder der zwei Dateien zweimal. Ein inhaltliches Urteil fehlt. Die Beilage `kern-de.md` führt die deutsche Vorlage noch als „A sauber (vorläufig)“ und zählt sie bei den sauberen Dateien mit. Die Auswahlliste führt beide Vorlagen einheitlich als offen.
2. **Vier Wurzeldateien sind nicht A.** `README.de.md` enthält ab Zeile 62 ein persönliches Entscheidungsprotokoll mit Firmenbezügen. `inventar/uebersicht.md`, `inventar/claude-code.md` und `inventar/codex.md` sind eine persönliche Bestandsaufnahme der lokalen Installation. Was mit ihnen geschieht, entscheidet Axel.
3. **Prüfbelege und Bilder nicht einzeln geprüft.** Die 160 Dateien unter `pruefungen/`, die drei Planungsdateien und die sieben PNG-Bilder unter `docs/` sind nicht einzeln auf Klasse A geprüft. Die Suche nach Keys aus Schritt 1 (Inventar, Abschnitt 13) deckt sie ab. Die zwei neu erzeugten Übersichtsbilder hat die Hauptsession angesehen.

### Dokumentation

| Einordnung | Dateien |
| --- | --- |
| beschreibt den aktuellen Stand | 18, darunter zwei mit datiertem Nachweisabschnitt und zwei erzeugte Zeichnungen |
| datierter Beleg oder Verlauf | 11 |
| Bild, nicht geprüft | 7 |

Auch Dokumente zum aktuellen Stand nennen an einigen Stellen den Blockbrain-Schlüssel der Einrichtung. Die Stellen stehen in `kern-code-doku.md`, Teil 2.

## 3. Was im Kern geändert ist

| Änderung | Dateien |
| --- | --- |
| Vier Skills entfernt | `de/skills/zeiterfassung-vorbereiten`, `de/skills/planhat-zeiterfassung`, `en/skills/prepare-time-entries`, `en/skills/planhat-time-tracking`, zusammen 8 Dateien |
| Zählstellen in Tests von 21 auf 19 | `tests/test_english_package.py`, `tests/test_update_compatibility.py` (zwei Stellen) |
| Neue Prüfung im Update-Test | `tests/test_update_compatibility.py`: Nach dem Update vom alten Paket sind die zwei deutschen Zeiterfassungs-Skills und ihre Links in beiden Clients entfernt |
| Zahl der Skills in Dokumenten | `README.md` (drei Stellen), `README.de.md` (zwei Stellen, zwei Tabellenzeilen entfernt, ein Hinweis ergänzt), `docs/praesentation/README.md` |
| Namenstabelle | `docs/bestand/englische-fassung.md`: zwei Zeilen entfernt, ein Hinweis ergänzt |
| Übersichtszeichnung | `docs/praesentation/build_diagram.py`, daraus neu erzeugt beide `.excalidraw`-Dateien und beide PNG-Bilder |

Je Sprache bleiben 19 Skills und 58 Dateien. Die Testsuite läuft mit 179 Tests fehlerfrei. Vor dem Entfernen lief sie ebenfalls mit 179 Tests fehlerfrei. Das belegt nur ein Protokoll der Hauptsession vom 10.12.2026, kein Lauf eines Prüfagenten. Direkt nach dem Entfernen schlugen drei der 179 Tests fehl, weil sie fest 21 Skills erwarteten.

Nicht angepasst sind datierte Belege, die einen früheren Stand festhalten: die früheren Architekturbilder (Stand 21.10.2026), `docs/bestand/english-full-test.md`, `docs/bestand/english-pilot.md`, `docs/bestand/installationsprobe.md`, das Entscheidungsprotokoll in `README.de.md`, `tasks/notes.md`, `uebernahmeliste.md` und `inventar/claude-code.md`. Das sind 31 der 74 Folgestellen. Das ist eine Annahme der Hauptsession, die Axel bestätigen oder ändern kann.

Von den 43 Folgestellen zum aktuellen Stand sind 35 angepasst. Acht bleiben stehen:

- Vier sind Stellen mit Firmenbezug im Paket und gehen in Schritt 3: Planhat in `externes-schreiben.md` Zeile 24 und in `verbindungen.md` Zeile 16, je in beiden Sprachen (Nr. 11 bis 14).
- Zwei stehen in `paketumfang-und-umsetzung.md`. Die Datei zählt keine Skills, nennt aber Zeiterfassung und Planhat als Teil des geplanten Umfangs (Zeilen 77 und 92, Nr. 18 und 19).
- Eine ist der Linktext „Unterlagen-/Zeiterfassungsreview“ in `README.de.md` Zeile 56 (Nr. 7). Der Link zeigt auf einen datierten Prüfbericht, der die Zeiterfassung tatsächlich behandelt.
- Eine ist Planhat in der Liste der Eigennamen in `docs/bestand/englische-fassung.md` Zeile 168 (Nr. 17). Die Liste gilt weiter für die Stellen, die bis Schritt 3 im Paket bleiben.

Die Nummern stammen aus `schritt-2/kern-code-doku.md`, Teil 3.

## 4. Kandidaten für den Kern

| Kandidat | Ergebnis der Prüfung | Status |
| --- | --- | --- |
| `humanizer` | frei von persönlichen und firmeninternen Angaben, englisch, Version 2.8.2, 622 Zeilen, Lizenz laut Kopf MIT ohne Inhaber. Beide installierten Fassungen sind bytegleich | ausgewählt, wie von Axel entschieden. Aufnahme mit deutscher und englischer Fassung ab Schritt 3 |
| Referenz zur Slack-Suche (K28) | frei von B- und C-Daten bis auf eine Zeile, die eine Zuordnung von Kanälen zu Kunden voraussetzt. Sechs von sieben Regeln leistet ein Modell nicht verlässlich von selbst | Entscheidung Axel |
| Test zum Konzept-Renderer (T15) | ohne den alten Renderer wertlos. Der Renderer im Kern erfüllt eine andere Aufgabe. Test und alter Renderer tragen Firmenbezüge | Entscheidung Axel |

Die Optionen mit Empfehlung stehen in `kandidaten.md` und in der Übergabe.

## 5. Verteilung auf B und C

Quelle ist der gesicherte Arbeitsstand des Erweiterungsrepos (`alexandergreif/aios-extras`, Branch `sicherung/arbeitsstand-20261207`, Commit `fad3a95`, 577 Dateien). Der Stand stimmt mit dem lebenden `~/aios-extras` überein: 576 Dateien nach SHA-256, eine nach Größe. Kopiert wurde unverändert und unter demselben Pfad. `~/aios-extras` selbst ist nicht berührt.

| Ziel | Quelle | Pfad | Dateien |
| --- | --- | --- | --- |
| `aios-privat` (B) | `aios-extras` | neun Ordner `skills/hyperframes*` | 278 |
| | | `skills/media-use`, `skills/faceless-explainer`, `skills/general-video` | 145 |
| | | `skills/HERKUNFT-video-skills.json` | 1 |
| | | `skills/excalidraw-diagram` | 9 |
| | | `skills/lernvideo` ohne den Blockbrain-Stil | 9 |
| | | `tools/arbeitszeit-morgenlauf` | 9 |
| | | `.gitleaksignore`, `.gitignore` | 2 |
| `aios-blockbrain` (C) | `aios-extras` | `mcp/steuerweg` | 30 |
| | | `mcp/knowledge` | 36 |
| | | `lib/bbapi` | 6 |
| | | `tools/route-audit` | 16 |
| | | `referenzen/blockbrain-api.md` | 1 |
| | | `docs/superpowers` | 2 |
| | | `skills/agentic-workflow-bauen` | 12 |
| | | `skills/blockbrain-slides` | 7 |
| | | `skills/youtube-wissen` | 5 |
| | | Blockbrain-Stil von `skills/lernvideo` | 6 |
| | | `.gitignore` | 1 |
| | `aios-neuaufbau` (`c94f98b`) | die vier Zeiterfassungs-Skills unter `de/skills` und `en/skills` | 8 |
| | `agentic-os-archiv` (`eedd6ca`) | elf bestätigte Dateien unter `altbestand/agentic-os/` | 11 |

Summen: 453 Dateien nach B, 141 nach C. `.gitignore` liegt in beiden. Nicht verteilt sind `.aios/PLAN.md`, `.aios/NOTIZEN.md` und `README.md` der Quelle. Jedes Repo hat dafür eine eigene neue Fassung und eine Herkunftsliste `.aios/herkunft.tsv` mit Quelle, Quellpfad, SHA-256 und Größe je Datei.

| Repo | lokaler Ordner | Branch | Commit | Dateien | gepusht |
| --- | --- | --- | --- | --- | --- |
| `aios-privat` | `~/aios-privat` | `umbau/verteilung` | `ce6e6b2`, danach `c35a93a` (Notiz berichtigt) | 457 | nein |
| `aios-blockbrain` | `~/aios-blockbrain` | `umbau/verteilung` | `21d3148`, danach `75e87e8` (Notiz berichtigt) | 145 | nein |

Der Prüflauf des Skripts meldet für beide Ziele 0 Abweichungen zur Quelle.

### Befunde zur Verteilung

- **gitleaks.** In `aios-privat` ein Treffer, der öffentliche Telemetrieschlüssel der Fremdquelle in `skills/media-use/scripts/lib/telemetry.mjs` Zeile 12. In `aios-blockbrain` drei Treffer, alle bekannte künstliche Testwerte: `lib/bbapi/tests/test_bbapi.py` Zeile 30 und `altbestand/agentic-os/tests/test_pruefe_wissensaufbau.py` Zeilen 114 und 154.
- **Organisationsangaben.** Mit den Dateien des Steuerwegs und des Skills `agentic-workflow-bauen` liegen die Organisations-Domain und die Organisationskennungen jetzt auch lokal in `aios-blockbrain`. Axels Entscheidung vom 10.12.2026 nennt dafür das Repo `aios-extras`. Für `aios-blockbrain` bestätigt er das vor dem ersten Push.
- **`lernvideo` ist geteilt.** Der Skill in `aios-privat` verweist in vier Dateien auf den Stil, der jetzt in `aios-blockbrain` liegt. Er läuft aus `aios-privat` allein nicht vollständig.
- **Links in den Zeiterfassungs-Skills.** Die vier Skills verlinken relativ auf den Regelkern und auf Referenzen des Kerns. In `aios-blockbrain` führen diese Links ins Leere.
- **Vorlage mit Zugangsdaten-Namen.** `mcp/knowledge/.env.example` ist kopiert, ohne dass ihr Inhalt gelesen wurde.
- **Nichts ist installiert.** Skill-Links und MCP-Server der Clients laufen weiter aus `~/aios-extras`.

## 6. Abgleich der PR-Review-Skills

`pr-review` hat den Methodenkern von `external-pr-review` schon übernommen. Ein gemeinsamer Skill ist sinnvoll, und aus dem persönlichen Skill ist nur wenig zu übernehmen. Die zwei installierten persönlichen Fassungen sind nicht gleich: In der Fassung für Codex ist an zwei Stellen „Claude“ mechanisch durch „Codex“ ersetzt.

Vorschlag des Prüfagenten: `pr-review` bleibt die führende Fassung und bekommt wenige kurze Regeln dazu (eingeschleuste Anweisungen als eigener Befund, fehlgeschlagener CI-Lauf als Blocker, Folgerunde mit gelöst, offen und neu, feste Urteilsregel, zugeschickter Code ohne PR als Auslöser). Tonregeln und die Zuordnung vom Urteil zur GitHub-Aktion gehen in eine Zusatzdatei. Die firmeneigenen Review-Abläufe in Zeile 8 gehören in einen neutralen Erweiterungspunkt.

Der wichtigste Widerspruch: `external-pr-review` postet, gibt frei und fordert Änderungen an, als wäre das der Normalfall. Der Regelkern verlangt dafür einen konkreten Auftrag.

Die fünf Fragen an Axel und der Vorschlag für den PRD-Satz stehen in `pr-review-abgleich.md` und in der Übergabe. Am PRD ist dafür noch nichts geändert.

## 7. Nachtrag vom 10.12.2026

Die Abschnitte 1 bis 6 zeigen den Stand des ersten Commits von Schritt 2 (`717ba98`). Danach hat Axel die offenen Fragen beantwortet. Dieser Abschnitt hält fest, was sich dadurch geändert hat. Alle Antworten stehen in der Übergabe in Abschnitt 8.

### Geänderte Urteile

Die zwei Vorlagen `de/konfiguration/.env.example` und `en/configuration/.env.example` sind mit Axels Freigabe geöffnet. Beide sind leere Vorlagen: vier Kommentarzeilen und eine Variable ohne Wert. Zeile 4 und Zeile 5 nennen den Blockbrain-Schlüssel. Das Urteil lautet deshalb „A mit Stelle“. Die Stelle geht mit den anderen in Schritt 3. Zugangsdaten stehen in keiner der zwei Dateien.

| Bereich | Dateien | A sauber | A mit Stelle | nicht A | offen |
| --- | --- | --- | --- | --- | --- |
| Paket `de/` und `en/` | 124 | 104 | 12 | 8 | 0 |

Damit enthalten zwölf Dateien des Pakets Stellen mit Firmenbezug, sechs je Sprache. Die Stellenliste aus Abschnitt 2 bekommt eine Zeile dazu:

| Datei deutsch | Datei englisch | Zeile | Art |
| --- | --- | --- | --- |
| `de/konfiguration/.env.example` | `en/configuration/.env.example` | 4, 5 | Kommentar und Variablenname für den Blockbrain-Schlüssel, Wert leer |

Die erste der drei Einschränkungen aus Abschnitt 2 entfällt. Die zwei Vorlagen sind inhaltsgleich: Die Kommentare sind übersetzt, die Variable ist dieselbe. Von den 62 Sprachpaaren des Stands `c94f98b` sind damit 61 deckungsgleich, eine Abweichung ist gewollt. Nach dem Entfernen der vier Skills sind es 58 Paare, davon 57 deckungsgleich.

### Kandidaten

| Kandidat | Axels Entscheidung | Folge |
| --- | --- | --- |
| Referenz zur Slack-Suche (K28) | Option B: eine kurze, dienstneutrale Referenz zur Nachrichtensuche für Slack, Teams und Mail | für den Kern ausgewählt. Neufassung, Prüffälle und englische Fassung entstehen ab Schritt 3 |
| Konzept-Renderer mit Test (T15) | nicht in den Kern, sondern als Firmenmodul nach `aios-blockbrain` | Renderer, Stildatei und Test sind unverändert dorthin kopiert. Im Kern bleibt `use-case-konzept` ohne HTML-Renderer |

### Verteilung

Vier weitere Dateien aus `agentic-os-archiv` (`eedd6ca`) liegen unverändert in `aios-blockbrain` unter `altbestand/agentic-os/`:

| Datei | Bytes | Grund |
| --- | --- | --- |
| `skills/zeiterfassung-vorbereiten/scripts/arbeitsspuren.py` | 25468 | Sammelskript, das der vorhandene Test `tests/test_arbeitsspuren.py` prüft |
| `skills/use-case-konzept/scripts/render.py` | 18904 | Konzept-Renderer |
| `skills/use-case-konzept/assets/konzept.css` | 10438 | Stildatei des Renderers |
| `tests/test_use_case_konzept.py` | 14817 | Test zum Renderer |

Summen danach: 453 Dateien nach B, 145 nach C, davon 15 aus dem alten AIOS. `aios-blockbrain` enthält 149 Dateien. Der Prüflauf von `verteilung_schritt2.py` meldet weiter 0 Abweichungen. Das Skript führt die vier Dateien jetzt in seiner Liste.

Eine Mustersuche in den vier Dateien findet keine Kundennamen, keine internen Hosts und keine echten Adressen. gitleaks meldet in `aios-blockbrain` weiter nur die drei bekannten künstlichen Testwerte. Diese Stellen sind für Schritt 5 wichtig:

- Der Renderer setzt die Firmenpalette als Standard (Zeile 371) und einen Pfad im Home-Verzeichnis als Standard-Palettendatei (Zeile 372).
- Der Test erwartet den Namen der Firmenpalette (Zeile 108) und nutzt die Kundenfarbdatei (Zeile 71).
- Das Sammelskript liest in der Voreinstellung die Sitzungsordner von Claude Code und Codex und Projektordner im Home-Verzeichnis (Zeilen 26, 515 und 516) und schreibt in einen Ordner des alten AIOS (Zeile 519).
- Die Beschreibung des Eingabeformats und der Skilltext des alten Skills `use-case-konzept` liegen weiter nur im Archiv.

| Repo | Branch | auf GitHub | danach lokal committet, nicht gepusht |
| --- | --- | --- | --- |
| `aios-privat` | `umbau/verteilung` | `c35a93a`, 457 Dateien, gepusht am 10.12.2026 | `22afc60` (Plan und Notizen) |
| `aios-blockbrain` | `umbau/verteilung` | `75e87e8`, 145 Dateien, gepusht am 10.12.2026 | `73a9522` (vier Dateien, Plan, Notizen, README, Herkunftsliste) und `c986b9a` (Notiz berichtigt), 149 Dateien |

### Änderungen im Kern nach dem ersten Commit

| Datei | Änderung |
| --- | --- |
| `docs/PRD.md` | Satz zu `pr-review` in Abschnitt 14 ersetzt, neuer Absatz „Änderungen nach Schritt 2“, mit Axels Zustimmung |
| `docs/praesentation/build_diagram.py` | Die Quelle heißt jetzt öffentliches GitHub-Repository (Zeilen 52 und 92). Beide Zeichnungen und beide Bilder sind neu erzeugt |
| `schritt-2-auswahl.tsv` | Urteil der zwei Vorlagen `.env.example`, Angaben zu Generator und Übersichtsbildern |
| `verteilung_schritt2.py` | vier Dateien des alten AIOS ergänzt |

### PR-Review

Axel hat die fünf Fragen aus Abschnitt 6 entschieden:

1. Vier Stufen ohne `nit`: Blocker, Bug, Verbesserung, Frage. Jeder Befund trägt eine feste Marke.
2. Eine Änderungsanforderung empfiehlt der Skill bei jedem bestätigten Bug, nicht nur bei einem Blocker.
3. Ein Auftrag „prüfe und poste“ postet nur die Kommentare. Freigabe oder Änderungsanforderung setzt der Skill auf GitHub nur bei ausdrücklichem Auftrag.
4. Der firmeneigene Review-Ablauf wird ein Modul in `aios-blockbrain`. Der Kern behält nur den neutralen Satz zum Vorrang eines repoeigenen Review-Skills.
5. Die zwei persönlichen Fassungen von `external-pr-review` entfallen in Schritt 7.

Der PRD-Satz ist eingetragen.
