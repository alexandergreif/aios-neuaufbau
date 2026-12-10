# Schritt 2: Kern-Code und Dokumentation

Prüfstand: Branch `umbau/aios-coding`, Arbeitsbaum ohne Änderungen, Stand von Commit c94f98b. Nur gelesen. Keine Tests oder Skripte ausgeführt. Grundlage ist `docs/PRD.md` (Klassen A, B, C sowie Auszug der vier Zeiterfassungs-Skills, 19 statt 21 Skills je Sprache, 6 statt 7 Konnektor-Skills).

Lesart der Urteile: `A sauber` heißt allgemeiner Bestand ohne B- oder C-Inhalt. Eine reine Folgestelle (Skillzahl 21) macht eine Datei nicht unsauber, sie steht in Teil 3. `A mit Stelle` heißt allgemeiner Bestand mit einzelnen B- oder C-Stellen, die neutralisiert werden müssen. `nicht A` heißt, die Datei gehört in ihrer jetzigen Form nicht in den öffentlichen Kern.

Es wurde kein echter Schlüssel und kein Token gefunden. Alle `BLOCKBRAIN_API_KEY`-Werte sind leer oder ausdrücklich synthetisch.

## Teil 1: Code, Tests, Einstieg und Wurzeldateien

| Datei | Urteil | Stelle oder Begründung |
| --- | --- | --- |
| scripts/build_package.py | A sauber | Paketbau über Pfadregel, keine feste Skillliste |
| scripts/check_client_loader.py | A sauber | Synthetische Loaderprobe |
| scripts/check_config.py | A sauber | Pfadprüfer ohne B- oder C-Bezug |
| scripts/check_local_installation.py | A mit Stelle | Z. 36 schreibt synthetischen Wert in `BLOCKBRAIN_API_KEY` (Firmenname im Variablennamen, Platzhalter). Neutraler Variablenname oder C-Erweiterungspunkt |
| scripts/check_register.py | A sauber | Registerprüfer, Ordnername für Kunden nur als neutraler Begriff |
| scripts/check_skill_loader.py | A sauber | Skillnamen dynamisch aus `*/SKILL.md` |
| scripts/install.py | A sauber | Keine feste Skillliste |
| scripts/install_plan.py | A sauber | Keine feste Skillliste |
| scripts/languages.py | A sauber | Nennt nur `auftrag-vorbereiten` und `prepare-brief` als manuelle Skills, beide bleiben im Kern |
| scripts/package_inventory.py | A sauber | Zählung dynamisch |
| scripts/package_operations.py | A sauber | Kein B- oder C-Bezug |
| scripts/package_rules.py | A sauber | Privater Ordnername `kunden` in der Ausschlussliste ist neutral |
| scripts/prepare_client.py | A sauber | Kein B- oder C-Bezug |
| scripts/profile_transfer.py | A sauber | Z. 269 „Export target already exists“ betrifft den Profilexport, kein Exportziel der Zeiterfassung |
| scripts/safe_files.py | A sauber | Kein B- oder C-Bezug |
| scripts/setup.py | A sauber | Kein B- oder C-Bezug |
| scripts/setup_profile.py | A mit Stelle | Z. 150, 151, 153, 195 und 196 fragen einen Blockbrain-Schlüssel ab und schreiben `BLOCKBRAIN_API_KEY` in die `.env` (Produkt des Arbeitgebers, Secrets-Datei). Gehört in einen C-Erweiterungspunkt |
| scripts/setup_status.py | A sauber | Skillzahl dynamisch |
| scripts/uninstall.py | A sauber | Kein B- oder C-Bezug |
| scripts/update.py | A sauber | Kein B- oder C-Bezug |
| tests/test_build_package.py | A mit Stelle | Z. 188 synthetischer Inhalt `BLOCKBRAIN_API_KEY=` in einer `.env.example` (Firmenname) |
| tests/test_check_config.py | A sauber | Synthetische Werte |
| tests/test_check_register.py | A sauber | Nur Beispieldomain nach Norm |
| tests/test_english_package.py | A sauber | Folgestelle Z. 236 in Teil 3 |
| tests/test_install.py | A sauber | Synthetische Werte |
| tests/test_install_plan.py | A sauber | Synthetische Werte |
| tests/test_package_inventory.py | A sauber | Synthetische Werte |
| tests/test_package_operations.py | A sauber | Synthetische Werte |
| tests/test_package_rules.py | A sauber | Synthetische Werte |
| tests/test_prepare_client.py | A sauber | Synthetische Werte |
| tests/test_profile_transfer.py | A mit Stelle | Z. 18, 96, 109, 225 und 233 nutzen den Kurznamen des Nutzers als Testwert (persönliche Angabe). Durch erfundenen Namen ersetzen |
| tests/test_renderer_adoption.py | A sauber | Erfundene Firma als Testwert |
| tests/test_setup.py | A sauber | Z. 30 und 84 sind sieben Profilantworten, keine Skillzahl |
| tests/test_setup_profile.py | A mit Stelle | Z. 27, 56 und 122 Kurzname und Rolle des Nutzers als Testwerte (persönliche Angabe). Z. 57 `BLOCKBRAIN_API_KEY` (Firmenname, `.env`) |
| tests/test_setup_status.py | A sauber | Synthetische Werte |
| tests/test_update_compatibility.py | A sauber | Folgestellen Z. 129 und 139 in Teil 3 |
| tests/verhalten/README.md | A sauber | Beschreibung synthetischer Fälle |
| tests/verhalten/faelle.json | A sauber | Z. 38 und 42 erfundener Vorname in einem synthetischen Fall. Kein Fall zu den vier Skills |
| install.sh | A sauber | Einstieg ohne B- oder C-Bezug |
| .gitignore | A sauber | Kein B- oder C-Bezug |
| README.md | A mit Stelle | Z. 36 optionaler Blockbrain-Schlüssel im Setup (C-Stelle). Z. 23 Clone-Adresse des Kern-Repos ist erlaubt. Folgestellen Z. 3, 10 und 70 in Teil 3 |
| README.de.md | nicht A | Z. 16 „Historischer Protokollstand: 20.10.2026“. Z. 62 bis 355 sind ein persönliches Entscheidungsprotokoll mit Vornamen des Nutzers an vielen Stellen und persönlicher Modellfreigabe (Z. 97). C-Stellen Z. 73 und 149 (Blockbrain-Zugang, Atrio), Z. 75 (blockbrain-slides, kundenunterlage), Z. 181 und 317 (Blockbrain-Design), Z. 187 (agentic-workflow-bauen), Z. 219 (Botticelli, interne Review-Skills und Name eines Repos des Arbeitgebers), Z. 265 (Blockbrain-Schlüssel in `.env`). Der Kopf Z. 1 bis 60 kann als A-Text neu geschrieben werden, das Protokoll gehört nicht in den Kern |
| tasks/notes.md | A mit Stelle | Datierter Prüfvermerk vom 20.10.2026. Z. 4 nennt Zeitvorbereitung und Planhat-Zeiterfassung (Verweis auf C-Skills) |
| inventar/uebersicht.md | nicht A | Persönliche Bestandsaufnahme der lokalen Installation (Stand 18.10.2026). Z. 25 kontoähnliche Kennungen im Pfad eines synchronisierten Ordners. Z. 22 Blockbrain-Design, Z. 32 blockbrain-slides |
| inventar/claude-code.md | nicht A | Persönliche Bestandsaufnahme. Z. 30 Liste alter Skills mit C-Skills. Z. 32 lokale Dateinamen mit möglichem Kundenbezug. Z. 3 privater Programmpfad |
| inventar/codex.md | nicht A | Persönliche Bestandsaufnahme der lokalen Codex-Installation. Z. 29 privater Runtimepfad |
| superpowers-pruefung.md | A mit Stelle | Datierte Prüfung (18.10.2026). Z. 10 fester Pfad mit Nutzernamen, Z. 7 interne Agentenbezeichnung |
| prompting-vergleich.md | A mit Stelle | Datierter Vergleich (18.10.2026). Z. 22 fester Pfad mit Nutzernamen, Z. 3, 28 und 47 Vorname des Nutzers, Z. 3 interne Agentenbezeichnung |
| context-mode-pruefung.md | A mit Stelle | Datierte Prüfung (18.10.2026). Z. 39 und 57 feste Pfade mit Nutzernamen, Z. 7 interne Agentenbezeichnung |
| uebernahmeliste.md | A mit Stelle | Datierte Liste (19.10.2026). Z. 22 kundenunterlage, Z. 23 Blockbrain-Design und blockbrain-slides, Z. 45 Botticelli und Name eines Repos des Arbeitgebers, Z. 53 Blockbrain-Zugang und Atrio, Z. 24 und 25 Zeiterfassung und Planhat. Persönliche Pfade unter `~/` durchgehend |
| paketumfang-und-umsetzung.md | A mit Stelle | Z. 14 „Dieser Plan: geltender Umfang“. Z. 73 Blockbrain-Design, Z. 92 und 95 Blockbrain, Z. 122 Blockbrain-Workflows und Atrio. Folgestellen Z. 77 und 92 in Teil 3 |

