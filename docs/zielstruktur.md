# Zielstruktur und Modulvertrag

**Ergänzung vom 12.12.2026.** Die folgende Einordnung beschreibt den Abschluss von Schritt 2b. Inzwischen sind die [sieben Vorgaben der zehnten Prüfung](coding-ablage.md#aus-der-zehnten-prüfung-durch-codex) in die Detailregeln eingeflossen. Der [Modulvertrag von AIOS Coding](../module/aios-coding/modul.json) und die [Übergabe zu Schritt 4](../pruefungen/umbau-aios-coding/schritt-4-uebergabe.md) dokumentieren den Umsetzungsstand.

**Historischer Stand vom 11.12.2026.** Axel hat Schritt 2b an diesem Tag mit der Liste offener Punkte in [coding-ablage.md](coding-ablage.md), Abschnitt 13, abgenommen. Der damalige Entwurf berücksichtigte seine Entscheidungen zu den acht offenen Wahlen. Die Befunde der vierten bis zehnten Prüfung durch Codex betrafen vor allem die Coding-Ablage. Die Abschnitte 13 bis 20 der [damaligen Übergabe](../pruefungen/umbau-aios-coding/schritt-2b-uebergabe.md) dokumentieren sie. Sieben Punkte aus der zehnten Prüfung gingen als Vorgaben und Korrekturen in Schritt 4. Der achte betraf die Übergabe und wurde dort ergänzt. Axel beendete damit die Prüfungen zu Schritt 2b. Grundlage ist das [PRD](PRD.md), vor allem die Abschnitte 3 bis 5 und 14. Dieses Dokument legt fest, wo die Quellen liegen und was ein Modul über sich erklärt. Die Ablage in Coding-Projekten steht in [coding-ablage.md](coding-ablage.md).

Wo das PRD eine Wahl offenließ, steht Axels Entscheidung in Abschnitt 9. Was über das PRD hinausgeht, steht in Abschnitt 10.

## 1. Grundsätze

- **Ein Modul ist ein Ordner mit einer Vertragsdatei `modul.json`.** Alles, was der Installer installiert, gehört zu genau einem Modul.
- **Der Kern ist das Modul `kern`.** Er erfüllt denselben Vertrag wie jedes andere Modul, wird immer installiert und lässt sich nicht einzeln abschalten.
- **Eine Modulquelle ist ein Ordner mit dem Unterordner `module/`.** Die drei Repos sind drei Modulquellen. Der Installer behandelt alle gleich.
- **Der Vertrag erklärt, der Installer führt aus.** Was im Vertrag nicht steht, wird nicht installiert. Ein Modell läuft dabei nicht.
- **Abhängigkeiten zeigen zum Kern.** Der Kern braucht kein anderes Modul. AIOS Coding braucht nur den Kern.
- **Schritt 2b legt Quellstruktur und Vertrag fest.** Zielpfade der Installation, Register, Mapping-Dateien und der Umzug der Dateien folgen in Schritt 3. Mapping-Dateien sind die Zuordnungstabellen des Installers je Client und Host.

## 2. Repos und Ordner

### `aios-neuaufbau` (Klasse A)

```
aios-neuaufbau/
├── module/
│   ├── kern/
│   │   ├── modul.json
│   │   ├── capabilities.json        Katalog der Fähigkeiten
│   │   ├── de/                      regeln, referenzen, skills, vorlagen, werkzeuge, konfiguration
│   │   └── en/                      rules, references, skills, templates, tools, configuration
│   └── aios-coding/
│       ├── modul.json
│       ├── de/                      skills, agenten, vorlagen
│       ├── en/                      skills, agents, templates
│       ├── hooks/                   sprachneutral
│       ├── scripts/                 sprachneutral
│       └── config/                  Standardwerte, etwa Pfadklassen
├── scripts/                         Installer wie heute, neu mit scripts/mapping/
├── tests/
├── docs/
├── pruefungen/
└── install.sh, README.md, README.de.md
```

### `aios-privat` (Klasse B) und `aios-blockbrain` (Klasse C)

```
aios-privat/                         aios-blockbrain/
├── module/                          ├── module/
│   └── <modul-id>/modul.json …      │   └── <modul-id>/modul.json …
├── .aios/                           ├── altbestand/        kein Modul, nur Material
└── README.md                        ├── .aios/
                                     └── README.md
```

Der Branch `main` entsteht in beiden Repos erst mit dieser Struktur. Der Umzug der Dateien in die Modulordner gehört zu Schritt 5.

### Was sich gegenüber heute ändert

| Heute | Ziel |
| --- | --- |
| `de/` und `en/` in der Repo-Wurzel | `module/kern/de/` und `module/kern/en/` |
| Kein Manifest in der Quelle. Der Bau scannt den Sprachordner und erzeugt `paket.json` | Jedes Modul trägt `modul.json`. Der Bau erzeugt daraus weiter die Dateiliste mit Prüfsummen |
| Version in `scripts/build_package.py`, heute `0.2.0-dev` | Version in `module/kern/modul.json`, der Bau liest sie dort. Der umgebaute Kern beginnt mit `0.3.0-dev` |
| Skills nur aus `<sprache>/skills` des Pakets | Skills aus jedem aktiven Modul jeder Modulquelle |
| Keine Agenten, Hooks, Jobs oder MCP-Server im Paket | Im Vertrag erklärbar. Hooks, Jobs, MCP-Server und Einrichtungsschritte brauchen eine eigene Aktivierung |
| Quellen der Konnektor-Skills stehen nur im Fließtext | Fähigkeiten stehen je Skill im Vertrag |

## 3. Aufbau eines Moduls

```
<modul-id>/
├── modul.json            Pflicht
├── de/ und/oder en/      Inhalt je Sprache: Skills, Agenten, Referenzen, Vorlagen
├── hooks/                sprachneutral
├── scripts/              sprachneutral: Werkzeuge und Prüfskripte
├── config/               sprachneutral: Standardwerte
├── LICENSE, NOTICE       bei fremder Herkunft
└── tests/                nur in B und C, wird nie installiert
```

- **Sprachen.** Inhalt, den ein Modell liest, liegt je Sprache in `de/` und `en/`, mit den Ordnernamen der jeweiligen Sprache wie heute. Skripte, Hooks und Konfiguration sind englisch benannt und liegen einmal im Modul, nicht je Sprache.
- **Klasse A** hat immer beide Sprachen mit demselben Umfang. **B und C** dürfen einsprachig sein.
- **Pfade stehen im Vertrag.** Der Aufbau oben ist die Regel für neue Module. Ein übernommenes Fremdpaket darf seine Ordner behalten, wenn der Vertrag die Pfade nennt.
- **Kein Verweis aus dem Modul heraus.** Ein Modul verlinkt nicht mit relativen Pfaden in ein anderes Modul. Wie ein Modul den Kern anspricht, legt Schritt 3 mit den Zielpfaden fest.
- **Tests werden nie installiert.** Im Kern-Repo liegen sie unter `tests/` in der Wurzel. In B und C dürfen sie im Modulordner liegen.
- **Das kleinste Modul** ist ein Ordner mit `modul.json` und einem Skill-Ordner mit `SKILL.md`.

## 4. Modulvertrag

Die Datei heißt `modul.json`. Format ist JSON, weil der Installer heute an strukturierten Formaten nur JSON liest und schreibt und nur die Standardbibliothek nutzt. Die Feldnamen sind englisch wie in den übrigen Dateien des Installers.

Die Tabelle nennt die Felder und ihren Inhalt. Das vollständige Schema mit dem Format jedes Felds legt Schritt 3 zusammen mit den Mapping-Dateien fest.

### Felder

| Feld | Pflicht | Inhalt |
| --- | --- | --- |
| `schema` | ja | Version des Vertragsformats, zuerst `1` |
| `id` | ja | Stabile Modul-ID, klein geschrieben mit Bindestrichen. Eindeutig über alle Modulquellen |
| `version` | ja | Version des Moduls in der Form `1.2.3`, bei Entwicklungsständen mit Zusatz `-dev` |
| `core` | ja | Kompatible Kernversion. `min` ist die niedrigste Kernversion, mit der das Modul läuft. `below` ist wahlweise die erste Kernversion, mit der es nicht mehr läuft. Der Zusatz `-dev` zählt beim Vergleich nicht: Ein Kern `0.3.0-dev` erfüllt `min` `0.3.0`. Beim Kern selbst entfällt das Feld |
| `class` | ja | `A`, `B` oder `C`. Alle Module einer Modulquelle tragen dieselbe Klasse |
| `origin` | ja | Herkunft: `own`, `ported` oder `third-party`. Bei `ported` und `third-party` dazu Quelle und Stand, etwa Repo und Commit. Bei `own` entfallen beide |
| `license` | ja | Lizenzstatus: `own`, `licensed` oder `unclear`. Bei `licensed` die Lizenz und die mitgelieferten Lizenzdateien |
| `languages` | ja | `de`, `en` oder beide. Die Angabe entspricht den Sprachen, für die das Modul Pfade erklärt |
| `clients` | ja | `claude-code`, `codex` oder beide |
| `requires` | nein | Voraussetzungen: andere Module mit Mindestversion (`modules`), Programme mit Mindestversion (`runtime`), Namen von Umgebungsvariablen ohne Werte (`env`) |
| `skills` | nein | Je Skill: fachliche ID, Pfad je Sprache, Fähigkeiten (`needs` und `uses`). Fehlt `needs` oder `uses`, braucht oder nutzt der Skill keine Fähigkeit. Wahlweise eigene Herkunft und Lizenz, wenn sie von der des Moduls abweichen |
| `agents` | nein | Je Agent: ID und Pfad der Agentenquelle je Sprache |
| `tools` | nein | Skripte und Programme, die Skills oder Jobs aufrufen |
| `resources` | nein | Referenzen, Vorlagen, Konfiguration und Bibliotheken, die mit in die Installation gehen |
| `rules` | nein | Regelquelle. Nur im Modul `kern` erlaubt |
| `extension_points` | nein | Erweiterungspunkte, die das Modul anbietet, siehe Abschnitt 5 |
| `extends` | nein | Dateien, die das Modul in den Erweiterungspunkt eines anderen Moduls legt |
| `hooks` | nein | Je Hook: ID, Ereignis, Skript, Zeitlimit und Verhalten bei einem Fehler des Skripts. Eigene Aktivierung |
| `jobs` | nein | Je Job: ID, Zeitplan, Befehl, der Client, den er startet, und die Fähigkeiten, die er braucht. Eigene Aktivierung |
| `mcp` | nein | Je MCP-Server: ID, Startbefehl und die Fähigkeiten, die er mitbringt. Eigene Aktivierung |
| `setup` | nein | Einrichtungsschritte, die vor der Nutzung laufen müssen, etwa ein Bauschritt. Eigene Aktivierung |

### Regeln

- **Fachliche ID.** Jeder Skill und jeder Agent hat eine ID, die in beiden Sprachen gleich ist. Bei Klasse A ist das der deutsche Name. Der installierte Name ergibt sich je Sprache aus dem Ordnernamen und muss dem Feld `name` der `SKILL.md` entsprechen. Die heutige Namenstabelle aus `docs/bestand/englische-fassung.md` geht damit in den Vertrag über.
- **Aufrufart.** Ob ein Skill nur auf ausdrücklichen Aufruf startet, steht in seiner Quelle, für beide Clients, wie heute bei `auftrag-vorbereiten`. Der Vertrag wiederholt das nicht. Ein Test prüft, dass die Einstellungen beider Clients übereinstimmen.
- **Version.** Die Kernversion steht nur in `module/kern/modul.json`. Passt sie nicht zu `core`, aktiviert der Installer das Modul nicht und nennt den Grund. Der Zusatz `-dev` zählt bei keinem Versionsvergleich im Vertrag, auch nicht bei `requires.modules`.
- **Sprache.** Eine Installation hat eine Sprache. Hat ein Modul diese Sprache nicht, installiert der Installer die vorhandene und zeigt das in der Vorschau.
- **Abhängigkeiten.** Feste Abhängigkeiten gibt es nur auf den Kern, auf AIOS Coding oder auf Module derselben Modulquelle. Zwischen B und C gibt es nur Erweiterungen: Das erweiterte Modul läuft auch ohne die Erweiterung.
- **Eigene Aktivierung.** Hooks, Jobs, MCP-Server und Einrichtungsschritte werden mit dem Modul installiert, aber nicht eingeschaltet oder ausgeführt. Einschalten ist ein eigener bestätigter Schritt des Installers und steht im Installationsregister. Das gilt auch für die zwei Hooks von AIOS Coding. Der Ablauf-Skill prüft beim Start, ob sie aktiv sind, und meldet sonst die Lücke.
- **Reihenfolge beim Einschalten.** Hat ein Modul Einrichtungsschritte, schaltet der Installer dessen MCP-Server, Jobs und Hooks erst ein, wenn alle Einrichtungsschritte erfolgreich gelaufen sind. Scheitert ein Einrichtungsschritt, bleiben MCP-Server, Jobs und Hooks dieses Moduls ausgeschaltet, und der Installer nennt den Schritt. Skills und Ressourcen bleiben installiert. Fehlt einem Skill dadurch eine Fähigkeit, meldet er das zur Laufzeit wie jede fehlende Fähigkeit.
- **Befehle.** Befehle unter `setup`, `mcp` und `jobs` laufen mit dem Ordner des installierten Moduls als Arbeitsverzeichnis. Pfade unter `hooks` und `tools` beziehen sich auf denselben Ordner. Das Arbeitsverzeichnis eines Hooks bestimmt der Client. Wo der Ordner liegt, legt Schritt 3 mit den Zielpfaden fest.
- **Erweiterung ohne Ziel.** Ist das Modul, das einen Erweiterungspunkt anbietet, nicht installiert, installiert der Installer das erweiternde Modul trotzdem. Die Dateien dieses Eintrags unter `extends` legt er nicht ab und nennt das in der Vorschau. Kommt das anbietende Modul später dazu, holt der Installer die Ablage in diesem Lauf nach. Wird es entfernt, entfernt er auch die abgelegten Dateien. Ein Eintrag unter `extends` ist damit nie ein Grund, ein Modul abzulehnen. Wer ein anderes Modul zwingend braucht, nennt es unter `requires.modules`, soweit die Regel zu Abhängigkeiten das erlaubt.
- **Kein Host im Vertrag.** Ein Job nennt nur seinen Zeitplan. Ob und wie der Rechner ihn ausführt, steht in der Mapping-Datei des Hosts. Unterstützt ein Client ein Hook-Ereignis nicht, meldet der Installer eine Warnung und rät nicht.
- **Zugangsdaten.** Der Vertrag nennt nur die Namen der Umgebungsvariablen, nie Werte und nie den Ort einer Datei mit Zugangsdaten.
- **Lizenz.** Lizenzdateien gehen mit in die Installation. Ein Bestandteil mit Lizenzstatus `unclear` wird nicht installiert, auch nicht aus B und C. So hat Axel es mit Wahl 7 in Abschnitt 9 entschieden. Der Status hält nur fest, dass die Klärung aussteht. Das folgt dem PRD, nach dem bei Einbindung Copyright-Hinweis und Lizenztext mitgeliefert werden. In Klasse A darf ein solcher Bestandteil außerdem gar nicht im Repo liegen. In den zwei privaten Repos darf er liegen, bis die Lizenz geklärt ist.
- **Herkunft.** Fehlt bei `ported` oder `third-party` die Quelle oder der Stand, behandelt der Installer den Bestandteil wie einen mit Lizenzstatus `unclear`.
- **Doppelte Angaben.** `class` und `languages` ließen sich aus Modulquelle und Pfaden ableiten. Sie stehen trotzdem im Vertrag, weil das PRD sie als Vertragsinhalt nennt. Weicht eine Angabe vom Ableitbaren ab, meldet der Installer einen Fehler.
- **Vollständigkeit.** Jede Datei im Modulordner gehört zu einem erklärten Bestandteil oder ist `modul.json`, eine Lizenzdatei, ein README oder ein Test. Jeder erklärte Pfad existiert. Ein Test prüft beides.
- **Regeln.** Nur der Kern trägt Regeln, die beim Start geladen werden. Ein Modul fügt der Regeldatei nichts hinzu. Was ein Modul verlangt, steht in seinen Skills, Referenzen oder Hooks.

### Beispiel: AIOS Coding

Das Beispiel entspricht dem [Modulvertrag](../module/aios-coding/modul.json) aus Schritt 4. Die [Anleitung](installer.md#aios-coding-hinzufügen-und-aktivieren) erklärt das Hinzufügen und die beiden gesonderten Freigaben.

```json
{
  "schema": 1,
  "id": "aios-coding",
  "version": "0.1.0-dev",
  "core": { "min": "0.3.0" },
  "class": "A",
  "origin": { "type": "ported", "source": "alexandergreif/spartan-forge@df6e1511b795b0ac6d25ffda2ee9e64328ad10c9" },
  "license": { "status": "own" },
  "languages": ["de", "en"],
  "clients": ["claude-code", "codex"],
  "skills": [
    { "id": "fde", "source": { "de": "de/skills/fde", "en": "en/skills/fde" } },
    { "id": "bug-scan", "source": { "de": "de/skills/bug-scan", "en": "en/skills/bug-scan" } }
  ],
  "agents": [
    { "id": "reviewer", "source": { "de": "de/agenten/reviewer.md", "en": "en/agents/reviewer.md" } }
  ],
  "tools": [{ "id": "coding-checks", "source": "scripts" }],
  "requires": { "runtime": [{ "name": "python3", "min": "3.9" }, { "name": "git" }] },
  "resources": [
    { "id": "defaults", "source": "config" },
    { "id": "plan-template", "source": { "de": "de/vorlagen", "en": "en/templates" } }
  ],
  "hooks": [
    { "id": "implementation-gate", "event": "before-edit", "script": "hooks/implementation_gate.py", "timeout_seconds": 20, "on_error": "block" },
    { "id": "commit-gate", "event": "before-commit", "script": "hooks/commit_gate.py", "timeout_seconds": 60, "on_error": "block" }
  ]
}
```

### Beispiel: Auszug aus dem Kern

Der Auszug zeigt zwei der 20 Skills. Regeln, Referenzen, Vorlagen und Werkzeuge fehlen hier.

```json
{
  "schema": 1,
  "id": "kern",
  "version": "0.3.0-dev",
  "class": "A",
  "origin": { "type": "own" },
  "license": { "status": "own" },
  "languages": ["de", "en"],
  "clients": ["claude-code", "codex"],
  "skills": [
    {
      "id": "tagesstart",
      "source": { "de": "de/skills/tagesstart", "en": "en/skills/daily-briefing" },
      "needs": [],
      "uses": ["calendar.read", "tasks.read", "tickets.read", "messages.read", "mail.read"]
    },
    {
      "id": "humanizer",
      "source": { "de": "de/skills/humanizer", "en": "en/skills/humanizer" },
      "origin": { "type": "third-party", "source": "<Repo>@<Commit>" },
      "license": { "status": "licensed", "spdx": "MIT", "files": ["de/skills/humanizer/LICENSE"] }
    }
  ],
  "extension_points": ["pr-review", "timetracking", "use-case-konzept"]
}
```

Die englischen Skillnamen im Beispiel sind Platzhalter. Maßgeblich ist die bestehende Namenstabelle. Die Angaben zu `humanizer` zeigen den Zielzustand. Quelle und Lizenz sind seit dem 11.12.2026 bestätigt, siehe Abschnitt 6.1. Der Commit wird bei der Aufnahme eingetragen. Vorher kommt der Skill nicht in den Kern.

### Beispiel: kleinstes Modul

```json
{
  "schema": 1,
  "id": "excalidraw-diagram",
  "version": "1.0.0",
  "core": { "min": "0.3.0" },
  "class": "B",
  "origin": { "type": "third-party", "source": "noch einzutragen" },
  "license": { "status": "unclear" },
  "languages": ["en"],
  "clients": ["claude-code", "codex"],
  "requires": { "runtime": [{ "name": "python3", "min": "3.11" }] },
  "skills": [
    { "id": "excalidraw-diagram", "source": { "en": "skills/excalidraw-diagram" } }
  ]
}
```

Mit dem Status `unclear` wird dieses Modul nicht installiert, bis Quelle, Stand und Lizenz eingetragen sind. Im privaten Repo darf es bis dahin liegen.

### Beispiel: Voraussetzungen, Erweiterung, Job und MCP-Server

Das Beispiel ist erfunden. Es zeigt die Felder, die in den anderen Beispielen fehlen. Ihre Formate sind vorläufig.

```json
{
  "schema": 1,
  "id": "beispiel-zeiten",
  "version": "0.1.0-dev",
  "core": { "min": "0.3.0" },
  "class": "C",
  "origin": { "type": "own" },
  "license": { "status": "own" },
  "languages": ["de"],
  "clients": ["claude-code"],
  "requires": {
    "modules": [{ "id": "beispiel-api", "min": "1.0.0" }],
    "runtime": [{ "name": "node", "min": "24" }, { "name": "npm", "min": "11" }, { "name": "python3", "min": "3.11" }],
    "env": ["BEISPIEL_API_TOKEN"]
  },
  "skills": [
    {
      "id": "zeiten-vorbereiten",
      "source": { "de": "de/skills/zeiten-vorbereiten" },
      "needs": ["timetracking.prepare"],
      "uses": ["calendar.read"]
    }
  ],
  "tools": [{ "id": "wochenlauf", "source": "scripts" }],
  "resources": [
    { "id": "server", "source": "server" },
    { "id": "paketliste", "source": "package.json" },
    { "id": "paketsperre", "source": "package-lock.json" }
  ],
  "extends": [{ "point": "kern/timetracking", "source": "de/erweiterung/exportziel.md" }],
  "jobs": [
    {
      "id": "wochenlauf",
      "schedule": "0 14 * * 5",
      "command": "python3 scripts/wochenlauf.py",
      "client": "claude-code",
      "needs": ["timetracking.prepare"]
    }
  ],
  "mcp": [{ "id": "zeiten-server", "command": "node server/index.js", "provides": ["timetracking.write"] }],
  "setup": [{ "id": "abhaengigkeiten", "command": "npm ci" }]
}
```

Der Installer schaltet `zeiten-server` erst ein, nachdem der Einrichtungsschritt `abhaengigkeiten` erfolgreich gelaufen ist. Die Befehle unter `setup`, `mcp` und `jobs` laufen im Ordner des installierten Moduls. Was sie brauchen, ist erklärt: die Paketliste und ihre Sperrdatei für `npm ci`, der Ordner `server` für den Server und der Ordner `scripts` für den Job. Die drei Programme, die sie starten, stehen unter `requires.runtime`. Unter welchem Pfad die Quellen aus `resources` im installierten Modul liegen, legt Schritt 3 mit den Zielpfaden fest. Ist das Modul `beispiel-api` nicht installiert, lehnt der Installer das Modul ab, weil es unter `requires.modules` steht.

### Agentenquelle

Ein Agent ist eine Markdown-Datei mit drei Kopffeldern (Name, Beschreibung, Modellklasse) und dem Anweisungstext als Rumpf. Der Installer übersetzt die Felder je Client über die Mapping-Tabelle und reicht den Anweisungstext unverändert durch. Die Modellklasse ist ein neutraler Name, kein Modellname. Welches Modell je Client dahintersteht, steht in der Mapping-Datei und wird in Schritt 3 festgelegt.

## 5. Fähigkeiten und Erweiterungspunkte

### Fähigkeiten

Das PRD verlangt, dass jeder Skill erklärt, welche Fähigkeiten er braucht, und dass Vorbereiten, Lesen und externes Schreiben getrennte Fähigkeiten sind. Der Vorschlag ist bewusst klein:

- **Namen.** Eine Fähigkeit heißt `<bereich>.<art>`. Die Art ist `read`, `prepare` oder `write`. Beispiele: `calendar.read`, `tasks.write`, `timetracking.prepare`.
- **Katalog.** Die gültigen Namen stehen in `module/kern/capabilities.json`. Vorgeschlagene Bereiche: `calendar`, `tasks`, `mail`, `messages`, `tickets`, `meetings`, `knowledge`, `timetracking`.
- **Je Skill.** `needs` nennt, was der Skill zwingend braucht. `uses` nennt, was er nutzt, wenn es da ist. Die sechs Konnektor-Skills führen ihre Quellen unter `uses`: Fehlt eine, arbeiten sie weiter und nennen die Lücke.
- **Zuordnung.** Die meisten Fähigkeiten kommen nicht aus einem Modul, sondern aus einer Verbindung des Clients oder des Kontos, etwa einem Kalender-Connector. Woran ein Skill je Client erkennt, dass eine Fähigkeit da ist, steht in der Mapping-Datei des Installers.
- **Meldung zur Laufzeit.** Der Skill meldet je erklärter Fähigkeit, ob eine Quelle da ist. Der Installer kann das nicht vorab wissen, weil er Verbindungen des Kontos nicht sieht.
- **MCP-Server eines Moduls** nennen im Vertrag die Fähigkeiten, die sie mitbringen. Das dient der Vorschau und dem Audit.

Der Katalog ist ein Vorschlag. Er wird in Schritt 3 mit den Mapping-Dateien festgezogen.

### Erweiterungspunkte

Ein Erweiterungspunkt ist ein benannter Ordner in der Installation, den ein anderes Modul befüllen darf.

- Ein Modul erklärt unter `extension_points`, welche Punkte es anbietet. Der volle Name ist `<modul-id>/<punkt>`, etwa `kern/pr-review`.
- Ein anderes Modul erklärt unter `extends`, welche Dateien es in welchen Punkt legt.
- Anbieter ist ein Skill oder eine Referenz des Moduls. Der Anbieter nennt den Ordner. Wer ihm folgt, liest, was dort liegt. Ist der Ordner leer, gilt nur, was der Anbieter selbst sagt.

Vorgeschlagene Punkte:

| Punkt | Anbieter | Wer befüllt ihn |
| --- | --- | --- |
| `kern/pr-review` | Kern-Skill `pr-review` | Firmeneigener Review-Ablauf aus Klasse C |
| `kern/timetracking` | Kern-Referenz `Externes Schreiben` und Kern-Skill `wochenreview` | Modul Zeiterfassung aus Klasse C mit den Regeln seines Exportziels. Der Punkt ist für Module gedacht, die Zeiterfassung anbieten. Der Installer prüft das nicht. Liegt dort ein Beitrag, weist `wochenreview` auf den Zeitvorschlag hin. Die zwei Zeilen zum Exportziel, die heute in den Referenzen `Externes Schreiben` und `Verbindungen` stehen, wandern dorthin. Das ist der neutrale Erweiterungspunkt für Zeiterfassung und Exportziel aus dem PRD, siehe Wahl 8 in Abschnitt 9 |
| `kern/use-case-konzept` | Kern-Skill `use-case-konzept` | Konzept-Renderer mit Stildatei aus Klasse C |
| `lernvideo/stil` | Modul `lernvideo` aus Klasse B | Blockbrain-Stil aus Klasse C |

## 6. Inhalt der Module

### 6.1 `kern` (Klasse A)

| Bestandteil | Inhalt |
| --- | --- |
| Regeln | Regelkern, eine Quelle je Sprache |
| Referenzen | Ablage, Externes Schreiben, Profil und Wissen, Verbindungen. Neu ab Schritt 3: Nachrichtensuche (Entscheidung vom 10.12.2026) |
| Vorlagen | Profil, Projektregister, Projekt mit `PLAN.md` und `NOTIZEN.md`, Wissen |
| Konfiguration | Pfadvorlage, Umgebungsvorlage ohne Firmenbezug |
| Skills | Die 19 heutigen Skills, dazu `humanizer` (Entscheidung vom 10.12.2026). `pr-review` nimmt `external-pr-review` auf |
| Werkzeuge | Renderer für Unterlagen, HTML-Prüfer für Präsentationen und Quellgenerator für den Skill-Builder |
| Fähigkeiten | Katalog, lokaler Wissensspeicher |
| Installer | `scripts/` mit den Mapping-Dateien. Er gehört zum Repo, nicht zum Modulinhalt |

Die sechs Konnektor-Skills bleiben im Kern: `tagesstart`, `terminvorbereitung`, `terminnachbereitung`, `aufgabenassistenz`, `wochenplanung`, `wochenreview`. `wochenreview` weist auf den Zeitvorschlag hin, wenn im Erweiterungspunkt `kern/timetracking` ein Beitrag liegt. Daran erkennt der Kern, dass ein Modul für Zeiterfassung installiert ist.

`humanizer` ist fremder Herkunft. Die Vorlage ist das öffentliche GitHub-Repo `blader/humanizer`, Lizenz MIT. Die bisher installierte Fassung 2.8.2 ist bytegleich mit der `SKILL.md` am Commit `1b48564898e999219882660237fde01bf4843a0f` vom 29.06.2026. Axel hat die Quelle am 11.12.2026 bestätigt und entschieden, dass der heutige Stand der Quelle Grundlage für den Kern wird, also die heutige Fassung der Quelle, umgebaut seit dem Release 4.0.0 vom 10.11.2026. Sie wird vor der Aufnahme neu gelesen und geprüft. Bei der Aufnahme werden ihr Commit eingetragen und die `LICENSE` der Quelle unverändert beigelegt, sonst verletzt der Kern die Regeln Lizenz und Herkunft aus Abschnitt 4. Die Fassung 2.8.2 ist laut Notizen rund zwölfmal so groß wie die größte `SKILL.md` des Kerns, die heutige Fassung der Quelle ist mit 33.628 Bytes kaum kleiner. Wegen Grenze 1 aus Abschnitt 7 wird sie für den Kern gekürzt oder in Zusatzdateien aufgeteilt.

### 6.2 `aios-coding` (Klasse A)

| Bestandteil | Inhalt | Quelle |
| --- | --- | --- |
| Ablauf-Skill | Sechs Phasen, Phasenwechsel und Abschlussbedingungen. Je Phase eine Zusatzdatei. Start nur auf ausdrücklichen Aufruf | Ablauf von der Anforderungsklärung bis zur Übergabe aus Forge, dort FDE-Methodik genannt, gekürzt |
| Phasen-Skill Bug-Scan | Neu, weil der Kern keinen passenden Skill hat | Inhalt des Bug-Scanners aus Forge, gekürzt |
| Phasen-Skill Code-Review | Liegt nicht im Modul. Es ist der Kern-Skill `precommit-review` | Kern |
| Reviewer-Agent | Einziger fest definierter Agent | Inhalt des Reviewers aus Forge, gekürzt |
| Hooks | Zwei Hooks für die Sperrpunkte Implementierung und Commit | Neu. Forge hat keine Hooks |
| Skripte | Rot-Beleg, Stand-Fingerprint, Übergabe mit Zuordnung der Kennungen und drittem Sperrpunkt, Abhängigkeitsprüfung. Dazu der Wiederaufnahmetest: Er prüft, ob eine frische Sitzung nur aus Plan, Notizen und Übergabe den Stand richtig nennt | Neu |
| Standardwerte | Pfadklassen und Ordnernamen, je Projekt überschreibbar | Neu |
| Vorlage | Coding-Teil des Plans als eigene Vorlagendatei, die der Ablauf-Skill beim Start einfügt | Neu |

Forge bringt fünf Befehle mit, die sich unabhängig von Gedächtnis, Wiki und Leonidas nutzen lassen: `review`, `commit`, `e2e`, `mcp-builder` und `repo-recon`. `review` deckt der Kern-Skill `precommit-review` ab. `commit` schreibt zusätzlich Lernpunkte in eine Datei, die es im neuen Ablauf nicht mehr gibt. Keiner der übrigen vier wird ein eigener Skill, siehe Wahl 5 in Abschnitt 9.

### 6.3 Persönliche Module (Klasse B, `aios-privat`)

Dieser Schnitt ist der Ausgangspunkt für Schritt 5 und wird dort Modul für Modul umgesetzt.

| Modul | Inhalt | Offen |
| --- | --- | --- |
| `hyperframes` | Zwölf Video-Skills fremder Herkunft, darunter `media-use`, `faceless-explainer` und `general-video` | Lizenz liegt nicht bei. Ein Hyperframes-MCP liegt nicht im Repo |
| `lernvideo` | Eigener Skill für deutsche Lernvideos. Braucht `hyperframes`. Bietet den Erweiterungspunkt `lernvideo/stil` | Läuft heute nur mit dem Blockbrain-Stil aus C. Braucht einen neutralen Standardstil |
| `excalidraw-diagram` | Skill fremder Herkunft | Lizenz liegt nicht bei |
| `arbeitszeit-morgenlauf` | Werkzeug mit Job | Verhältnis zum Freitagslauf klären |
| `persoenliche-hooks` | Tonsignal-Hooks und Statuszeilen | Kommen laut Entscheidung in Schritt 5 ins Repo |

Solange Lizenztext und Copyright-Hinweis nicht beiliegen, installiert der Installer `hyperframes` und `excalidraw-diagram` nach der Regel aus Abschnitt 4 nicht, siehe Wahl 7 in Abschnitt 9.

### 6.4 Firmeninterne Erweiterungen (Klasse C, `aios-blockbrain`)

| Modul | Inhalt | Offen |
| --- | --- | --- |
| `zeiterfassung` | `zeiterfassung-vorbereiten`, `planhat-zeiterfassung`, Freitagslauf als Job, Sammelskript. Befüllt `kern/timetracking` | Rechenregeln des Freitagslaufs |
| `wissen-blockbrain` | Knowledge-MCP mit Blockbrain-RAG, dazu `youtube-wissen`. Bringt `knowledge.read` und `knowledge.write` mit | `youtube-wissen` ist laut Axel weitgehend überholt und könnte entfallen |
| `steuerweg` | MCP-Server für den Schreibweg in die Blockbrain-Umgebung | Wird laut Notizen spätestens in Schritt 5 geklärt, weil sein bisheriges Ziel nicht weiter gepflegt wird |
| `blockbrain-api` | Python-Client `bbapi`, `route-audit`, API-Referenz | Wer `bbapi` nutzt |
| `blockbrain-design` | `blockbrain-slides`, der Stil für `lernvideo`, der Konzept-Renderer mit Stildatei und Test. Befüllt `lernvideo/stil` und `kern/use-case-konzept` | Schnitt in Schritt 5 prüfen |
| `agentic-workflow-bauen` | Skill | Verweist auf alte Pfade |
| `pr-review-blockbrain` | Firmeneigener Review-Ablauf. Befüllt `kern/pr-review` | Entsteht in Schritt 5 |
| `grafana` | Startskript des MCP-Servers | Kommt laut Entscheidung in Schritt 5 ins Repo |

`altbestand/` bleibt Material und wird kein Modul.

## 7. Kontextgrenzen

Das PRD verlangt eine messbare Grenze für Kontextschonung. Kontext-Bloat ist ausdrücklicher Prüfgegenstand. Alle Werte sind in Zeichen gemessen.

### Heute gemessen (deutsches Paket, 19 Skills)

| Größe | Wert in Zeichen |
| --- | --- |
| Größte `SKILL.md` | 2.823 |
| Beschreibung eines Skills | höchstens 220, Median 158 |
| Summe aller Beschreibungen | 3.127 |
| Regelkern | 9.575 (1.254 Wörter). Er wird vollständig in `CLAUDE.md` und `AGENTS.md` eingebettet |
| Größte Zusatzdatei in einem Skill-Ordner | 2.632 |

### Dokumentierte Grenzen der Clients

Stand der Recherche: 10.12.2026. Quellen und Zitate stehen in der Beilage `pruefungen/umbau-aios-coding/schritt-2b/client-grenzen.md`.

| Gegenstand | Claude Code | Codex |
| --- | --- | --- |
| `SKILL.md` | Empfehlung unter 500 Zeilen | verweist auf den offenen Standard |
| Beschreibung | In der Liste nach 1.536 Zeichen gekappt. Der offene Standard erlaubt höchstens 1.024 | keine eigene Angabe gefunden |
| Liste der Skills beim Start | Budget von 1 Prozent des Kontextfensters. Darüber fallen Beschreibungen weg | 2 Prozent des Kontextfensters, bei unbekanntem Fenster 8.000 Zeichen |
| Regeldatei | Empfehlung unter 200 Zeilen | 32 KiB als Standardgrenze |

Annahme, in der Beilage nicht belegt: Das Budget für die Liste teilen sich alle Skills eines Clients, auch die aus anderen Quellen als dem AIOS.

### Grenzen

Für Klasse A sind es harte Grenzen, die ein Test im Kern-Repo prüft. Für B und C sperren die Grenzen 1 bis 5 nichts. Der Installer zeigt dort jede Überschreitung in der Vorschau.

| Nr. | Grenze | Wert in Zeichen | Heute |
| --- | --- | --- | --- |
| 1 | `SKILL.md` | höchstens 6.000 | 2.823 |
| 2 | Beschreibung eines Skills | höchstens 300 | 220 |
| 3 | Summe der Beschreibungen von Kern und AIOS Coding je Sprache | höchstens 5.000 | 3.127 |
| 4 | Erzeugte Regeldatei je Client | höchstens 12.000. Nur der Kern trägt dazu bei | 9.575 für den Regelkern |
| 5 | Zusatzdatei in einem Skill-Ordner | höchstens 12.000. Die `SKILL.md` nennt jede Zusatzdatei mit dem Anlass, zu dem sie gelesen wird | 2.632 |
| 6 | Summe der Beschreibungen aller aktiven Module je Client | Der Installer zeigt sie in der Vorschau und warnt über 8.000. Das ist der Wert, den Codex bei unbekanntem Kontextfenster ansetzt | nicht gemessen |
| 7 | Hooks | Im Erfolgsfall keine Ausgabe. Beim Blockieren höchstens 15 Zeilen | keine Hooks |
| 8 | `.aios/PLAN.md` eines Coding-Auftrags | Das Übergabe-Skript warnt über 12.000 | nicht gemessen |

- Grenze 3 zählt auch Skills, die nur auf ausdrücklichen Aufruf starten. Claude Code lädt deren Beschreibung nicht. Für Codex ist das nicht belegt, deshalb zählt der Test vorsichtig alle.
- Fremdpakete in B und C, etwa die HyperFrames-Skills, dürften über den Grenzen 1 und 5 liegen. Gemessen ist das nicht.
- `humanizer` überschreitet Grenze 1 heute um ein Mehrfaches. Er wird deshalb für den Kern gekürzt oder in Zusatzdateien aufgeteilt. Eine gekürzte Fassung sehen die Notizen ohnehin vor.

## 8. Eingaben für Schritt 3

- Umzug von `de/` und `en/` nach `module/kern/`. Betroffen sind die Sprachtabelle `scripts/languages.py`, die Pfadregeln in `scripts/package_rules.py` und die Tests mit festen Pfaden.
- `modul.json` für den Kern anlegen. Die Version wandert aus `scripts/build_package.py` dorthin.
- Der Installer liest Module aus mehreren Modulquellen und führt je Zielpfad das Modul als Eigentümer im Register.
- Zielpfade je Modul festlegen und klären, wie ein Modul den Kern anspricht und wo die Ordner der Erweiterungspunkte liegen.
- Mapping-Dateien je Client und Host: Ablageorte, Agentenfelder, Hook-Ereignisse, Erkennung der Fähigkeiten, Zeitplan.
- Das vollständige Schema von `modul.json` mit dem Format jedes Felds. Dazu gehören die neutralen Namen der Hook-Ereignisse und die erlaubten Werte für das Verhalten bei einem Fehler.
- Ob ein Modul ein Betriebssystem voraussetzen darf, etwa für ein Werkzeug, das nur unter macOS läuft.
- Test für die Kontextgrenzen und Test für die Vollständigkeit des Vertrags.
- Die Stellen mit Firmenbezug aus `pruefungen/umbau-aios-coding/schritt-2-auswahl.md`.
- Pfadangaben im PRD, die mit dem Umzug veralten, etwa `de/vorlagen/projekt` in Abschnitt 8 des PRD, mit Axels Zustimmung nachziehen.
- Den Erweiterungspunkt `kern/timetracking` einrichten: Die zwei Zeilen zum Exportziel verlassen die Referenzen `Externes Schreiben` und `Verbindungen`, und `wochenreview` bekommt den Hinweis auf den Zeitvorschlag.

## 9. Entscheidungen von Axel

Axel hat die acht offenen Wahlen am 11.12.2026 entschieden. Die zwei Entwürfe sind entsprechend angepasst. Die Nummern bleiben stehen, weil andere Stellen auf sie verweisen.

| Nr. | Wahl | Entscheidung | Verworfene Alternative |
| --- | --- | --- | --- |
| 1 | Ablage des Kerns | Der Kern liegt unter `module/kern/`. Alle drei Repos sind gleich aufgebaut, der Installer kennt nur einen Weg | Der Kern bleibt mit `de/` und `en/` in der Wurzel |
| 2 | Coding-Teil des Plans | Eigene Vorlagendatei im Modul `aios-coding`. Der Ablauf-Skill fügt sie beim Start ein. Der Satz im PRD ist angepasst | Die Kernvorlage trägt den Coding-Teil immer |
| 3 | Ausnahmen an den Sperrpunkten | Der Agent trägt Art und Contract-Angabe selbst ein. Die Übergabe listet jede Ausnahme und jede Lockerung. Das Review prüft sie mit zusätzlichen Prüfpunkten über die zwei Prüffragen des PRD hinaus, siehe [coding-ablage.md](coding-ablage.md), Abschnitt 9. Bei Axels Entscheidung waren es drei, nach den zwei Prüfungen durch Codex sind es sechs. Axel hat am 11.12.2026 bestätigt, dass es auch für Build-Dateien bei Liste und Review bleibt | Freigabezeile des Auftraggebers für jeden Schritt der Arten `Refactoring` und `Einrichtung` |
| 4 | Kontextgrenzen | Die Werte aus Abschnitt 7 gelten. Grenze 6 warnt nur. `humanizer` wird für den Kern gekürzt oder aufgeteilt | Strengere oder lockerere Werte. Sperre bei Grenze 6 |
| 5 | Forge-Befehle als Skills | Keiner der vier Befehle wird ein eigener Skill. Der Satz im PRD ist angepasst | `e2e` oder `mcp-builder` als Skill in AIOS Coding |
| 6 | Modulschnitt für B und C | Die Tabellen in 6.3 und 6.4 sind der Ausgangspunkt für Schritt 5 | Anderer Schnitt |
| 7 | Ungeklärte Lizenz in B und C | Der Installer installiert einen Bestandteil erst, wenn Lizenztext und Copyright-Hinweis beiliegen. So verlangt es das PRD | Installierbar mit Warnung |
| 8 | Erweiterungspunkt Zeiterfassung | Der Punkt `kern/timetracking` gehört zur Referenz `Externes Schreiben`, auf die der Regelkern verweist. Zusätzlich weist `wochenreview` auf den Zeitvorschlag hin, wenn das Modul Zeiterfassung installiert ist. Der Kern erkennt das daran, dass im Punkt ein Beitrag liegt, denn den Namen eines Firmenmoduls kennt er nicht | Nur die Referenz, ohne Hinweis in `wochenreview` |

Gründe zu Wahl 5 je Befehl:

- `commit` schreibt Lernpunkte in eine Datei, die es im neuen Ablauf nicht mehr gibt. Was bleibt, sind gezieltes Stagen und eine Commit-Nachricht in festem Stil. Beides regeln die Git-Regeln des jeweiligen Projekts.
- `repo-recon` ist an den Forge-Ordner gebunden. Was es zum Ermitteln des Testbefehls sagt, geht in die Zusatzdatei des Ablauf-Skills zur Phase Plan.
- `e2e` setzt ein fremdes Browser-Werkzeug voraus, das nicht zum Paket gehört. Die Prüfung im laufenden System verlangt schon der Regelkern.
- `mcp-builder` bringt mit 267 Zeilen einen eigenen Phasenablauf mit, der den Ablauf-Skill für einen Sonderfall doppelt.
- Jeder weitere Skill zählt in Grenze 3 mit.

Folge von Wahl 7: Die zwölf Video-Skills und `excalidraw-diagram` lassen sich aus `aios-privat` erst installieren, wenn ihre Lizenzdateien im Repo liegen. Das trifft auch den eigenen Skill `lernvideo`, weil er `hyperframes` braucht. Die Lizenzdateien müssen deshalb vor der Umstellung im Repo liegen.

Folge von Wahl 8: Die Regeln des Exportziels, die heute mit je einer Zeile in den Referenzen `Externes Schreiben` und `Verbindungen` stehen, wandern in das Modul Zeiterfassung. Auf `Verbindungen` verweist heute weder der Regelkern noch ein Skill.

## 10. Ergänzungen zum PRD

Diese Punkte stehen so nicht im PRD und gelten seit Axels Abnahme vom 11.12.2026. Die Ergänzungen zur Ablage in Coding-Projekten stehen in [coding-ablage.md](coding-ablage.md), Abschnitt 12.

- Der Kern ist selbst ein Modul mit Vertrag. Der umgebaute Kern beginnt mit der Version `0.3.0-dev`. Der Zusatz `-dev` zählt bei keinem Versionsvergleich im Vertrag.
- Der Vertrag kennt über die Liste des PRD hinaus die Bestandteile `resources`, `rules`, `jobs`, `mcp` und `setup` und die Felder `extension_points` und `extends`.
- `requires` nennt auch Programme und die Namen von Umgebungsvariablen.
- MCP-Server und Einrichtungsschritte brauchen wie Hooks und Jobs eine eigene Aktivierung. Jobs und MCP-Server nennen ihre Fähigkeiten.
- Einrichtungsschritte laufen vor dem Einschalten von MCP-Servern, Jobs und Hooks desselben Moduls. Scheitert einer, bleiben diese ausgeschaltet.
- Befehle eines Moduls laufen im Ordner des installierten Moduls.
- Fehlt das Modul, das einen Erweiterungspunkt anbietet, wird das erweiternde Modul trotzdem installiert und nur die Ablage in den Punkt zurückgestellt.
- Der Ablauf-Skill prüft beim Start, ob die Hooks von AIOS Coding aktiv sind.
- Hat ein Modul die Sprache der Installation nicht, installiert der Installer die vorhandene Sprache.
- Fehlen bei fremder oder portierter Herkunft Quelle oder Stand, gilt der Bestandteil wie einer mit ungeklärter Lizenz.
- Herkunft und Lizenz lassen sich je Skill angeben. Ein Bestandteil mit ungeklärter Lizenz wird nicht installiert und liegt in Klasse A gar nicht im Repo.
- Feste Abhängigkeiten zwischen B und C gibt es nicht.
- Ein Modul verweist nicht mit relativen Pfaden in ein anderes Modul.
- B und C dürfen einsprachig sein und ihre Tests im Modulordner führen.
- Der Erweiterungspunkt für Zeiterfassung gehört zur Referenz `Externes Schreiben` und zum Skill `wochenreview`.
- Die fachliche ID ist bei Klasse A der deutsche Name.
- Die Aufrufart steht nur in der Quelle des Skills.
- Nur der Kern trägt Regeln, die beim Start geladen werden.
- Die Agentenquelle nennt eine neutrale Modellklasse statt eines Modellnamens.
- Fähigkeiten folgen dem Schema `<bereich>.<art>`. Die Meldung zur Laufzeit kommt vom Skill, nicht vom Installer.
- Erweiterungspunkte sind benannte Ordner, die ein anderes Modul befüllt.

## 11. Bewusst nicht in Schritt 2b

- Zielpfade der Installation, Aufbau des Registers und Format der Mapping-Dateien (Schritt 3).
- Wortlaut der Skills, des Reviewer-Agenten und der Hooks von AIOS Coding (Schritt 4).
- Ob Statuszeilen ein eigenes Vertragsfeld brauchen. Das klärt Schritt 5 mit dem Modul `persoenliche-hooks`.
- Umzug der Dateien in `aios-privat` und `aios-blockbrain` und die Verträge der einzelnen Module (Schritt 5).
- Ordnerstruktur des lokalen Wissensspeichers und Format der Quellen-Konfiguration. Das ist ein Prüfpunkt aus Abschnitt 13 des PRD ohne festen Schritt.
