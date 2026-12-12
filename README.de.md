# AIOS

AIOS stellt Claude Code und Codex dieselben Regeln, Profilvorlagen und Skills bereit. Dieser Branch enthält den **Zwischenstand des modularen Installers für isolierte Testprofile**. Über die Abnahme und den späteren Wechsel einer produktiven Installation wird gesondert entschieden.

| Sprache | Quelle des Kerns | Ziel in der Runtime |
| --- | --- | --- |
| Deutsch, maßgeblich | `module/kern/de/` | `modules/kern/de/` |
| Englisch | `module/kern/en/` | `modules/kern/en/` |

Der [Modulvertrag](module/kern/modul.json) nennt Version, 20 Skills je Sprache, Fähigkeiten, Lizenzangaben und Erweiterungspunkte. Die [Installationsanleitung](docs/installer.md) beschreibt das Format und die Befehle. Die Sprache des Profils bestimmt die installierte Fassung. Gibt es ein zusätzliches Modul nur in der anderen Sprache, zeigt die Vorschau das an.

## Lokal nachstellen

Voraussetzungen sind ein vollständiger Git-Checkout mit Historie, Python 3 ab 3.9 und ein Dateisystem mit geschütztem Umbenennen. Verwende nur ein isoliertes Testprofil. Der [Testlauf](pruefungen/umbau-aios-coding/schritt-3/testprofil.sh) legt eine Kopie an, setzt ein eigenes Home-Verzeichnis und benutzt synthetische Daten.

```sh
sh pruefungen/umbau-aios-coding/schritt-3/testprofil.sh
```

Die Tests prüfen unter anderem den Dateibestand nach Prozessabbrüchen und bei der Rücknahme. Sie starten keine Modelle, Scheduler oder MCP-Server. Die [separaten Clientproben](.aios/belege/schritt-4/clients.md) verwenden feste Antworten eines lokalen Testservers.

## AIOS Coding