## Teil 2: Dateien unter docs/ ohne PRD.md

Die Datei `docs/bestand/englische-fassung.md` legt in Z. 69 selbst fest, dass die Betriebsanleitungen unter `docs/` den aktuellen Stand nennen und datierte Ergebnisse und Nachweisabschnitte historischer Stand bleiben. Danach richtet sich die Einordnung.

| Datei | Einordnung | Beleg aus der Datei | B- oder C-Stellen |
| --- | --- | --- | --- |
| docs/architektur-bilder/README.md | datierter Beleg | Z. 3 „Stand: 21.10.2026. Die aktuelle Übersicht für 0.2.0-dev … steht unter docs/praesentation“ | Keine B- oder C-Stelle. Z. 5 nennt das Kern-Repo als privat, es ist inzwischen öffentlich |
| docs/architektur-bilder/index.html | datierter Beleg | Z. 16 „Stand: 21.10.2026“ | Keine |
| docs/bestand/client-loader.md | datierter Beleg | Z. 3 „Stand: 19.10.2026. Beide lokal vorhandenen Clients laden …“ | Keine |
| docs/bestand/client-vorbereitung.md | aktueller Stand | Z. 3 „Der Generator legt einen neuen Arbeitsordner … an“ | Keine |
| docs/bestand/einrichtung.md | aktueller Stand | Z. 3 „Die Einrichtung erstellt ein neues privates Profil“ | Z. 14 Blockbrain-Schlüssel und `BLOCKBRAIN_API_KEY` (C-Stelle) |
| docs/bestand/einrichtungsstatus.md | aktueller Stand | Z. 3 „`scripts/setup_status.py` prüft die lokale Dateieinbindung …“ | Keine |
| docs/bestand/englische-fassung.md | aktueller Stand | Z. 3 „Verbindliche Grundlage für Phase B“ | Z. 41 Freigabe mit Vorname des Nutzers (B-Stelle). Z. 168 Blockbrain, Atrio und Botticelli in der Eigennamenliste (C-Stelle) |
| docs/bestand/english-full-test.md | datierter Beleg | Z. 5 „The application code is based on commit `4504e8f`“ | Z. 19 und 65 optionaler Blockbrain-Schlüssel (C-Stelle) |
| docs/bestand/english-pilot.md | datierter Beleg | Z. 3 „The package code is based on commit `4504e8f`“ | Z. 33 optionaler Blockbrain-Schlüssel (C-Stelle) |
| docs/bestand/erstinstallation.md | aktueller Stand | Z. 3 „`install.sh` startet ohne `--config` den geführten Einstieg“ | Z. 3 Blockbrain-Schlüssel (C-Stelle) |
| docs/bestand/installationsplan.md | aktueller Stand | Z. 3 „`scripts/install_plan.py` zeigt nur, welche lokalen Dateien … betreffen würde“ | Keine |
| docs/bestand/installationsprobe.md | aktueller Stand mit datiertem Nachweis | Z. 3 beschreibt das Skript, Z. 36 „Lokaler Nachweis vom 20.10.2026“ | Keine |
| docs/bestand/paketbau.md | aktueller Stand | Z. 3 „`scripts/build_package.py` erstellt einen neuen, in sich nutzbaren Testordner“ | Keine |
| docs/bestand/paketbetrieb.md | aktueller Stand mit datiertem Nachweis | Z. 3 „Stand: 20.10.2026. Implementierung im Neuaufbau“, Z. 46 „Synthetischer Nachweis“ | Keine |
| docs/bestand/pfadkonfiguration.md | aktueller Stand | Z. 3 beschreibt die Vorlage `de/konfiguration/pfade.vorlage.json` | Keine |
| docs/bestand/projektregister.md | aktueller Stand | Z. 3 „Die leere Vorlage `de/vorlagen/projekte.md` … wird privat eingerichtet“ | Keine. Kundenbegriffe nur als neutrale Spalten |
| docs/bestand/renderer.md | aktueller Stand | Z. 3 „Die technischen Werkzeuge liegen paketlokal unter `de/werkzeuge/`“ | Z. 23 bis 27 nennen die alten Quellen kundenunterlage und blockbrain-slides als Herkunft (Verweis auf C-Skills). Z. 29 verweist auf veraltete Testnamen |
| docs/bestand/setup.md | aktueller Stand | Z. 3 „`sh install.sh` führt die vorhandene Profileinrichtung und den Erstinstaller nacheinander aus“ | Keine. Z. 11 nennt eine Testzahl als Beleg |
| docs/bestand/skill-loader.md | datierter Beleg | Z. 3 „Stand: 19.10.2026. Die fünf ersten Skills wurden …“ | Keine |
| docs/praesentation/README.md | aktueller Stand | Z. 3 „Stand 0.2.0-dev, 23.10.2026“, aktuelle Übersicht laut docs/architektur-bilder/README.md Z. 3 | Keine |
| docs/praesentation/build_diagram.py | aktueller Stand | Z. 2 „Builds the AIOS overview diagram in German and English“ | Z. 54 und 94 nennen das Repo privat. Folgestellen in Teil 3 |
| docs/profiltransfer.md | aktueller Stand | Z. 3 „`scripts/profile_transfer.py` überträgt die sieben strukturierten Angaben“ | Keine |

