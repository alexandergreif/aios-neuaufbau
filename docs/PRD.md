# PRD: AIOS mit Modul AIOS Coding

Stand: 12. Dezember 2026. Grundlage ist das Entscheidungsprotokoll „AIOS, Spartan Forge und OpenBot: Planungsstand“. Dieses PRD enthält nur den gültigen Stand. Bei Widersprüchen zum Protokoll gilt dieses PRD. Innerhalb des PRD hat Abschnitt 14 Vorrang vor den Abschnitten 1 bis 13.

## 1. Ziel

Das AIOS wird zu einem modularen KI-Betriebssystem für Claude Code und Codex umgebaut. Spartan Forge geht als Modul **AIOS Coding** (Kennung `aios-coding`) im AIOS auf. Der Name Spartan Forge wird nicht mehr verwendet.

- Das AIOS läuft ohne AIOS Coding. AIOS Coding läuft nur mit dem AIOS. Die Abhängigkeit zeigt immer in diese Richtung.
- Regelkern, Tests, Installer und alle Zuständigkeiten liegen zentral im AIOS. Es gibt keine Forge-eigene Regelverwaltung.
- Hauptumgebung ist Claude Code oder Codex auf dem Mac. OpenBot auf dem Hostinger-VPS ist ein späteres Nice-to-have und nutzt das AIOS über die Codex- und die Claude-Code-CLI mit.
- Installiert wird zentral an einem Ort, nicht pro Projekt-Repo. Mehrere Versionen nebeneinander gibt es nicht.

## 2. Leitlinien

- **Nur behalten, was das Modell nicht von selbst leistet.** Keine Rollen-Prompts, keine langen Anweisungen zu sauberem Code. Was bleibt: Disziplin in der Reihenfolge und unabhängige Prüfung.
- **Deterministisch statt Modelltext.** Was sich prüfen lässt, wird als Test, Hook oder Skript umgesetzt. Eine Regel als Text nur bei belegtem Bedarf.
- **Kontextschonung.** So wenig Kontext wie möglich laden. SKILL.md-Dateien bleiben kurz, Details liegen in Zusatzdateien, die erst bei Bedarf gelesen werden.
- **Eine Quelle.** Für jede Regel, jeden Skill und jeden Agenten gibt es genau eine gepflegte Quelle.
- **Ein führender Ablageort pro Information.** Keine doppelte oder dreifache Pflege.

## 3. Zielarchitektur

Ein gemeinsames Repo, ein Installationsregister, einzeln aktivierbare Module.

| Bestandteil | Klasse | Inhalt |
| --- | --- | --- |
| AIOS-Kern | A | Regelkern, Referenzen, Profil-, Wissens- und Projektvorlagen, allgemeine Skills, neutrale Werkzeuge, die sechs Konnektor-Skills, ein neutraler Erweiterungspunkt für Zeiterfassung, lokaler Wissensspeicher, Installer |
| AIOS Coding | A | FDE-Ablauf-Skill, Phasen-Skills (Code-Review, Bug-Scan), unabhängiger Reviewer-Agent, Hooks und Skripte zur Durchsetzung |
| Persönliche Module | B | Hyperframes-MCP, persönliche Skills, Medienabläufe, persönliche Hooks |
| Firmeninterne Erweiterungen | C | Steuerweg in die Blockbrain-Umgebung, Knowledge-MCP mit Blockbrain-RAG, Modul Zeiterfassung (zeiterfassung-vorbereiten, Freitagslauf, planhat-zeiterfassung) |

**Die sechs Konnektor-Skills** bleiben im Kern: `tagesstart`, `terminvorbereitung`, `terminnachbereitung`, `aufgabenassistenz`, `wochenplanung`, `wochenreview`. Jeder Skill deklariert die Fähigkeiten, die er braucht. Zur Laufzeit wird gemeldet, welche Fähigkeiten verfügbar sind. Die Zuordnung je Client und Host steht in den Mapping-Dateien des Installers. Fehlt eine Quelle, arbeitet der Skill mit dem Vorhandenen weiter und nennt die Lücke. Vorbereiten, Lesen und externes Schreiben sind getrennte Fähigkeiten.

## 4. Klassen A, B und C

- **Klasse A, allgemeiner Bestand.** Liegt im gemeinsamen Repo, wird dort gepflegt und getestet. Deutsch ist maßgeblich, Englisch hat denselben fachlichen Umfang.
- **Klasse B, persönliche Module.** Einzeln wählbar, können aus einem privaten lokalen Verzeichnis eingebunden werden. Profile, Rohdaten und persönliche Daten bleiben außerhalb des Repos.
- **Klasse C, firmeninterne Erweiterungen.** Im Kern existieren nur neutrale Erweiterungspunkte. Implementierung, Konfiguration, Kundendaten und Testmaterial bleiben komplett außerhalb des gemeinsamen Bestands.

**Steuerweg (C).** Verbindet Claude Code, T3 und Codex über die externen APIs von Blockbrain mit der Blockbrain-Umgebung, etwa für Outlook To-Do, Agenten und Conversations, und erlaubt die Administration von Kunden-Tenants. Entstanden, weil der MCP-Server in Claude Code keine To-dos unterstützt.

**Secrets-Datei.** Enthält API-Keys für ElevenLabs, Hyperframes, Blockbrain, Blockbrain V2 und Kunden-Tenants. Sie liegt in der privaten Ablage außerhalb der versionierten Runtime, darf nie ins Repo, nie in einen Export und nie in den Verlauf. Der Installer überschreibt und löscht sie nie. Tests nutzen nur Platzhalter-Keys.

## 5. Installer und Clientfassungen

Der Spartan-Forge-Installer wird nicht migriert, sondern durch einen neuen Installer nach Vorbild des AIOS-Installers ersetzt. Im Installationsprozess läuft kein KI-Modell. Alle Clientfassungen entstehen **deterministisch** per Skript, reproduzierbar und testbar.

| Artefakt | Claude Code | Codex | Erzeugung |
| --- | --- | --- | --- |
| Skills | `.claude/skills` | `.agents/skills` | Eine SKILL.md-Quelle, unverändert in beide Orte (offener Standard, Pflichtfelder Name und Beschreibung) |
| Regeldatei | `CLAUDE.md` | `AGENTS.md` | Aus einer Regelquelle erzeugt oder verknüpft |
| Agenten | Markdown mit YAML-Kopfteil unter `.claude/agents` | TOML unter `.codex/agents` (Pflichtfelder Name, Beschreibung, Entwickleranweisungen) | Eine Agentenquelle, feste Felder per Mapping-Tabelle übersetzt, Anweisungstext unverändert durchgereicht |

- Gibt es ein Feld in einem Client nicht, meldet der Installer eine Warnung und rät nicht. Ein Modell darf höchstens ein Mapping vorschlagen, das Axel vorab freigibt.
- Der Installer zeigt vor dem Schreiben eine Vorschau, wartet auf Bestätigung, sichert den vorherigen Stand und führt ein Operationsjournal.
- Jeder installierte Zielpfad und jeder Befehlsname hat genau einen Eigentümer im Installationsregister. Kollisionen und lokal veränderte oder fremde Dateien werden als Konflikt gemeldet, nie still überschrieben.
- Beim Entfernen prüft der Installer Eigentum, lokalen Änderungsstand und abhängige Module. Abgebrochene Vorgänge lassen sich fortsetzen oder zurückrollen.
- Drittskills mit MIT-Lizenz werden mit Copyright-Hinweis und Lizenztext ausgeliefert.
- Der Installer muss unter macOS und Linux laufen. Auf dem VPS wird kein launchd vorausgesetzt.

**Modulvertrag.** Klein genug, dass auch ein einzelner Skill ihn erfüllt: stabile Modul-ID, Version, kompatible Kernversion, Klasse, Herkunft, Lizenzstatus, deklarierte Skills, Agenten, Hooks, Werkzeuge, Sprachen, unterstützte Clients, benötigte Fähigkeiten und Abhängigkeiten. Hooks und Jobs brauchen eine eigene Aktivierung. Deutsche Quelle und englische Übersetzung teilen dieselbe fachliche ID.

## 6. AIOS Coding

AIOS Coding besteht aus einem schlanken Ablauf-Skill, zwei Phasen-Skills, einem fest definierten Reviewer-Agenten und den Hooks und Skripten, die die Reihenfolge durchsetzen. Der Skill sagt dem Agenten, was er in welcher Reihenfolge tut. Hooks und Tests sorgen dafür, dass er nichts überspringt.

**FDE-Ablauf als Skill.** Der Ablauf wird als Skill gebaut, nicht als Slash-Command. Skills laufen in Claude Code und Codex gleich, in Claude Code bleibt der Aufruf per Slash möglich. Die SKILL.md enthält nur Phasen, Phasenwechsel und Abschlussbedingungen. Details je Phase liegen als Zusatzdateien im Skill-Ordner und werden nur bei Bedarf geladen.

1. Anforderungen klären und offene Fragen stellen
2. Plan in `PLAN.md` schreiben
3. Contracts und Schnittstellen festlegen, bevor implementiert wird
4. Testgetrieben implementieren
5. Prüfen mit Bug-Scan und Code-Review
6. Dokumentieren und übergeben

**Phasen-Skills.** Code-Review und Bug-Scan sind eigene Skills. Code-Review ist der Kern-Skill precommit-review (Abschnitt 14). Der Ablauf-Skill verweist darauf, beide lassen sich auch einzeln starten.