Der Kern funktioniert eigenständig. Das [optionale Modul](module/aios-coding/modul.json) ergänzt ihn um `fde`, `bug-scan`, den gemeinsamen Prüfer und zwei einzeln zu aktivierende Hooks. Das Review bleibt im Kern. Nach der [Installation im Testprofil](docs/installer.md#aios-coding-hinzufügen-und-aktivieren) startet nur ein ausdrückliches `/fde` in Claude Code oder `$fde` in Codex mit einem Ziel die sechs Phasen. Der [Ablauf](module/aios-coding/de/skills/fde/SKILL.md) führt von der Klärung bis zur geprüften Übergabe. Die [Übergabe zu Schritt 4](pruefungen/umbau-aios-coding/schritt-4-uebergabe.md) nennt die noch offenen Prüfungen.

## Bedienung

Ein neues Testprofil entsteht mit `sh install.sh --home "$TEST_HOME"` in einer isolierten Umgebung. Einrichtung und Installation haben je eine Vorschau und benötigen jeweils `yes`. Gib keine Zugangsdaten ein. Die Einrichtung erstellt eine leere private Umgebungsdatei.

Für ein bestehendes Profil liest der Installer die bestätigte `pfade.json`. Die Vorschau zeigt Auswahl, Sprachfassung, Zielpfade und Konflikte. Erst `--apply` und die Bestätigung führen die Operation aus. Bei einem Abbruch entscheidet man nach Prüfung des Journals zwischen `recover.py --resume` und `recover.py --rollback`. Bei fremden Änderungen bleibt der Konflikt zur Klärung stehen.

Die [Übergabe zu Schritt 3](pruefungen/umbau-aios-coding/schritt-3-uebergabe.md) enthält den Prüfstand. Der [Projektplan](.aios/PLAN.md) nennt die Freigaben. Frühere [Übersichtsbilder](docs/praesentation/README.md) zeigen das Layout vor dem Modulumbau.

## Fähigkeiten im deutschen Kern

Die Aufrufe sind Beispiele für die jeweilige Schreibweise. Welche Verbindungen und Rechte tatsächlich vorliegen, muss im verwendeten Client geprüft werden.

| Fähigkeit | Beispielauftrag | Benötigte Grundlage | Claude Code | Codex |
| --- | --- | --- | --- | --- |
| Auftrag vorbereiten | „Formuliere einen prüfbaren Auftrag aus dieser Idee.“ | Idee, Ergebniswunsch und Grenzen | `/auftrag-vorbereiten` | `$auftrag-vorbereiten` |
| Prompt-Berater | „Warum liefert dieser Prompt trotz Vorgabe so lange Antworten?“ | Prompt, gewünschtes Ergebnis, konkrete Fehlausgabe | `/prompt-berater` | `$prompt-berater` |
| Tagesstart | „Erstelle meinen Tagesstart.“ | Freigegebene Kalender, To Do, passende Jira-Punkte und Nachrichten | `/tagesstart` | `$tagesstart` |
| Terminvorbereitung | „Bereite den eindeutig benannten Termin vor.“ | Termin und benötigte freigegebene Projektquellen | `/terminvorbereitung` | `$terminvorbereitung` |
| Terminnachbereitung | „Bereite diese Besprechungsnotizen nach.“ | Bereitgestellte Notizen oder ausgewähltes Transkript | `/terminnachbereitung` | `$terminnachbereitung` |
| Aufgabenassistenz | „Priorisiere meine offenen Aufgaben und schlage nächste Schritte vor.“ | Bestätigte Prioritäten, To Do und bei Bedarf Kalender oder Projektquellen | `/aufgabenassistenz` | `$aufgabenassistenz` |
| Wochenplanung | „Schlage eine realistische Planung für nächste Woche vor.“ | Prioritäten, Aufgaben, Fristen, Arbeitszeiten und Kalender | `/wochenplanung` | `$wochenplanung` |
| Wochenreview | „Gib mir belegtes Feedback zu meiner Arbeitswoche.“ | Ausgewählte Arbeitsspuren und eigene Beobachtungen | `/wochenreview` | `$wochenreview` |
| System-Retro | „Prüfe, wo das AIOS diese Woche geholfen oder Aufwand verursacht hat.“ | Freigegebene Originalbelege und frühere bestätigte Entscheidungen | `/system-retro` | `$system-retro` |
| Use-Case-Konzept | „Entwickle aus diesen Anforderungen ein prüfbares Pilotkonzept.“ | Originalanforderungen und freigegebene Quellen zur Machbarkeit | `/use-case-konzept` | `$use-case-konzept` |
| Prozessanalyse | „Untersuche die möglichen Ursachen dieser langen Durchlaufzeit.“ | Beschriebener Istablauf, Beobachtungen und vorhandene Messwerte | `/prozessanalyse` | `$prozessanalyse` |
| Recherche | „Recherchiere diese Frage und prüfe auch Gegenargumente.“ | Fragestellung und benötigte verfügbare Quellen | `/recherche` | `$recherche` |
| Skill-Builder | „Erweitere diesen Skill um den vereinbarten Ablauf.“ | Quellordner, vorhandene Fähigkeiten und Abnahmekriterien | `/skill-builder` | `$skill-builder` |
| AIOS-Audit | „Zeige mir den belegten Einrichtungsstand je Client.“ | Bestätigter Sollumfang, lokale Einbindungen und Prüfbelege | `/aios-audit` | `$aios-audit` |
| Fremde PRs prüfen | „Prüfe diese Pull Request nach den Repository-Regeln.“ | Diff, Codekontext und Standards des Zielrepositories | `/pr-review` | `$pr-review` |
| Eigene Änderungen prüfen | „Prüfe meine Änderungen vor dem Commit.“ | Auftragsbezogener Diff, Repository-Regeln und Testergebnisse | `/precommit-review` | `$precommit-review` |
| Review-Kommentare | „Ordne diese Review-Kommentare ein.“ | Ausgewählte Threads und aktueller Code | `/review-kommentare` | `$review-kommentare` |
| Frontend-Gestaltung | „Gestalte diese Oberfläche nach unserem Designsystem.“ | Zielgruppe, Repository-Regeln und freigegebener Browserzugang für die Abnahme | `/frontend-gestaltung` | `$frontend-gestaltung` |
| Unterlagen | „Erstelle ein Handout für diese Zielgruppe.“ | Freigegebene Inhalte, Lernziel und gewünschtes Format | `/unterlagen` | `$unterlagen` |
| Text überarbeiten | „Kürze diese Antwort und erhalte die Zahlen und Vorbehalte.“ | Vollständiger Entwurf, Anlass und Zielgruppe | `/humanizer` | `$humanizer` |

Die Zeiterfassung ist optional. Der Wochenreview weist nur bei einem installierten Beitrag am Erweiterungspunkt `kern/timetracking` auf den Zeitvorschlag hin.