Excalidraw-Dateien, nur per `git grep` durchsucht:

| Datei | Einordnung | B- oder C-Stellen |
| --- | --- | --- |
| docs/architektur-bilder/01-system.excalidraw | datierter Beleg (Z. 147 „21.10.2026“) | Z. 1407 und 1408 Dienstliste mit Blockbrain (C-Stelle), Z. 1741 und 1742 Atrio (C-Stelle) |
| docs/architektur-bilder/02-ordner.excalidraw | datierter Beleg (Z. 147) | Z. 794 „Werkzeuge und Wissensdienst“ (Bezug auf einen Wissensdienst, prüfen gegen PRD) |
| docs/architektur-bilder/03-installation.excalidraw | datierter Beleg (Z. 147) | Keine |
| docs/architektur-bilder/04-zweiter-mac.excalidraw | datierter Beleg (Z. 147) | Z. 390 nennt das Repo privat |
| docs/architektur-bilder/AIOS-gesamt.excalidraw | datierter Beleg (Z. 147) | Wie 01-system und 02-ordner, Z. 1407, 1408, 1741, 1742 und 2573 |
| docs/praesentation/aios-uebersicht.excalidraw | aktueller Stand, erzeugt | Keine B- oder C-Stelle gefunden |
| docs/praesentation/aios-overview.excalidraw | aktueller Stand, erzeugt | Keine B- oder C-Stelle gefunden |