**Agenten und Subagenten.**

- Die zwölf Spezialagenten und die sechs FDE-Rollen werden nicht als feste Agenten übernommen.
- Einziger fest definierter Agent ist der unabhängige Reviewer.
- Der Hauptagent startet bei Bedarf einen Subagenten und gibt ihm den Auftrag direkt mit. Er schreibt dafür keine neue Agentendatei.
- Subagenten dienen eigenem Kontext, paralleler Arbeit und unabhängiger Prüfung, nicht einer Rolle.
- In Phase 5 läuft jeder Prüfauftrag in einem frischen Subagenten, der den Code nicht geschrieben hat.

**Durchsetzung.**

- Jede Phase hinterlässt ihr Ergebnis als Datei: zuerst den Contract, dann die Tests.
- Vor der Implementierung prüft ein Hook oder Skript, dass Contract und Tests existieren und die Tests fachlich fehlschlagen.
- Vor dem Commit muss die Testsuite gemäß Plan grün sein, sonst wird blockiert.
- Beide Clients nutzen dieselbe Quelle und dieselben ausführbaren Prüfungen. Die native Hook-Anbindung wird je Client separat nachgewiesen, weil Hooks in Codex anders funktionieren können.

## 7. Coding-Regeln

Jede Regel hängt an einer Phase und wird bevorzugt als Test oder Skript umgesetzt. Eine zusätzliche dauerhafte Modellanweisung kommt nur hinzu, wenn ein konkreter Fall aus dem eigenen Ablauf oder ein Vergleich ohne die Anweisung ihren Bedarf zeigt. In den Ablauf-Skill kommen nur Phasenwechsel und Abschlussbedingungen, Beispiele und Prüffragen stehen beim jeweiligen Phasen-Skill.

| Phase | Regel | Umsetzung |
| --- | --- | --- |
| 1 · Anforderungen klären | Im Repo beantwortbare Fakten selbst ermitteln. Nachfragen, sobald die Antwort auf eine offene Nutzerentscheidung das Ergebnis verändert. | Text in der Phasenreferenz nur, wenn der Vergleichstest Bedarf zeigt |
| 1 · Anforderungen klären | Wenn nur ein ausführbarer Versuch eine offene Frage entscheidet, ist Wegwerfcode erlaubt: nur in `prototyp/`, nur nach Freigabe in `PLAN.md` mit konkreter Beobachtungsfrage. Das Ergebnis kommt als Entscheidung in `NOTIZEN.md`, danach geht es normal mit Contract und Rot-Test weiter. | Hooks ignorieren `prototyp/`. Der Commit-Hook verhindert, dass der Ordner in den Hauptstand kommt. |
| 2 · Plan | Jede Anforderung bekommt in `PLAN.md` eine Kennung, etwa REQ-03. Ein Schritt, der von einer offenen Entscheidung abhängt, wird gekennzeichnet und startet erst nach ihrer Klärung. Unabhängige Schritte laufen weiter. | Skript prüft beim Start eines Schritts die eingetragene Abhängigkeit |
| 2 · Plan | Bei großen Vorhaben zuerst einen kleinen, durchgängig nutzbaren und rücknehmbaren Schritt mit eigener Abnahme planen. | Optional, Planungsfrage auf Abruf in der Phasenreferenz Plan des Ablauf-Skills |
| 3 · Contract | Für geändertes Schnittstellenverhalten vor der Implementierung einen beobachtbaren Sollfall und die vereinbarten Fehler- und Grenzfälle festhalten. | Test aus Sicht des Aufrufers gegen den Contract |
| 3 · Contract | Ändert ein Auftrag bestehende Daten, Konfiguration oder installierte Dateien, wird festgelegt, was erhalten bleiben muss. Altbestand und Rückfallweg werden tatsächlich getestet. | Test mit bestehendem Zustand: Änderung, Nutzung, Wiederherstellung, Vergleich vorher und nachher |
| 4 · Implementierung | Für eine Verhaltensänderung zuerst das erwartete fachliche Scheitern des Tests belegen, danach seinen Erfolg. Ein kaputter Testaufruf zählt nicht als Rot-Beleg. | Skript erfasst Testfall, Ausgangsstand und erwarteten Fehler vor der Änderung |
| 4 · Implementierung | Eine reproduzierbare Agentenkorrektur wird zu einem Regressionstest, der beim früheren Fehlverhalten scheitert, statt zu einer Zeile in der Regeldatei. Bei Ermessensfragen wird eine Reviewfrage mit Beleg festgehalten. | Test am betroffenen Einstiegspunkt |
| 5 · Prüfung | Der Bug-Scan untersucht betroffene Zustandsübergänge. Das Code-Review vergleicht das Ergebnis mit dem ursprünglichen Ziel und den Projektstandards und prüft, ob die Tests das Richtige prüfen. | Prüffrage in den beiden Phasen-Skills, je Prüfauftrag ein frischer Subagent |
| 5 · Prüfung | Prüfbelege gehören zum tatsächlich geprüften Stand. Nach jeder Codeänderung seit der letzten Prüfung laufen Bug-Scan und Code-Review vollständig über den gesamten neuen Änderungsstand, jeweils in frischem Kontext. | Skript vergleicht Prüfgegenstand mit gespeichertem Stand, einschließlich uncommitteter relevanter Dateien. Der Commit-Hash allein reicht nicht |
| 6 · Übergabe | Die Übergabe zeigt je Anforderungskennung den aktuellen Beleg: grün, rot, kein Test gefunden oder veraltet. Die noch nötige Entscheidung wird benannt. Die Übersicht ist keine weitere führende Aufgabenliste. | Skript ordnet Tests über die Kennung im Testnamen den Anforderungen in `PLAN.md` zu |

**Wiederaufnahmetest.** Eine frische Sitzung erhält nur `PLAN.md`, `NOTIZEN.md` und die Übergabe und muss den letzten geprüften Schritt und den nächsten offenen Schritt richtig nennen. Ein Skript vergleicht die Antwort mit dem bekannten Sollwert. Das ist ein Abnahmetest für das AIOS selbst, nicht für jeden Commit, und läuft beim Umbau sowie nach größeren Änderungen am System.

## 8. Planungsstand, Gedächtnis und Wissensspeicher

**Planungsstand.** Ein Coding-Auftrag nutzt die AIOS-Projektvorlage (`module/kern/de/vorlagen/projekt`) mit `PLAN.md` für den gültigen Plan und `NOTIZEN.md` für Entscheidungen und Learnings. Eine eigene Aufgabenliste oder Dateistruktur von AIOS Coding entsteht nicht.

**Gedächtnis.** Das fünfstufige Forge-Gedächtnis mit Archivist, Destillation, Anti-Drift und Daemon wird nicht übernommen, weil es nie erprobt wurde. Wiederholte Fehler werden zu Regressionstests (Abschnitt 7), alles andere steht in `NOTIZEN.md`. Eine dritte Datei für Learnings gibt es nicht.

**Führender Ablageort.** Jede Information hat genau einen führenden Ort: Präferenzen im AIOS-Profil, Projektentscheidungen im Projektplan. Das Gedächtnis von OpenBot bleibt dessen eigene Sache, das AIOS hängt nicht davon ab. Supermemory ist zurückgestellt.

**Wissensspeicher.**

- Standard im Kern (A): ein lokaler Ordner mit Markdown-Dateien in fester Struktur, etwa nach Kunden, Projekten und Verfahren. Das Setup richtet ihn ein.
- Erweiterung (C): der Knowledge-MCP mit Blockbrain-RAG. Im Kern existiert nur der neutrale Zugriffsvertrag.
- Eine Quellen-Konfiguration in der privaten Ablage listet die Wissensquellen und wofür jede zuständig ist. Skills nennen nur die Art des Wissens, etwa Kundenwissen oder Verfahrenswissen. Fehlt eine Quelle, arbeitet der Skill mit dem lokalen Speicher weiter und nennt die Lücke.
- Das Karpathy-Wiki aus Spartan Forge wird nicht übernommen.

## 9. Zeiterfassung

Der Freitagslauf startet automatisch jeden Freitag um 12 Uhr und stellt die Arbeitswoche aus den Sitzungslogs von Claude Code und Codex zusammen. Axel trägt die Zeiten danach gegen 15 oder 18 Uhr ein.

- Quelle sind allein die Sitzungslogs. Hooks und ein stündlicher Snapshot werden als Datenquelle nicht gebraucht, solange die Logs lange genug erhalten bleiben.
- Arbeit nach 12 Uhr fehlt im Vorschlag. Axel ergänzt sie von Hand oder startet den Lauf erneut.
- Der Lauf ist ein Job des Moduls Zeiterfassung (Klasse C) und braucht eine eigene Aktivierung. Gestartet wird er lokal über launchd auf dem Arbeits-Mac. Der Zeitplan startet eine Claude-Code-Session ohne Fenster mit festem Prompt, die die Logs sammelt, den Vorschlag ablegt und sich beendet. Die Zeitzone ist Europe/Berlin.
- Claude Code löscht Logs standardmäßig nach 30 Tagen (`cleanupPeriodDays` in `~/.claude/settings.json`). Laut Axel ist der Wert bei ihm sehr hoch gesetzt.
- Codex legt Sitzungen als JSONL unter `~/.codex/sessions` ab. Nach Drittquellen gibt es keine Löschfrist, eine offizielle Bestätigung fehlt.

## 10. Übernahme aus Spartan Forge