## Teil 3: Folgestellen

Ausgenommen sind pruefungen/, .aios/, docs/PRD.md und die Dateien der vier Skills selbst. Gesucht wurde nach den Skillnamen, Zeiterfassung, Planhat, Zeiteinträgen, Arbeitsspuren, Exportziel, Konnektor und der Zahl 21. Eine Konnektor-Zahl („sieben“) steht außerhalb des PRD nirgends. Der Konnektorbezug steckt in den Verbindungstabellen. Kein anderer Skill unter `de/skills/` oder `en/skills/` verweist auf die vier Skills. Die Treffer zu Arbeitsspuren in `de/skills/system-retro/SKILL.md` Z. 8 und `en/skills/system-retro/SKILL.md` Z. 8 sind allgemein und keine Folgestelle. `scripts/profile_transfer.py` Z. 269 betrifft den Profilexport und ist keine Folgestelle. Die Skripte zählen Skills dynamisch und brauchen keine Änderung.

### Aktueller Stand

| Nr. | Datei | Zeile | Inhalt sinngemäß | Art | Anpassung |
| --- | --- | --- | --- | --- | --- |
| 1 | README.md | 3 | Einleitung nennt 21 skills | b | Auf 19 ändern |
| 2 | README.md | 10 | Bild-Alt „the 21 skills“ und Bild `docs/praesentation/aios-overview.png` | b | Alt-Text auf 19, Bild neu erzeugen |
| 3 | README.md | 70 | Prüfstand „all 21 skills“ geladen | b | Als datierten Beleg kennzeichnen oder neu belegen |
| 4 | README.de.md | 3 | „21 Skillquellen“ | b | Auf 19 ändern |
| 5 | README.de.md | 28 | „Die folgenden 21 Skills“ | b | Auf 19 ändern |
| 6 | README.de.md | 30 bis 52 | Tabelle aller Skills, Z. 51 Zeiterfassung vorbereiten, Z. 52 Planhat-Zeiterfassung | a, b | Z. 51 und 52 entfernen |
| 7 | README.de.md | 56 | Link mit Text „Unterlagen-/Zeiterfassungsreview“ | a | Linktext neutral fassen, Prüfbericht bleibt datiert |
| 8 | tests/test_english_package.py | 236 | Status meldet je Client `skills == 21` | b | Auf 19 ändern |
| 9 | tests/test_update_compatibility.py | 129 | `len(skill_names) == 21` nach Update | b | Auf 19 ändern. Der Ausgangsstand e9c9133 enthält 21 Skills mit beiden deutschen Zeiterfassungs-Skills, das Update entfernt sie also. Prüfung der entfernten Links ergänzen |
| 10 | tests/test_update_compatibility.py | 139 | Status meldet je Client `skills == 21` | b | Auf 19 ändern |
| 11 | de/referenzen/externes-schreiben.md | 24 | Planhat-Regel für Entwurf, Dublettenprüfung und manuelles Einreichen | d | In das C-Modul verschieben, im Kern neutraler Erweiterungspunkt |
| 12 | en/references/external-writes.md | 24 | Englische Entsprechung zu Nr. 11 | d | Wie Nr. 11 |
| 13 | de/referenzen/verbindungen.md | 16 | Verbindungstabelle, Zeile Planhat (Zeiteinträge per MCP) | c, d | Zeile entfernen oder als C-Erweiterung auslagern |
| 14 | en/references/connections.md | 16 | Englische Entsprechung zu Nr. 13 | c, d | Wie Nr. 13 |
| 15 | docs/bestand/englische-fassung.md | 49 | Namenstabelle planhat-zeiterfassung | a | Zeile entfernen |
| 16 | docs/bestand/englische-fassung.md | 65 | Namenstabelle zeiterfassung-vorbereiten | a | Zeile entfernen |
| 17 | docs/bestand/englische-fassung.md | 168 | Planhat in der Liste der Eigennamen | d | Prüfen, ob nach dem Auszug noch nötig |
| 18 | paketumfang-und-umsetzung.md | 77 | Zeile Zeiterfassung mit lokalen Arbeitsspuren und Planhat | d | Auf C-Modul verweisen oder entfernen |
| 19 | paketumfang-und-umsetzung.md | 92 | Zeile Planhat mit MCP-Buchung und Verbindung in Blockbrain | c, d | Auf C-Modul verweisen oder entfernen |
| 20 | docs/praesentation/README.md | 10 | Zeichnung zeigt „die 21 Skills“ | b | Auf 19 ändern |
| 21 | docs/praesentation/build_diagram.py | 29 und 30 | Deutsche Gruppe „Alltag und Planung“ enthält beide Skills | a, b | Namen entfernen, Gruppenzahl folgt dynamisch (8 auf 6) |
| 22 | docs/praesentation/build_diagram.py | 39 und 40 | Englische Gruppe enthält prepare-time-entries und planhat-time-tracking | a, b | Namen entfernen |
| 23 | docs/praesentation/build_diagram.py | 52 | Deutscher Titel „21 Skills“ | b | Auf 19 ändern |
| 24 | docs/praesentation/build_diagram.py | 64 und 65 | „21 Links“ für Claude Code und Codex | b | Auf 19 ändern |
| 25 | docs/praesentation/build_diagram.py | 77 | Abschnitt „Die 21 Skills“ | b | Auf 19 ändern |
| 26 | docs/praesentation/build_diagram.py | 92 | Englischer Titel „21 skills“ | b | Auf 19 ändern |
| 27 | docs/praesentation/build_diagram.py | 104 und 105 | „21 links“ für Claude Code und Codex | b | Auf 19 ändern |
| 28 | docs/praesentation/build_diagram.py | 116 | Abschnitt „The 21 skills“ | b | Auf 19 ändern |
| 29 | docs/praesentation/build_diagram.py | 213 und 214 | Installerausgabe „21 skill links“ für beide Sprachen | b | Auf 19 ändern |
| 30 | docs/praesentation/aios-uebersicht.excalidraw | 32 und 33 | Titel mit 21 Skills | b | Neu erzeugen |
| 31 | docs/praesentation/aios-uebersicht.excalidraw | 1197, 1198, 1233 und 1234 | „21 skill links“ | b | Neu erzeugen |
| 32 | docs/praesentation/aios-uebersicht.excalidraw | 1988, 1989, 2181 und 2182 | „21 Links“ | b | Neu erzeugen |
| 33 | docs/praesentation/aios-uebersicht.excalidraw | 3941 und 3942 | „Die 21 Skills“ | b | Neu erzeugen |
| 34 | docs/praesentation/aios-uebersicht.excalidraw | 4049 und 4050 | Gruppenzahl „8 Skills“ | b | Neu erzeugen |
| 35 | docs/praesentation/aios-uebersicht.excalidraw | 4490, 4491, 4553 und 4554 | Skillnamen zeiterfassung-vorbereiten und planhat-zeiterfassung | a | Neu erzeugen |
| 36 | docs/praesentation/aios-overview.excalidraw | 32 und 33 | Titel mit 21 skills | b | Neu erzeugen |
| 37 | docs/praesentation/aios-overview.excalidraw | 1197, 1198, 1233 und 1234 | „21 skill links“ | b | Neu erzeugen |
| 38 | docs/praesentation/aios-overview.excalidraw | 1988, 1989, 2181 und 2182 | „21 links“ | b | Neu erzeugen |
| 39 | docs/praesentation/aios-overview.excalidraw | 3941 und 3942 | „The 21 skills“ | b | Neu erzeugen |
| 40 | docs/praesentation/aios-overview.excalidraw | 4049 und 4050 | Gruppenzahl „8 skills“ | b | Neu erzeugen |
| 41 | docs/praesentation/aios-overview.excalidraw | 4490, 4491, 4553 und 4554 | Skillnamen prepare-time-entries und planhat-time-tracking | a | Neu erzeugen |
| 42 | docs/praesentation/aios-uebersicht.png | ganze Datei | Bild der deutschen Übersicht | b | Neu rendern, Bildinhalt nicht geprüft |
| 43 | docs/praesentation/aios-overview.png | ganze Datei | Bild der englischen Übersicht, in README.md eingebunden | b | Neu rendern, Bildinhalt nicht geprüft |

### Datierter Beleg oder Verlauf

| Nr. | Datei | Zeile | Inhalt sinngemäß | Art | Anpassung |
| --- | --- | --- | --- | --- | --- |
| 44 | README.de.md | 76 | Protokoll-Agenda nennt zeiterfassung-vorbereiten und alte Planhat-Skills | a | Mit dem Protokoll aus dem Kern nehmen (Teil 1) |
| 45 | README.de.md | 189 | Entscheidung 48 Zeiterfassung vorbereiten | d | Wie Nr. 44 |
| 46 | README.de.md | 191 | Entscheidung 49 Planhat-Zeiterfassung | d | Wie Nr. 44 |
| 47 | README.de.md | 193 | Entscheidung 50 Planhat-Wochenabschluss und Monatsabgleich | d | Wie Nr. 44 |
| 48 | README.de.md | 319 | Entscheidung 109 Sammelskript für Arbeitsspuren | d | Wie Nr. 44 |
| 49 | README.de.md | 321 | Entscheidung 110a Planhat per MCP mit Blockbrain-Bezug | c, d | Wie Nr. 44 |
| 50 | tasks/notes.md | 4 | Prüfvermerk nennt Zeitvorbereitung und Planhat-Zeiterfassung | a | Belassen oder Verweis neutral fassen |
| 51 | uebernahmeliste.md | 24 | Nr. 109 Arbeitsspuren für Zeiterfassung | a, d | Belassen als Verlauf oder in C-Ablage verschieben |
| 52 | uebernahmeliste.md | 25 | Nr. 110a Planhat-Buchung und Abgabe | a, d | Wie Nr. 51 |
| 53 | inventar/claude-code.md | 30 | Liste alter Skills mit planhat-Skills und zeiterfassung-vorbereiten | a | Mit dem Inventar aus dem Kern nehmen (Teil 1) |
| 54 | docs/architektur-bilder/README.md | 8 | „alle 21 vorhandenen Skillquellen“ | b | Als Stand 21.10.2026 belassen oder Hinweis auf neuen Stand |
| 55 | docs/architektur-bilder/README.md | 19 | „Alle 21 vorhandenen Skillnamen“ in der Systemansicht | b | Wie Nr. 54 |
| 56 | docs/architektur-bilder/README.md | 25 | „21 Skillquellen unter allgemein/skills/“ | b | Wie Nr. 54 |
| 57 | docs/architektur-bilder/index.html | 17 | Bildbeschreibung mit 21 Skillquellen | b | Wie Nr. 54 |
| 58 | docs/architektur-bilder/index.html | 20 | Notiz „21 Skillquellen sind vorhanden“ | b | Wie Nr. 54 |
| 59 | docs/architektur-bilder/01-system.excalidraw | 70 und 71 | „21 vorhandene Skillquellen“ | b | Belassen als Stand oder Zeichnung von Hand anpassen |
| 60 | docs/architektur-bilder/01-system.excalidraw | 1145 und 1146 | Skillliste mit planhat-zeiterfassung und zeiterfassung-vorbereiten | a | Wie Nr. 59 |
| 61 | docs/architektur-bilder/01-system.excalidraw | 1181 und 1182 | „21 Quellen vorhanden ≠ 21 Fähigkeiten“ | b | Wie Nr. 59 |
| 62 | docs/architektur-bilder/01-system.excalidraw | 1407 und 1408 | Dienstliste mit Planhat und Blockbrain | c | Wie Nr. 59 |
| 63 | docs/architektur-bilder/AIOS-gesamt.excalidraw | 70 und 71 | Wie Nr. 59 | b | Wie Nr. 59 |
| 64 | docs/architektur-bilder/AIOS-gesamt.excalidraw | 1145 und 1146 | Wie Nr. 60 | a | Wie Nr. 59 |
| 65 | docs/architektur-bilder/AIOS-gesamt.excalidraw | 1181 und 1182 | Wie Nr. 61 | b | Wie Nr. 59 |
| 66 | docs/architektur-bilder/AIOS-gesamt.excalidraw | 1407 und 1408 | Wie Nr. 62 | c | Wie Nr. 59 |
| 67 | docs/architektur-bilder/01-system.png | ganze Datei | Bild zu 01-system | a, b | Wie Nr. 59, Bildinhalt nicht geprüft |
| 68 | docs/architektur-bilder/AIOS-gesamt.png | ganze Datei | Bild zur Gesamtzeichnung | a, b | Wie Nr. 59, Bildinhalt nicht geprüft |
| 69 | docs/bestand/english-full-test.md | 3 | „all 21 skills“ im Testpaket | b | Als Beleg zu 4504e8f belassen |
| 70 | docs/bestand/english-full-test.md | 25 bis 47 | Vollständige Skillliste, Z. 30 planhat-time-tracking, Z. 34 prepare-time-entries | a, b | Wie Nr. 69 |
| 71 | docs/bestand/english-full-test.md | 63 | Planhat als verbundene Fähigkeit | c, d | Wie Nr. 69 |
| 72 | docs/bestand/english-full-test.md | 84 | Keine Abnahme „of all 21 skills“ | b | Wie Nr. 69 |
| 73 | docs/bestand/english-pilot.md | 63 | Pilot nimmt „all 21 skills“ nicht ab | b | Wie Nr. 69 |
| 74 | docs/bestand/installationsprobe.md | 38 | Nachweis 20.10.2026 „alle 21 Skilltexte“ geladen | b | Belassen als datierter Nachweis |