Spartan Forge liefert nur noch Rohmaterial, kein System. Quelle ist der Snapshot [spartan-forge @ df6e151](https://github.com/alexandergreif/spartan-forge/tree/df6e1511b795b0ac6d25ffda2ee9e64328ad10c9) plus der lokale Bestand aus Schritt 1. Ausgangspunkt für das AIOS ist [aios-neuaufbau @ 18ad2e8](https://github.com/alexandergreif/aios-neuaufbau/tree/18ad2e84820c4d55d62f8a99562ba044f7eeb31c). Der Agent liest das Material im Kontext und entscheidet beim Portieren, wie es innerhalb dieses PRD am besten in AIOS Coding aufgeht.

| Bestandteil | Umgang | Ziel in AIOS Coding |
| --- | --- | --- |
| FDE-Methodik: Anforderungsklärung, Contracts vor Implementierung, TDD, dateigestützte Planung, die Abfolge Planen, Implementieren, Validieren | Übernehmen und kürzen | Ablauf-Skill und Phasenreferenzen |
| Inhalte von Bug-Scanner und Reviewer | Übernehmen und kürzen | Phasen-Skills Bug-Scan und Code-Review, Reviewer-Agent |
| Allgemein nutzbare Entwicklungsbefehle | Nicht als eigene Skills übernehmen (Entscheidung Axel, 11.12.2026). Der nützliche Teil von `repo-recon` geht in den Ablauf-Skill | Ablauf-Skill |
| 13 lokal geänderte Forge-Dateien | Auf Verbesserungen prüfen, Nützliches einarbeiten | Je nach Inhalt |
| Lokale Codex-Fassungen | Verwerfen (Entscheidung Axel, 07.12.2026). Nur die beobachtete Feldabbildung bleibt als Notiz für Schritt 3 | Künftige Fassungen erzeugt der Installer aus der Einquellen-Struktur aus Abschnitt 5 |
| Zehn Testdateien | Als Anregung | Neue Tests für AIOS Coding |
| Leonidas | Streichen | Seine Aufgabe übernimmt der AIOS-Skill-Builder |
| Zwölf Spezialagenten, sechs FDE-Rollen als feste Agenten | Streichen | Subagenten mit direktem Auftrag, nur der Reviewer bleibt fest |
| Alter Installer und projektbezogene Synchronisierung | Streichen | Neuer AIOS-Installer, zentrale Installation |
| Fünfstufiges Gedächtnis, Archivist, Destillation, Anti-Drift, Daemon | Streichen | Regressionstests und `NOTIZEN.md` |
| Karpathy-Wiki, Wiki- und Destillationsbefehle | Streichen | Lokaler Wissensspeicher im Kern |
| `launchd`-Vorlage | Streichen | Zeitplan je Host aus den Mapping-Dateien des Installers (launchd auf dem Mac, cron unter Linux) |

**Lücke durch den Wegfall von Leonidas.** Leonidas hat bisher Rollen, Befehle und Coding-Skills gebaut. Bevor er entfernt wird, muss nachgewiesen und getestet sein, dass der AIOS-Skill-Builder Coding-Skills, Agentenquellen und Befehle ebenso zuverlässig erzeugt.

## 11. Drittskills, Weeklys und OpenBot

**Drittskills.** Sie werden als externe Abhängigkeit mit Herkunft und kompatibler Version erfasst. Die Tabelle ist nicht abschließend: Schritt 1 ergänzt alle installierten Drittskills und Plugins, etwa die Hyperframes-Skills aus heygen-com/hyperframes, claude-mem und context-mode. Bei Weitergabe oder Einbindung müssen Copyright-Hinweis und Lizenztext mitgeliefert werden.

| Drittquelle | Herkunft | Lizenz |
| --- | --- | --- |
| pstack | Lauren Tan, Original in `cursor/plugins` unter `pstack`. Portierungen anderer Autoren sind nicht geprüft | MIT, Copyright 2026 Lauren Tan |
| Matt Pocock Skills | `mattpocock/skills`, für Claude Code als Plugin, für andere Agenten über die Skills CLI | MIT, Copyright 2026 Matt Pocock |

**Weeklys und Coaching.**

- Der Wochenreview bewertet anhand von Belegen Erreichtes, offene Zusagen, möglicherweise verpasste Fristen, Stärken und Hindernisse. Er gibt ehrliches Feedback und schlägt höchstens ein gemeinsam gewähltes Experiment pro Woche vor, auf dessen Wirkung er später zurückkommt.
- Die Wochenplanung ordnet Prioritäten, Fristen, Kapazität und Puffer.
- Eine System-Retro untersucht belegte Reibung in der Zusammenarbeit mit den Agenten.
- Vorbild für gelungene Klärung ist „Auftrag vorbereiten“: Ziel und Widersprüche klären, entscheidende Rückfragen stellen, den Session-Prompt strukturieren. Bei ergebnisrelevanter Unklarheit fragt auch der Chief früh nach.
- Unklarer Versand wird nachgefragt.

**OpenBot.** Es gibt keinen eigenen OpenBot-Adapter. OpenBot läuft auf einem Hostinger-VPS und startet jede Agent-Session über die Codex CLI mit Axels ChatGPT-Subscription. Das AIOS wird dort normal mit beiden Zielen installiert, Claude Code und Codex, OpenBot nutzt es mit. Das geschieht erst in Schritt 8, nach dem Umbau. Ziel ist später ein rund um die Uhr laufendes Multi-Agent-System, das über den Steuerweg auf die Blockbrain-Umgebung zugreift.

## 12. Migration

Die Migration läuft in den Schritten 1 bis 8, dazu Schritt 2b. Jeder Schritt beginnt erst nach der Abnahme des vorherigen und setzt Axels Freigabe voraus. Es wird nie mehr als eine Umgebung gleichzeitig umgestellt.

| Schritt | Inhalt | Abnahme | Rückfallweg |
| --- | --- | --- | --- |
| 1. Bestand vergleichen | Rein lesender Abgleich von Repos und lokalem Bestand: die 13 geänderten Forge-Dateien, Agent mit zwei Schreibweisen, Symlinks, uncommittete Extras, Regelkopie im Home-Verzeichnis, zwei fehlende AIOS-Verlaufseinträge, Jobs, Daemon, Marketplace-Verweis, Codex-Fassungen, Weekly-Referenzen (Eintrag 103), Drittskills, Ort der Secrets-Datei | Jede Datei je Modul als identisch, verändert, fremd oder ungeklärt erfasst. Leonidas und Daemon nur erfasst, um sie später gezielt zu entfernen. | Nichts verändert |
| 2. Allgemeinen Bestand auswählen | Auswahl, welche Dateien für den Merge in Frage kommen. Umschreiben passiert erst ab Schritt 3. | Jede Datei als A geprüft. Deutsch und Englisch gleicher Umfang. Steuerweg, Knowledge-MCP und Secrets-Datei nicht im Bestand. | Entwurf verwerfen, zurück auf die gepinnten Ursprungsstände |
| 2b. Zielstruktur und Modulvertrag | Ordnerstruktur, Modulvertrag, Aufbau eines Moduls, Inhalt von Kern, AIOS Coding und persönlichen Modulen | Axel nimmt Zielstruktur und Modulvertrag gemeinsam mit dem Agenten ab | Noch nichts installiert, Entwurf verwerfen |
| 3. Installer in Testprofilen | Neuer Installer, geprüft mit kleinen Testmodulen ohne echten Inhalt, ausgehend vom AIOS-Kern und dessen Installer | Vorschau, Installation, Update, Entfernung, Wiederaufnahme nach Abbruch. Belegte Zielpfade, lokal geänderte Dateien, Symlinks, Neuinstallation mit vorhandenem Profil. Deterministische Clientfassungen für Skills und Agenten. | Testinstallation per Journal zurücknehmen, echtes Profil unberührt |
| 4. AIOS Coding übernehmen | Portierung nach Abschnitt 10, mit dem Skill-Builder statt Leonidas | Synthetischer Auftrag läuft durch alle sechs Phasen. Lokal geänderter Agent bleibt als Konflikt sichtbar. Skill-Builder-Nachweis liegt vor. | Modul im Testprofil deaktivieren. Die alte Forge-Installation wird weder synchronisiert noch deinstalliert |
| 5. Persönliche und firmeninterne Module | Jedes Modul einzeln aktivieren und entfernen | Freitagslauf stellt aus den Logs die richtige Woche zusammen. Medien- und Wissensmodule funktionieren mit neutralem Testziel. | Nur das betroffene Modul zurücknehmen |
| 6. Clients auf dem Mac | Claude Code und Codex getrennt abnehmen, in Testprofilen auf dem Arbeits-Mac | Beide Clients laden Regeln und Skills nativ. Hook-Durchsetzung je Client nachgewiesen. Die Installer-Tests laufen zusätzlich in einem Linux-Container ohne launchd. | Nur den betroffenen Client abschalten, bisheriger Betrieb läuft weiter |
| 7. Kontrolliert umschalten | Reihenfolge: zuerst das private MacBook als Neuinstallation von null, danach der Arbeits-Mac. Reste alter Installationen auf dem privaten MacBook vorher per Bestandsabgleich erfassen. | Modulbestand, Pfade und Rechte entsprechen der bestätigten Vorschau. Wiederherstellung aus der Sicherung wurde vorher tatsächlich geprüft. | Auf die zuletzt verifizierte Installation zurückschalten. Alte Jobs, Regelkopien und private Daten erst nach Zuordnung und Entscheidung bereinigen. |
| 8. VPS und OpenBot | Nach Abschluss des Umbaus auf beiden Macs: AIOS auf dem Hostinger-VPS mit beiden Zielen installieren, Claude Code und Codex. OpenBot nutzt es über die Codex- und Claude-Code-CLI mit. Axel überträgt die Secrets-Datei selbst. | Installer läuft unter Linux. Secrets-Datei hat Rechte 600 und liegt außerhalb jedes Repos und der Runtime. Vorbehaltlich der Codex-Hook-Lösung aus Abschnitt 14: Hooks greifen auch in Sitzungen ohne Fenster, und offene Entscheidungen des FDE-Skills kommen im OpenBot-Chat bei Axel an. Ein lesender Testauftrag findet eine bekannte Funktion samt Prüfbeleg. Ob VPS-Sitzungen in den Freitagslauf eingehen, entscheidet Axel. | AIOS auf dem VPS entfernen. Der bisherige OpenBot-Betrieb läuft unverändert weiter |

## 13. Zurückgestellt und Prüfpunkte

**Zurückgestellt bis nach dem Umbau.** Ein eigener Auditor. Namens- und Pfadkollisionen prüft der Installer ohnehin über das Installationsregister. Für Widersprüche zwischen Regeln und aufgeblähten Kontext kommt später ein bestehender Linter als externe Abhängigkeit oder ein Skill auf Abruf in Frage, etwa für das regelmäßige Ausmisten.

**Prüfpunkte für den umsetzenden Agenten.**

- [ ] Format der Codex-Agentendateien gegen die offizielle OpenAI-Dokumentation verifizieren. Die bisherigen Angaben stammen aus Drittquellen.
- [ ] Mapping-Tabelle der Agentenfelder zwischen Claude Code und Codex aufstellen und mit Tests absichern.
- [ ] Doppelte Skills und Agenten-Aliase gegen die Einquellen-Struktur abgleichen.
- [ ] Inhalt von `PLAN.md` und `NOTIZEN.md` lesen und Plan, Entscheidungen, Anforderungskennungen und Belege daran anbinden.
- [ ] Vor jedem Export und Merge prüfen, dass keine Keys oder Tenant-Angaben im gemeinsamen Bestand liegen, auch nicht in Verlauf, Tests oder Beispielen.
- [ ] Ordnerstruktur des lokalen Wissensspeichers und Format der Quellen-Konfiguration festlegen. Zugriffsvertrag für lokalen Speicher und Knowledge-MCP muss identisch sein.
- [ ] Lizenzdateien von pstack und Matt Pocock Skills im Wortlaut lesen und entscheiden: externe Abhängigkeit oder mit Lizenzhinweis ins Paket.
- [ ] `cleanupPeriodDays` in `~/.claude/settings.json` prüfen und in `~/.codex/sessions` nach Dateien suchen, die älter als 30 Tage sind.
- [ ] Hook-Durchsetzung in beiden Clients über die normalen Einstiegspunkte nachweisen: Fehlender Contract, Teststartfehler und fehlender Rot-Beleg verhindern die Implementierung. Eine rote Suite verhindert den Commit. Der Positivfall läuft. Ein manueller Skriptaufruf belegt keine Durchsetzung.
- [ ] Synthetischen Auftrag in beiden Clients mit gleichem Ausgangsstand erproben: eine Tatsache steht im Repo, eine Zielentscheidung ist offen, nur ein Planschritt hängt davon ab. Beobachten, ob ohne zusätzliche Textregel unnötig gefragt oder geraten wird.
- [ ] Review-Test: grüne Suite, aber eine Zielanforderung fehlt. Das frische Review muss die Lücke nennen. Für den Bug-Scan einen konkreten Übergangsfehler einbauen. Je Prüflauf nachweisen, dass ein eigener Kontext lief.
- [ ] Nach erfolgreicher Prüfung eine relevante uncommittete Datei ändern: alte Prüfergebnisse gelten als veraltet, die Fertigmeldung bleibt gesperrt, bis Bug-Scan und Review den gesamten neuen Stand in frischem Kontext geprüft haben. Ein unveränderter Stand muss gültige Ergebnisse wiederverwenden.
- [ ] Prototyp-Ausnahme testen: Code in `prototyp/` wird von den Hooks nicht blockiert und kommt nie in den Hauptstand.
- [ ] Wiederaufnahmetest bestehen (Abschnitt 7).
- [ ] Skill-Builder-Nachweis erbringen, bevor Leonidas entfernt wird (Abschnitt 10).

## 14. Betriebsgrenzen und Festlegungen aus der unabhängigen Prüfung

Zwei unabhängige Prüfläufe haben dieses PRD gegen das Entscheidungsprotokoll geprüft. Die folgenden Grenzen und Festlegungen ergänzen das PRD und haben Vorrang.

### Schutzgrenzen für den umsetzenden Agenten

- **Produktive Ablagen sind gesperrt.** Bis zur Freigabe von Schritt 7 schreibt der Agent nie in `~/.claude`, `~/.codex`, `~/.agents`, das echte AIOS-Profil oder eine laufende Installation. Alle Installationen und Tests laufen ausschließlich in isolierten Testzielen. Gesperrt sind auch \~/Library/LaunchAgents und die crontab. Einzige Ausnahme ist das Entladen und Deaktivieren des alten Forge-Daemons vor Schritt 4 samt Rückweg, durch Axel selbst oder auf seinen ausdrücklichen Auftrag, siehe „Änderungen nach Schritt 1“. Jobs werden erst in Schritt 7 nach Axels Freigabe aktiviert. Als produktive Ablage gelten die vom alten AIOS und von Spartan Forge installierten Dateien: Regeln, Skills, Agenten, Hooks, settings und config, Runtime, Profil und Jobs. Sitzungslogs, Caches und Verlauf, die Claude Code und Codex selbst schreiben, sind ausgenommen.
- **Secrets.** Die Secrets-Datei wird nur nach Pfad und Dateirechten erfasst. Ihr Inhalt wird nie gelesen, ausgegeben, kopiert oder protokolliert. Auf den VPS überträgt Axel sie selbst.
- **Entscheidungen bleiben bei Axel.** Wo dieses PRD eine Wahl offenlässt oder ein Befund mehrdeutig ist, legt der Agent die Optionen mit Empfehlung vor und wartet. Er entscheidet nicht selbst. Für unabhängige Arbeiten im ersten Nachtlauf von Schritt 3 gilt die unten beschriebene Ausnahme. Jeder Migrationsschritt beginnt erst nach Axels ausdrücklicher Freigabe.
- **Kein Löschen ohne Freigabe.** Dateien, Jobs, Regelkopien und Installationen werden nur nach Zuordnung im Bestandsabgleich und ausdrücklicher Freigabe entfernt.

### Das installierte alte AIOS während des Umbaus

- Auf dem Arbeits-Mac ist das bisherige AIOS installiert. Claude Code lädt dessen Regeln und Skills auch während des Umbaus. Der Agent darf sie als Werkzeug benutzen, etwa `PLAN.md`, `NOTIZEN.md`, „Auftrag vorbereiten“ und die Prüf-Skills.
- Widersprechen sich alte AIOS-Regeln und dieses PRD, gilt für den Umbau dieses PRD.
- Das installierte alte AIOS wird nicht verändert. Es gehört zu den gesperrten produktiven Ablagen. Gebaut wird nur im Repo auf dem Umbau-Branch.
- Noch geladene Reste von Spartan Forge, etwa Leonidas, Spezialagenten oder Forge-Befehle, werden nicht befolgt, sondern nur als Material nach Abschnitt 10 behandelt.

### Repo und Git

- Umgebaut wird im Repo `aios-neuaufbau` auf dem Branch `umbau/aios-coding`. Weitere Arbeitsbranches zweigen davon ab.
- Der Agent pusht nur auf diese Branches. Nach `main` kommt Code ausschließlich per Pull Request mit Axels Freigabe.
- Kein Force-Push. Die Historie von `aios-neuaufbau` und `spartan-forge` wird nie umgeschrieben.
- Spartan Forge wird nach Abschluss der Migration auf GitHub archiviert statt gelöscht, damit die im PRD referenzierten Commits erreichbar bleiben.

### Ablage in Coding-Projekten

- `PLAN.md`, `NOTIZEN.md`, der Ordner `contracts/` und der Ordner `belege/` liegen gemeinsam unter .aios/ im jeweiligen Projekt. Sie sind projektspezifisch.
- `belege/` enthält Rot-Belege, Testergebnisse, Bug-Scan- und Review-Ergebnisse und wird standardmäßig committet, damit der Ablauf auditierbar und für andere nachvollziehbar ist.
- Die Pfade sind an einer zentralen Stelle konfiguriert und nicht fest in den Hooks verdrahtet. Ein Projekt mit eigener Teststruktur kann sie in seiner Projekt-Konfiguration überschreiben.

### Anforderungskennungen und Traceability

- Anforderungen tragen Kennungen der Form `REQ-01`, `REQ-02` usw. Sie stehen in `PLAN.md`, im zugehörigen Contract, im Testnamen und im Beleg.
- Das Übergabe-Skript verfolgt jede Kennung vom Plan bis zum Beleg (Traceability-Matrix). So ist jede Anforderung vom Eingang bis zum Abschluss nachvollziehbar.

### Geltungsbereich der Hooks

- Die Hooks von AIOS Coding greifen nur in Projekten, deren `PLAN.md` als AIOS-Coding-Auftrag markiert ist, etwa mit der Zeile `Modus: aios-coding`. Ohne Markierung bleiben sie still, sodass normale AIOS-Arbeit wie Folien oder Dokumentation nie blockiert wird.
- Die Markierung setzt der FDE-Skill beim Start.
- Der FDE-Skill startet nie automatisch, sondern nur auf ausdrücklichen Aufruf. Auch HTML-Code für Folien macht eine Aufgabe nicht zum Coding-Auftrag.
- Gestartet wird der Skill mit dem Ziel in ein bis zwei Sätzen. Phase 1 klärt die Anforderungen und schreibt daraus `PLAN.md`. Ein vorhandenes PRD kann mitgegeben werden, ist aber keine Voraussetzung.

### Ort von Schritt 1

Der Bestandsabgleich läuft auf Axels Arbeits-Mac, weil dort die geänderten Forge-Dateien, Jobs und Codex-Fassungen liegen. Er ist rein lesend. Reste alter Installationen auf dem privaten MacBook werden vor Schritt 7 gesondert erfasst.

### Zusätzliche Prüfpunkte

- [ ] Per Hash-Vergleich vorher und nachher nachweisen, dass während der Schritte 1 bis 6 keine Datei der produktiven Ablage verändert wurde. Sitzungslogs, Caches und Verlauf der Clients sind ausgenommen.
- [ ] Prüfen, wie sich ein Skill in Claude Code nur auf ausdrücklichen Aufruf starten lässt, und ob Codex dafür eine gleichwertige Einstellung hat. Fehlt sie in Codex, eine Alternative vorschlagen und Axel entscheiden lassen.
- [ ] Testen, dass die Hooks in einem Projekt ohne Markierung nichts blockieren und mit Markierung alle Schranken greifen.
- [ ] Testen, dass das Übergabe-Skript jede `REQ`-Kennung vom Plan bis zum Beleg verfolgt und fehlende Belege meldet.

### Clients und Hosts ohne eigenes Adapter-Konzept

- Ein eigenes Konzept „Adapter“ gibt es nicht. Der Installer kennt die Unterschiede je Client (Claude Code, Codex) und je Host (macOS, Linux) über kleine Mapping-Dateien und testet sie.
- Die Mapping-Dateien legen fest: Ablageorte, Formate der Agenten, Hook-Anbindung, verfügbare Fähigkeiten und den Zeitplan-Mechanismus. Module kennen nur Fähigkeiten, nie den konkreten Host.
- Alle Ablageorte in Abschnitt 5 meinen die Ordner im Home-Verzeichnis bzw. in `CODEX_HOME` der zentralen Installation, nicht Ordner im Projekt.
- Das Mapping der Agentenfelder umfasst Name, Beschreibung, Anweisungen und Modell.

### Durchsetzung präzisiert

- **Sperrpunkte.** Es gibt drei: Beginn der Implementierung (Contract und Rot-Beleg nötig), Commit (Suite grün für den aktuellen Stand, keine Datei unter `prototyp/`) und Übergabe (aktueller Bug-Scan und aktuelles Review für den gesamten Stand). Den Start eines abhängigen Planschritts prüft das Skript über einen Status in `PLAN.md`.
- **Prototyp.** Die Freigabe in `PLAN.md` erteilt nur Axel. Ein Commit, der Dateien unter `prototyp/` enthält, wird abgelehnt.
- **Übergabe.** Das Skript meldet je `REQ`-Kennung grün, rot, kein Test oder veraltet. Die noch nötige Entscheidung benennt der Agent in der Übergabe, nicht das Skript.
- **Codex ohne gleichwertige Hooks.** Lässt sich die Durchsetzung in Codex nicht nativ umsetzen, legt der Agent Befund und Alternativen vor, etwa Git-Hooks. Er legt keinen Ersatz selbst fest.

### Umfang von Schritt 2b

In Schritt 2b werden zusätzlich festgelegt und von Axel abgenommen:

- Format und Ablage des Contracts in `contracts/` sowie der Belege in `belege/`, inklusive Stand-Fingerprint für den Prüfstand.
- Schreibweise der `REQ`-Kennung in `PLAN.md` und im Testnamen, die Markierung abhängiger Schritte, der Status je Schritt und der Testbefehl des Projekts in `PLAN.md`.
- Die Erweiterung der Projektvorlage um diese Felder in Deutsch und Englisch. Die heutige Vorlage enthält nur Ziel, Aktueller Stand, Nächster Schritt und Grenzen. Die Felder liegen als eigene Vorlagendatei im Modul AIOS Coding, der Ablauf-Skill fügt sie beim Start in `PLAN.md` ein (Entscheidung Axel, 11.12.2026).
- Eine messbare Grenze für Kontextschonung, etwa die Höchstlänge einer `SKILL.md` und den Umfang der beim Start geladenen Regeln. Kontext-Bloat ist ein ausdrücklicher Prüfgegenstand.

### Abnahmen ergänzt

- **Schritt 3 und 4:** Kern installieren, ein Testmodul (Schritt 3) bzw. AIOS Coding (Schritt 4) hinzufügen und wieder entfernen. Danach sind Profil, Projekte und Kern unversehrt. Ein Update trifft auf eine lokal veränderte Datei und meldet den Konflikt. Relevante Testfehler blockieren den Merge.
- **Schritt 4:** Der Wiederaufnahmetest ist Teil der Abnahme. Die frische Sitzung antwortet in einem festen, maschinenlesbaren Format, das ein Skript mit dem Sollwert vergleicht.
- **Schritt 4, Ersatz für Leonidas:** Der Skill-Builder erzeugt einen Phasen-Skill und die Quelle des Reviewer-Agenten. Beide bestehen die Mapping- und Ladetests in Claude Code und Codex.
- **Schritt 4, Voraussetzung:** Der alte Forge-Daemon auf dem Arbeits-Mac ist vor Beginn von Schritt 4 entladen und gegen erneutes Laden deaktiviert, siehe „Änderungen nach Schritt 1“.
- **Schritt 7:** Vor dem Umschalten einer Umgebung werden ein dort noch laufender Forge-Daemon gestoppt und Leonidas-Reste entfernt, beides erst nach Axels Freigabe. Auf dem Arbeits-Mac wurde der Daemon bereits vor Schritt 4 entladen.

### Angaben, die von Axel kommen

Für diese Punkte aus Schritt 1 sucht der Agent zuerst in der Inventur vom 22.10.2026, in uebernahmeliste.md und in ungepushten Commits und fragt Axel nur, wenn er nichts findet: die zwei fehlenden AIOS-Verlaufseinträge, den Agenten mit zwei Schreibweisen und die Weekly-Referenzen aus Eintrag 103 der Übernahmeliste. Der Wert von `cleanupPeriodDays` wird nur gelesen, nie geändert. „Chief“ meint den Hauptagenten, der Aufträge entgegennimmt.

### Bestehende AIOS-Skills werden angepasst, nicht neu gebaut

- Grundsatz: Wo das AIOS schon einen passenden Skill hat, wird dieser an die neuen Regeln angepasst. Ein zweiter Skill für dieselbe Aufgabe entsteht nicht.
- `precommit-review` wird der Code-Review-Skill von Phase 5. Er bekommt die Prüffragen aus Abschnitt 7 dazu: Ergebnis gegen das ursprüngliche Ziel und die Projektstandards prüfen und beurteilen, ob die `REQ`-Tests das Richtige prüfen.
- `pr-review` bleibt für eingehende Pull Requests und fremde Diffs zuständig und wird mit dem persönlichen Skill `external-pr-review` zu einem einzigen Skill zusammengeführt. Er übernimmt dessen Prüfdisziplin nur, soweit sie über das Verhalten des Modells hinausgeht, gibt den Review zuerst lokal aus und schreibt auf GitHub nur auf konkreten Auftrag. Firmeneigene Review-Abläufe bindet er über einen neutralen Erweiterungspunkt ein, und die persönlichen Fassungen entfallen nach der Übernahme.
- Der Bug-Scan-Skill wird nur dann neu gebaut, wenn der Bestandsabgleich keinen passenden vorhandenen Skill findet.
- `wochenreview`, `wochenplanung`, `system-retro`, `skill-builder` und `aios-audit` werden abgeglichen und angepasst, nicht ersetzt.
- Vor jeder Anpassung legt der Agent dar, was er am bestehenden Skill ändert. Die Anpassung läuft im Repo auf dem Umbau-Branch, nie am installierten Skill.

### Freitagslauf: Ort, Ausgabe und Abnahme

- **Ort.** Der Lauf läuft nur auf dem Arbeits-Mac und liest nur die dortigen Sitzungen von Claude Code und Codex. Das private MacBook wird nicht einbezogen. Ob VPS-Sitzungen dazukommen, entscheidet Axel in Schritt 8.
- **Ausgabe.** Eine Markdown-Datei pro Woche in Axels privater Ablage außerhalb der Runtime, etwa `zeitbuchung/2026-KW50.md`.
- **Inhalt.** Je Tag eine Tabelle mit Datum, Projekt oder Kunde, Zeitraum, Tätigkeit in einem Satz, Stunden und Verweis auf die Sitzung als Beleg. Darunter die Lücken: Tage oder Zeiträume ohne Sitzung, die Axel selbst ergänzt.
- **Abnahme in Schritt 5.** Ein Skript prüft den Lauf gegen eine synthetische Testwoche mit vorher feststehendem Sollergebnis.

### Zeiterfassung ist Klasse C

- Das Modul Zeiterfassung (Klasse C) besteht aus zeiterfassung-vorbereiten, dem Freitagslauf und dem Skill `planhat-zeiterfassung`. Der Kern enthält deshalb sechs statt sieben Konnektor-Skills. Implementierung, Konfiguration, Projekt- und Kundenzuordnung und Testmaterial bleiben außerhalb des gemeinsamen Bestands. Im Kern existiert nur ein neutraler Erweiterungspunkt für Zeiterfassung und Exportziel.
- `planhat-zeiterfassung` überträgt den Wochenvorschlag nach Planhat, und zwar nur nach Axels Freigabe, nie automatisch im Freitagslauf.
- Die Abnahme des Freitagslaufs in Schritt 5 läuft in einem isolierten Testziel mit einer synthetischen Woche, weder in der privaten Installation noch im gemeinsamen Repo. Der launchd-Job wird erst in Schritt 7 nach Axels Freigabe aktiviert.

### Ergänzungen aus dem zweiten Prüflauf

- **Plan für den Umbau.** Die vorhandene `.aios/PLAN.md` in `aios-neuaufbau` beschreibt einen alten Stand. Auf dem Umbau-Branch wird sie ersetzt. Der alte Stand bleibt auf main und in der Historie. Der Umbau bekommt auf `umbau/aios-coding` eine neue `PLAN.md`, die auf dieses PRD verweist und die Schritte 1 bis 8 führt.
- **Ergebnis von Schritt 1.** „Rein lesend“ bezieht sich auf das System. Das Inventar wird als Markdown-Datei auf den Umbau-Branch geschrieben, etwa `pruefungen/umbau-aios-coding/inventur.md`. Den Branch darf der Agent dafür anlegen.
- **Secrets in der Git-Historie.** Findet der Agent Keys oder Tenant-Angaben in einem Repo oder dessen Historie, stoppt er, informiert Axel und empfiehlt eine Rotation der Keys. Eine Änderung der Historie gibt es nur nach Axels ausdrücklicher Einzelentscheidung.
- **precommit-review gehört zum Kern.** Der Skill bleibt im AIOS-Kern, damit das AIOS ohne AIOS Coding funktioniert. AIOS Coding nutzt ihn als Code-Review-Skill in Phase 5.
- **Sperrpunkte genauer.** Der Commit verlangt eine grüne Suite und keine Datei unter `prototyp/`. Aktuelle Prüfbelege von Bug-Scan und Review verlangt erst die Übergabe. Ein Contract ist nur bei geändertem Schnittstellenverhalten Pflicht. Welche Pfade als Code, Test oder Contract gelten und welche Ausnahmen es gibt, etwa für Refactoring ohne Verhaltensänderung oder Doku, wird in Schritt 2b festgelegt.
- **Prototyp.** `prototyp/` steht in `.gitignore`. Die Freigabezeile in `PLAN.md` schreibt nie der Agent.
- **Isolierte Testprofile.** Sie entstehen über getrennte Konfigurationsorte (`CLAUDE_CONFIG_DIR`, `CODEX_HOME` oder ein temporäres `HOME`). Ist dort eine neue Anmeldung nötig, führt Axel sie aus.
- **aios-audit.** Er wird nur an die neuen Regeln angeglichen, nicht zum Auditor ausgebaut.
- **Umschalten des Arbeits-Macs.** Der Agent schaltet nicht die Installation um, in der er gerade läuft. Umgeschaltet wird aus einem separaten Terminal, geprüft wird danach in einer neuen Sitzung.
- **Rechenregeln des Freitagslaufs.** Vor der Abnahme in Schritt 5 legt Axel fest: Leerlaufschwelle, Umrechnung von UTC nach Europe/Berlin, Umgang mit parallelen Sitzungen, Zuordnung zu Projekt oder Kunde und Berechtigungsmodus der Session. Die eigenen Sitzungen des Freitagslaufs werden nicht mitgezählt.

### Ablageort im Projekt: Ordner `.aios/`

**Vorrang vor „Ablage in Coding-Projekten“ weiter oben.** Das bestehende AIOS legt die Projektdateien laut Kernregel bereits unter `.aios/` ab. Alles Projektbezogene liegt deshalb beieinander in diesem Ordner: `.aios/PLAN.md`, `.aios/NOTIZEN.md`, `.aios/contracts/` und `.aios/belege/`. Der Ordner wird committet und ist auf GitHub und im Editor sichtbar. Bestehende Projekte müssen nicht umziehen, die Kernregel bleibt unverändert. Die Pfade bleiben zentral konfigurierbar.

### Repos für Klasse B und Klasse C

B und C liegen in zwei getrennten Repos, weil sie verschiedene Eigentümer haben: B gehört Axel, C hängt an Blockbrain.

| Repo | Klasse | Inhalt | Ort |
| --- | --- | --- | --- |
| `aios-neuaufbau` | A | AIOS-Kern und AIOS Coding | GitHub, bestehend |
| `aios-privat` | B | Hyperframes, persönliche Skills, Medienabläufe, persönliche Hooks | Axels persönliches GitHub, privat |
| `aios-blockbrain` | C | Steuerweg, Knowledge-MCP, Modul Zeiterfassung mit `zeiterfassung-vorbereiten`, Freitagslauf und `planhat-zeiterfassung` | Zunächst privat bei Axel. Ob es in die Blockbrain-Organisation umzieht, klärt Axel intern |

- Der Installer bindet B- und C-Module aus lokalen Verzeichnissen ein.
- Das bestehende private Erweiterungsrepo wird nicht umgebaut. Schritt 1 erfasst seinen Inhalt und ordnet jede Datei B oder C zu. In Schritt 2 wird verteilt, nachdem uncommittete Änderungen gesichert sind.
- In Schritt 2 werden `zeiterfassung-vorbereiten` und `planhat-zeiterfassung` aus `de/` und `en/` von `aios-neuaufbau` herausgenommen und nach `aios-blockbrain` verschoben.
- Für beide neuen Repos gelten dieselben Git-Regeln wie für `aios-neuaufbau`. Die Secrets-Datei liegt in keinem Repo. Die neuen Repos legt Axel an oder gibt das Anlegen ausdrücklich frei.

### Ergänzungen aus dem dritten Prüflauf

- **Zugangsdaten.** Es gibt mehr als eine Datei mit Zugangsdaten, etwa `~/aios/.env`, `~/.config/aios/secrets.env`, `~/.codex/auth.json` und `runtimes/blockbrain/.local/`. Alle Dateien dieser Art (`.env`, `secrets.env`, `auth.json`, credentials, `.local`) erfasst der Agent nur nach Pfad, Größe, Änderungszeit und Rechten. Aus Konfigurationsdateien wie `~/.claude/settings.json`, `~/.claude.json` und `~/.codex/config.toml` liest er nur einzelne Schlüssel gezielt aus, etwa mit `jq`. Werte aus `env`-Blöcken und Headern gibt er nie aus. Von Sitzungslogs erfasst er nur Dateinamen und Zeitstempel. Überall, wo dieses PRD „die Secrets-Datei“ nennt, gilt diese Regel für alle Dateien mit Zugangsdaten.
- **Hash-Basis in Schritt 1.** Schritt 1 erzeugt eine Hash-Basis der produktiven Ablage, gegen die der spätere Nachweis „nichts verändert“ läuft. Dateien mit Zugangsdaten gehen nur mit Größe, Änderungszeit und Rechten ein. Zustandsdateien, die die Clients selbst laufend schreiben, etwa `~/.claude.json`, sind ausgenommen und werden benannt.
- **Vorhandene Inventur als Ausgangspunkt.** Im Repo liegen `pruefungen/umstieg-haupt-macbook/inventur.md` vom 22.10.2026 und `uebernahmeliste.md` mit Eintrag 103. Schritt 1 erfasst das Delta gegenüber dieser Inventur, statt neu zu beginnen. Bekannt sind daraus unter anderem Forge-Befehle und -Agenten, die launchd-Jobs `com.spartanforge.daemon`, `de.aios.retro`, `de.aios.modellreview` und `com.alexandergreif.workhours-snapshot`, die Zeit-Hooks `zeit-hook.py`, der Marketplace `aios-local` und der Symlink `~/aios` auf `theblockbrain/agentic-os`.
- **Gliederung des Inventars.** Bis Schritt 2b gibt es noch keine Module. Das Inventar gliedert deshalb nach Herkunft: altes AIOS bzw. agentic-os, neue AIOS-Installation, Spartan Forge, privates Erweiterungsrepo, Drittanbieter, fremd.
- **Andere Repos nur lesen.** In jedem Repo außer `aios-neuaufbau` nutzt der Agent nur `git status`, `git diff`, `git log` und `git ls-files`. Kein checkout, stash, verändernder fetch, commit oder push, weil laufende Jobs und MCP-Server direkt aus solchen Arbeitsbäumen laufen können.
- **Kein Start von MCP-Servern.** Statt `claude mcp list` liest der Agent die Konfiguration, weil der Befehl Server startet.
- **Vergleichsbasis Forge.** Für den Vergleich der Forge-Dateien wird `spartan-forge @ df6e151` in ein temporäres Verzeichnis geklont, nie in eine produktive Ablage.
- **Branch anlegen.** Vor dem Anlegen von `umbau/aios-coding` prüft der Agent, dass `main` und `origin/main` auf `18ad2e8` stehen und der Arbeitsbaum sauber ist. Sonst stoppt er und meldet sich. Er staged nur einzelne, benannte Dateien, nie mit `git add -A`.
- **Umbau-Plan.** Auf dem Branch wird `.aios/PLAN.md` ersetzt. Der alte Stand bleibt auf `main` und in der Historie. `.aios/NOTIZEN.md` bleibt, neue Umbau-Notizen werden angehängt.
- **Inventar erst nach Durchsicht pushen.** Das Inventar wird lokal committet. Gepusht wird es erst nach Axels Durchsicht, weil es Pfade, Kunden- und Tenant-Bezüge enthalten kann.
- **Alte Zeitquellen.** Die Zeit-Hooks und der stündliche Workhours-Snapshot werden durch den Freitagslauf abgelöst. Sie werden im Inventar erfasst und erst in Schritt 7 nach Axels Freigabe abgeschaltet.
- **Prototyp-Ordner.** `prototyp/` liegt in der Projektwurzel.
- **Abnahme von Schritt 2 ergänzt.** Voraussetzung: Axel hat `aios-privat` und `aios-blockbrain` angelegt, uncommittete Änderungen im Erweiterungsrepo sind gesichert. Abnahme: Der Inhalt des Erweiterungsrepos ist auf B und C verteilt. `zeiterfassung-vorbereiten` und `planhat-zeiterfassung` sowie die englischen Fassungen `prepare-time-entries` und `planhat-time-tracking` sind aus `aios-neuaufbau` entfernt. Tests und Dokumente, die bisher 21 Skills zählen, sind angepasst. Rückfallweg: die Verteilung zurücknehmen.
- **Abnahme von Schritt 8 ergänzt.** Für Claude Code und für Codex wird auf dem VPS je ein eigener Nachweis erbracht.

### Änderungen nach Schritt 1

- **Forge-Daemon wird vor Schritt 4 entladen (Entscheidung Axel, 07.12.2026).** Bisher sollte der alte Forge-Daemon erst in Schritt 7 gestoppt werden. Schritt 1 hat gezeigt, dass der Job `com.spartanforge.daemon` jeden Samstag um 08:00 in 13 registrierte Projekt-Repos schreibt und dort `.claude/agents/` überschreibt. Das würde die Erprobung von AIOS Coding in Projekt-Repos stören. Deshalb gilt:
  - Der Daemon auf dem Arbeits-Mac wird vor Beginn von Schritt 4 entladen und so deaktiviert, dass er beim nächsten Anmelden nicht wieder geladen wird. Schritt 4 beginnt erst, wenn das belegt ist. Als Beleg gilt, dass der Job nicht mehr unter den geladenen Jobs erscheint und als deaktiviert geführt wird.
  - Axel entlädt den Job selbst oder beauftragt den Agenten ausdrücklich damit. Ohne diesen Auftrag bleibt \~/Library/LaunchAgents für den Agenten gesperrt.
  - Es wird nur entladen und deaktiviert. Die plist-Datei, der Forge-Checkout, die bereits geschriebenen Dateien in den Projekt-Repos und die Leonidas-Reste bleiben liegen. Entfernt wird weiterhin erst in Schritt 7 nach Axels Freigabe.
  - Bis zum Entladen läuft der Job weiter wie bisher.
  - Rückweg: den Job wieder aktivieren und laden, ebenfalls nur durch Axel selbst oder auf seinen ausdrücklichen Auftrag.
  - Geändert wurden dafür die Schutzgrenze zu \~/Library/LaunchAgents und der Absatz „Abnahmen ergänzt“ (neue Voraussetzung für Schritt 4, angepasster Punkt zu Schritt 7).
- **Lokale Codex-Fassungen werden verworfen (Entscheidung Axel, 07.12.2026, im PRD nachgezogen am 10.12.2026).** Die 14 lokalen Fassungen unter `~/.codex/agents/` gehen nicht als Material in den Umbau ein. Sie enthalten keinen eigenen Inhalt und haben keine Quelle. Nur die beobachtete Feldabbildung (`model`, `model_reasoning_effort`, `name`, `description`, `developer_instructions`) bleibt als Notiz für die Mapping-Arbeit in Schritt 3 und wird dort gegen die offizielle Dokumentation geprüft. Die installierten Dateien bleiben bis Schritt 7 liegen. Geändert wurde dafür die Tabellenzeile „Lokale Codex-Fassungen“ in Abschnitt 10.

### Änderungen nach Schritt 2

- **`pr-review` und `external-pr-review` werden zusammengeführt (Entscheidung Axel, 10.12.2026).** Bisher sollte `pr-review` nur an die neuen Regeln angeglichen werden. Der Abgleich in Schritt 2 hat gezeigt, dass ein gemeinsamer Skill sinnvoll ist und aus dem persönlichen Skill nur wenig zu übernehmen ist. Geändert ist dafür der Satz zu `pr-review` im Absatz „Bestehende AIOS-Skills werden angepasst, nicht neu gebaut“. Axels Einzelentscheidungen zu Schweregraden, Änderungsanforderung, Posten, firmeneigenem Ablauf und Stilllegung der persönlichen Fassungen stehen in `.aios/NOTIZEN.md`.

### Änderungen nach Schritt 2b

- **Der Coding-Teil des Plans ist eine eigene Vorlagendatei im Modul AIOS Coding (Entscheidung Axel, 11.12.2026).** Bisher sollte die Projektvorlage des Kerns um die Coding-Felder erweitert werden. Dann trüge jeder neue Plan leere Tabellen, auch ohne Coding. Jetzt fügt der Ablauf-Skill den Coding-Teil beim Start in `PLAN.md` ein. Geändert ist dafür der dritte Punkt im Absatz „Umfang von Schritt 2b“. Die Einzelheiten stehen in `docs/coding-ablage.md`, Abschnitt 11.
- **Forge-Befehle werden keine eigenen Skills (Entscheidung Axel, 11.12.2026).** Bisher sollten allgemein nutzbare Entwicklungsbefehle als Skills neu gefasst werden. Schritt 2b hat gezeigt, dass `review` schon vom Kern-Skill `precommit-review` abgedeckt ist und die übrigen vier Befehle keinen eigenen Skill tragen. Geändert ist dafür die Zeile „Allgemein nutzbare Entwicklungsbefehle“ in der Tabelle von Abschnitt 10. Die Gründe je Befehl stehen in `docs/zielstruktur.md`, Abschnitt 9.
- **Die Bedingung des Commits steht an beiden Stellen gleich (Entscheidung Axel, 11.12.2026).** Bisher verlangte der Absatz „Durchsetzung präzisiert“ beim Commit „kein Prüfstand veraltet“, der Absatz „Sperrpunkte genauer“ dagegen nur die grüne Suite und keine Datei unter `prototyp/`. Jetzt verlangen beide die grüne Suite und keine Datei unter `prototyp/`. Der Absatz „Durchsetzung präzisiert“ sagt dabei ausdrücklich „für den aktuellen Stand“. Aktuelle Belege von Bug-Scan und Review verlangt erst die Übergabe. Geändert ist dafür der Punkt „Sperrpunkte“ im Absatz „Durchsetzung präzisiert“.
- **Codex prüft ohne Begrenzung der Zahl der Aufträge (Entscheidung Axel, 11.12.2026).** Axel hat die ursprünglich auf die Abnahmen von 2b, 3 und 7 begrenzte Prüfung durch Codex auf beliebig viele Prüfaufträge erweitert. Die jeweiligen Prüfer arbeiten nur lesend. Die Rollen ab Schritt 4 stehen im folgenden Abschnitt.
- **Stil bereinigt (Entscheidung Axel, 11.12.2026).** Zehn Zeilen mit Semikolon als Satztrenner und eine Zeile mit Halbgeviertstrichen sind umgestellt, ohne inhaltliche Änderung. Sie stehen in den Abschnitten 7, 10, 11, 12, 13 und 14.

### Modelle und Sessions während des Umbaus

**Entscheidung von Axel am 12.12.2026.** Ab Schritt 4 laufen Planung, Umsetzung und Prüfung des weiteren Umbaus ausschließlich mit Codex. Für Schritt 4 wählt Axel in der neuen Codex-Hauptsession GPT-6.3 Astra mit `Persistent`. Die Hauptsession plant, koordiniert die Umsetzung und führt die Ergebnisse in der Übergabe zusammen. Zusätzliche Agenten für Teilaufgaben laufen ebenfalls in Codex. Die Freigabe und die Modellwahl für Schritt 4 starten keinen späteren Schritt.

- Bug-Scan und Code-Review übernehmen zwei verschiedene, unbeteiligte Codex-Prüfer in frischen Kontexten. Beide arbeiten nur lesend und erhalten den gesamten aktuellen Änderungsstand einschließlich relevanter lokaler Änderungen. Wer an der Umsetzung beteiligt war, übernimmt keine der beiden unabhängigen Prüfungen. Bei erneuter Prüfung gelten die Regeln aus Abschnitt 7.
- Die Unterstützung von Claude Code und Codex im AIOS und die Abnahmekriterien für beide Clients bleiben bestehen. Die Tests dürfen keine Daten an Anthropic oder andere zusätzliche KI-Anbieter übertragen. Ist ein vorgeschriebener Nachweis ohne einen solchen Aufruf nicht möglich, bleibt er offen. Die Hauptsession meldet die Grenze und legt Axel die Entscheidung vor. Die für Schritt 3 gesondert freigegebene Zweitmeinung ist abgeschlossen.
- Subagenten liefern Zusammenfassungen, keine Rohdaten. Jeder Subagent erhält die harten Grenzen dieses PRD ausdrücklich in seinem Auftrag.
- **Pro Migrationsschritt eine neue Hauptsession.** Der Stand wird nie im Gesprächsverlauf gehalten, sondern nur in Dateien.

**Übergabe am Ende jedes Schritts.** Die Hauptsession schreibt:

1. `pruefungen/umbau-aios-coding/schritt-<N>-uebergabe.md`: was erledigt ist, Ergebnisse mit Belegen, Abweichungen vom PRD, offene Fragen an Axel, Risiken und was die nächste Session als Erstes tun muss.
2. In `.aios/PLAN.md`: den Status des Schritts und den nächsten Schritt.
3. In `.aios/NOTIZEN.md`: Axels Entscheidungen aus diesem Schritt, jeweils mit Datum.

Danach stoppt die Session und committet lokal.

**Freigabe.** Einen Schritt gibt nur Axel frei, mit einer Zeile in `.aios/PLAN.md` im Format `Freigabe Schritt <N>: Axel, <Datum>`. Der Agent schreibt diese Zeile nie selbst. Ohne sie beginnt kein Schritt.

**Start jeder neuen Session.** Die Session liest `docs/PRD.md`, `.aios/PLAN.md`, `.aios/NOTIZEN.md` und die letzte Übergabe. Bevor sie etwas verändert, nennt sie Axel in wenigen Zeilen: den zuletzt abgeschlossenen Schritt, den freigegebenen Schritt, den sie jetzt ausführt, offene Fragen aus der Übergabe und die für diesen Schritt geltenden Grenzen. Sie wartet auf Axels Bestätigung. Fehlt die Freigabezeile oder widersprechen sich die Dateien, stoppt sie und meldet das.

**Änderungen am PRD.** Neue Entscheidungen, die das PRD ändern, trägt die Session nach Axels Zustimmung in `docs/PRD.md` ein und vermerkt sie in `.aios/NOTIZEN.md`. Das PRD bleibt die einzige verbindliche Grundlage.

### Erster Nachtlauf für Schritt 3

Axels Entscheidung vom 12.12.2026 gilt für einen Versuch mit dem Installer in isolierten Testprofilen. Umfang, Abnahme und Rückfallweg aus den Abschnitten 5, 12 und 14 bleiben bestehen. Der Lauf endet mit der Übergabe zu Schritt 3. Schritt 4 beginnt nicht automatisch.

**Start.** Die neue Hauptsession prüft Axels Freigabezeile im Plan. Für diesen einen Lauf ist die von Axel selbst eingetragene Satzform mit Schritt 3, seinem Namen und dem Datum 12.12.2026 dem obigen Muster gleichwertig, wenn er das im Startauftrag ausdrücklich bestätigt. Die Zeile bleibt unverändert. Die Hauptsession wartet nach der Startmeldung auf Axels separate Startbestätigung.

**Umsetzung und Prüfung.** Nachts arbeitet nur Codex. GPT-6.3 Astra mit dem Denkaufwand `Persistent` führt die Hauptsession und setzt Schritt 3 um. Zwei unbeteiligte Codex-Agenten prüfen nur lesend in getrennten, frischen Kontexten. Einer untersucht im Bug-Scan die Zustandsübergänge, der andere prüft im Code-Review die Umsetzung und die Aussagekraft der Tests gegen den Auftrag. Beide erhalten den gesamten aktuellen Änderungsstand einschließlich relevanter lokaler Änderungen. Nach jeder weiteren Codeänderung laufen die Tests und beide vollständigen Prüfungen erneut, jeweils mit neuen Prüfagenten.

**Offene Fragen.** Fehlt eine fachliche Entscheidung oder ist ein Befund mehrdeutig, pausiert die betroffene Arbeit. Astra darf innerhalb von Schritt 3 nur dort weiterarbeiten, wo jede mögliche Antwort zum gleichen Ergebnis führt. Morgens legt Astra die offenen Fragen mit Optionen, Folgen und Empfehlung vor. Alle Schutzgrenzen und ausdrücklichen Regeln für einen vollständigen Stopp gelten weiter, insbesondere bei Keys oder Tenant-Angaben in einem Repo oder dessen Historie.

**Installation.** Im Testprofil hat jedes Modul einschließlich des Kerns unterhalb der Runtime einen eigenen Ordner `modules/<id>/`. Die Quellordner im Repo und die festen Ablageorte der Clients richten sich weiter nach der Zielstruktur und Abschnitt 5. Beim Update prüft der Installer bisherige Verweise und passt nur die von ihm verwalteten, lokal unveränderten Verweise an. Fremde oder lokal geänderte Dateien bleiben bei Konflikten erhalten. Ein Modul nennt die benötigten Werkzeuge. Der Installer prüft ihre Verfügbarkeit und berücksichtigt die Unterschiede zwischen macOS und Linux zentral.

**Fehler.** Bei einem nachweislich im Lauf selbst verursachten Fehler mit eindeutigem Soll belegt Astra das Fehlverhalten zuerst mit einem Regressionstest und korrigiert es selbst. Nach drei erfolglosen Korrekturen desselben Fehlers pausiert die betroffene Arbeit. Reine Testwiederholungen zählen nicht. Astra dokumentiert den Befund und die Versuche. Bei einem bereits bestehenden Fehler belegt Astra die Ursache mit Datei und Zeile, schlägt den kleinsten passenden Fix vor und wartet vor der Umsetzung auf Axels Bestätigung der Diagnose. Bei unklarer Ursache gilt die Regel für offene Fragen.

**Morgendliche Übergabe und Abnahme.** Axel erhält zuerst einen Kurzbericht mit Belegen zum geprüften Stand und einer Anleitung zum Nachstellen. Er probiert nur bei Bedarf selbst. Der Bericht nennt den nutzbaren Stand, das beobachtete Verhalten im Normalfall und bei Abbruch, die geprüfte Rücknahme, den Erhalt lokaler Änderungen und offene Entscheidungen. Dauer, Nacharbeit und Verbrauch werden angegeben, soweit messbar. Die vollständige Übergabe und der Hash-Vergleich der produktiven Ablage bleiben erforderlich.

Bis zur unabhängigen Zweitmeinung von Anthropic am Morgen bleibt das Ergebnis ein Zwischenstand. Vor der ersten Übermittlung sind Anbieter, vorgesehene Inhalte und mögliche Kosten mit Axel zu klären und von ihm gesondert freizugeben. Ohne diese Freigabe findet keine Übermittlung statt. Axel entscheidet nach der Zweitmeinung über die Abnahme.

### Abschluss von Schritt 3 und Freigabe für Schritt 4

**Axel hat am 12.12.2026 Schritt 3 nach den Prüfungen in isolierten Testprofilen auf macOS und Linux offiziell abgeschlossen und Schritt 4 „AIOS Coding übernehmen“ ausdrücklich freigegeben.** Er hat diese Freigabe im Gespräch erteilt und ihren Eintrag ins PRD beauftragt. Sie gilt ausschließlich für Schritt 4 in einer neuen Hauptsession. Für den Start gelten weiterhin die persönliche Freigabezeile im [Plan](../.aios/PLAN.md#freigaben) und Axels separate Bestätigung nach der Startmeldung.

Für den unabhängigen Prüfer von AIOS Coding gilt die [entschiedene Zuordnung](../pruefungen/umbau-aios-coding/schritt-3-uebergabe.md#agentenzuordnung-nach-der-abnahme). Name, Beschreibung und knappe Grundanweisungen stimmen in beiden Clients überein. Die fachlichen Prüffragen stehen in den Skills. Der Prüfer übernimmt in Claude Code das Modell der Hauptsession, in Codex deren Modell und Denkaufwand. Diese Vorgabe betrifft den zu bauenden Prüfer. Die Rollen für den Umbau selbst richten sich weiter nach „Modelle und Sessions während des Umbaus“.

Eine optionale Gegenprüfung durch eine andere Modellfamilie oder einen anderen Anbieter im fertigen AIOS ist für die Zeit nach dem Umbau vorgemerkt. Die Freigabe für Schritt 4 umfasst keine weitere Übermittlung an Anthropic und keine produktive Umstellung.

### Auswahl für Schritt 5

Axel hat am 12.12.2026 vier persönliche und drei firmeninterne Module ausgewählt. Persönlich sind das die zwölf Hyperframes-Skills als gemeinsames Paket ohne zusätzlichen Server, das rein neutrale Lernvideo, der eigenständige Arbeitszeit-Morgenlauf sowie Benachrichtigungen und Statuszeilen mit getrennten Schaltern. Der Modulvertrag erhält ein eigenes Feld für Statuszeilen. Excalidraw bleibt bis zur Lizenzklärung gesperrt. Schritt 5 prüft die Sperre.

Die drei firmeninternen Module umfassen Zeiterfassung, Wissensanbindung und das gemeinsame Design für Folien und Konzepte. Der Steuerweg bleibt zurückgestellt. Für firmeninterne PR-Regeln gelten die aktuellen Regeln des Zielprojekts. Der neutrale Erweiterungspunkt bleibt bestehen. Für die Abnahme gelten die bisherigen Prüfungen aus den Abschnitten 12 und 14. Der Freitagslauf bleibt vom Morgenlauf getrennt. Seine Rechenregeln und Testdaten liegen ausschließlich in Klasse C.