### Erzeugte Dateien und Erzeugung laut Repo

| Datei | Erzeugung |
| --- | --- |
| docs/praesentation/aios-uebersicht.excalidraw und docs/praesentation/aios-overview.excalidraw | `python3 -B docs/praesentation/build_diagram.py` laut docs/praesentation/README.md Z. 12 bis 21. Das Skript schreibt beide Sprachfassungen mit gleichem Layout. Gruppenzahlen werden aus der Länge der Namensliste berechnet |
| docs/praesentation/aios-uebersicht.png und docs/praesentation/aios-overview.png | Externer Renderer `render_excalidraw.py` aus dem Skill excalidraw-diagram mit `uv run … --scale 2`, danach `sips -Z 3800`. Der Renderer liegt nicht im Repo |
| docs/architektur-bilder/*.excalidraw, *.png und index.html | Kein Generator im Repo. Laut docs/architektur-bilder/README.md Z. 19 mit dem Renderer des bereitgestellten Skills gerendert. Anpassung nur von Hand |

### Randbefunde außerhalb des Prüfumfangs

| Datei | Zeile | Art |
| --- | --- | --- |
| de/referenzen/verbindungen.md und en/references/connections.md | 20 | Verbindungszeile Blockbrain mit Atrio-Bezug (C-Stelle) |
| de/werkzeuge/unterlagen/render.py und en/tools/materials/render.py | 258 | Standardpalette mit Firmennamen (C-Stelle) |
| de/skills/pr-review/references/prueffaelle.md und en/skills/pr-review/references/test-cases.md | 8 | Produktname Botticelli und lokaler Repo-Ordnername als Prüffall (C-Stelle) |
| README.de.md, docs/architektur-bilder/README.md, docs/praesentation/build_diagram.py | 16, 5, 54 und 94 | Kern-Repo als privat beschrieben, es ist inzwischen öffentlich |

### Nicht geprüft

Bildinhalt der PNG-Dateien, Ausführung von Tests und Skripten (auch build_diagram.py und Renderer), der vollständige Inhalt des alten Commits e9c9133 außer seiner Skillliste, und Excalidraw-Dateien über `git grep` hinaus.
