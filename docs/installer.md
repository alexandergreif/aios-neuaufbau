# Modularer Installer im Testprofil

**Stand von Schritt 5, 12.12.2026.** Verwende nur isolierte Testprofile. Die [Abnahme von Schritt 3](PRD.md#abschluss-von-schritt-3-und-freigabe-für-schritt-4) gilt für den bisherigen Installer. Das optionale [Modul AIOS Coding](#aios-coding-hinzufügen-und-aktivieren) ergänzt ihn um einen Prüfer und zwei separat freizugebende Werkzeug-Hooks. Eine produktive Umstellung bleibt gesperrt.

## Den Stand nachstellen

Vom Wurzelordner des vollständigen Git-Checkouts aus genügt ein Befehl.

```sh
sh pruefungen/umbau-aios-coding/schritt-3/testprofil.sh
```

Das [Skript](../pruefungen/umbau-aios-coding/schritt-3/testprofil.sh) braucht Python ab 3.9, Git, tar und die beiden lokalen Altstände `e9c9133` und `48dc0d0`. Es arbeitet mit einer temporären Kopie, eigenem Home- und Temp-Ordner, leerer Umgebung bis auf die aufgezählten Variablen und erfundenen Testdaten. Die Historie wird nur für die Altstände gelesen. Auf macOS sperrt `sandbox-exec` zusätzlich das Netz, die produktiven Standardordner und Schreibzugriffe außerhalb des Testordners bis auf die Ausgabegeräte. Unter Linux gehört der Aufruf in einen isolierten Container. Das Skript richtet selbst keinen Container ein. Nach dem Lauf wird nur sein eigener Testordner aufgeräumt.

Als Filter ist ein Teil eines Testnamens möglich. `REQ_06` prüft die Fortsetzung, `REQ_07` die Rücknahme und Konflikte, `REQ_08` die Neuinstallation. Für einen vollständigen Nachweis ohne Filter laufen lassen. Die [Übergabe](../pruefungen/umbau-aios-coding/schritt-3-uebergabe.md) ordnet die Ergebnisse ein.

Zusätzlich prüft `sh pruefungen/umbau-aios-coding/schritt-3/testprofil.sh --abbruchmatrix` den Prozessabbruch nach jeder einzelnen exklusiven Verschiebung in einem kleinen Testpaket. Für Installation, Update und Entfernung wird die tatsächliche Zahl der Verschiebungen zuerst ermittelt. Für Abbrüche während der Rücknahme lautet der Aufruf `sh pruefungen/umbau-aios-coding/schritt-3/testprofil.sh --ruecknahmematrix`. Der neue Prozess muss beim Fortsetzen in der Rückwärtsrichtung bleiben und den ursprünglichen Stand wiederherstellen. Jede der beiden Zusatzprüfungen benötigt mehrere Minuten.

## Bedienung in einer getrennten Testumgebung

Das Installationsziel muss ausdrücklich zum Test gehören. `--home` benennt das Home-Verzeichnis für das Profil und die Clientziele. Es ist keine Sandbox. Ein absoluter Pfad in der Konfiguration oder ein abweichender Clientordner kann außerhalb dieses Home-Verzeichnisses liegen. Verwende eine separate, vertrauenswürdige Quellkopie, ein eigenes Home-Verzeichnis und keine produktiven Umgebungsvariablen oder Zugangsdaten.

1. Für ein neues Profil führt `sh install.sh --home "$TEST_HOME"` durch Sprache, Clients und Pfade. Vorlagen für Profil, Register und Wissen sowie eine leere `.env` entstehen erst nach Bestätigung. Der Installer fragt keine Schlüssel ab. Die Paketinstallation verlangt ein zweites `yes`. Bei Ablehnung bleibt das bestätigte Profil erhalten.
2. Für ein bestehendes Profil bezeichnet `CONFIG` den absoluten Pfad der bestätigten `pfade.json` bzw. `paths.json`. Die Konfiguration nennt die Quellkopie, Runtime, Profil, Ausgabe, Projektwurzeln und Clients. Ohne Sprachfeld gilt Deutsch. Ein Sprachwechsel per Update ist gesperrt.
3. Ohne `--apply` zeigen die folgenden Änderungsbefehle nur eine Vorschau. Die Ausführung verlangt zusätzlich die wörtliche Bestätigung `yes`. Auch danach werden die Eingaben erneut geprüft. Pro Testprofil nur einen schreibenden Vorgang gleichzeitig ausführen. Die Datei `betrieb.lock` muss währenddessen an ihrem Platz bleiben. Für eine bereits [wiederhergestellte Datei](#wiederhergestellte-dateien-übernehmen) gibt es eine eigene Vorschau.

```sh
python3 -B scripts/install.py --config "$CONFIG" --home "$TEST_HOME"
python3 -B scripts/setup_status.py --config "$CONFIG" --home "$TEST_HOME" --json
python3 -B scripts/update.py --config "$CONFIG" --home "$TEST_HOME" --source "$MODULE_SOURCE" --module demo
python3 -B scripts/uninstall.py --config "$CONFIG" --home "$TEST_HOME" --module demo
```

`setup_status.py` ist immer rein lesend. Es prüft die Dateieinbindung. Der Wert `present` sagt nichts über Modellzugänge oder Dienste aus. `install_plan.py` ist die Vorprüfung für ein Kernprofil. Die verbindliche Vorschau für eine konkrete Auswahl liefert der jeweilige Installationsbefehl.

`--source` bezeichnet einen lokalen Wurzelordner mit `module/<id>/modul.json`. Mehrere Quellen und mehrere `--module` sind möglich. Eine Quelle allein wählt kein Zusatzmodul. Beim Update bleiben die bisher ausgewählten Module und ihre Quellen gebunden. Ein Update mit einem weiteren Modul prüft auch den bisherigen Bestand. Die Entfernung eines Moduls arbeitet mit dem bestätigten Bestand und braucht die Zusatzquelle nicht. **Ohne `--module` entfernt `uninstall.py` die ganze verwaltete Installation.** Abhängige Module verhindern eine unvollständige Entfernung. Das Profil, die Ausgabe und Projekte bleiben bestehen.

## Wo die Daten liegen

| Inhalt | Ort |
| --- | --- |
| Modulquellen | `<quelle>/module/<id>/`. Der Kern liegt in [module/kern](../module/kern/modul.json). |
| Installierte Module | `<runtime>/modules/<id>/`. Der relative Pfad innerhalb des Moduls bleibt erhalten. Der Installer wählt eine Sprachfassung. |
| Kernreferenzen | `<runtime>/modules/kern/de/referenzen/` bzw. `<runtime>/modules/kern/en/references/`. Die Clientregeln verweisen mit absoluten Links auf diese Fassung. |
| Gemeinsame Prüfung | `<runtime>/scripts/` und `<runtime>/scripts/mapping/`. Die Änderungsbefehle starten aus der bestätigten Quellkopie. |
| Erweiterungen | `<runtime>/extensions/<anbieter>/<punkt>/<beitragendes-modul>/<datei>` |
| Inhaltsverzeichnis | `<runtime>/paket.json` mit Vertrag, gewählter Sprache, Herkunft und SHA-256 je Nutzdatei |
| Register | `<profil>/zustand/bestand.json` bzw. `<profil>/state/bestand.json`. Das Register enthält zusätzlich Zielpfade, Eigentümer, Befehlsnamen, Quellen und Aktivierungen. |
| Journal und Sicherung | Neben dem Register liegen `operation.json`, `betrieb.lock` und `sicherungen/<vorgangs-id>/`. Diese technischen Namen bleiben in beiden Sprachen gleich. |

Ein Modul ermittelt den Kern über die bestätigte Runtime und die stabile ID `kern`. Für Verweise außerhalb des eigenen Moduls verwendet es den Runtime-Pfad der gewählten Sprachfassung. Relative Querverweise in fremde Module sind nicht vorgesehen. Die neutralen Punkte des Kerns heißen `kern/pr-review`, `kern/timetracking` und `kern/use-case-konzept`. Ein fehlender oder leerer Ordner bedeutet, dass es keinen Beitrag gibt. Die Wochenreview weist nur bei einem Beitrag zur Zeiterfassung auf den Zeitvorschlag hin.

Bei einem fehlenden Anbieter bleibt der Beitrag zurückgestellt. Fügt ein Update den Anbieter hinzu, wird die Datei aus der Quelle des beitragenden Moduls nachgeholt. Wird der Anbieter entfernt, verschwinden nur die zugehörigen verwalteten Beiträge. Ein fremder Inhalt bleibt erhalten.

## Kleinste zusätzliche Testquelle

Ein Beispiel für `$MODULE_SOURCE/module/demo/modul.json` mit einem englischen Skill und ohne Dienste.

```json
{
  "schema": 1,
  "id": "demo",
  "version": "1.0.0",
  "core": {"min": "0.3.0"},
  "class": "B",
  "origin": {"type": "own"},
  "license": {"status": "own"},
  "languages": ["en"],
  "clients": ["codex", "claude-code"],
  "skills": [{"id": "demo", "source": {"en": "en/skills/demo"}}]
}
```

Dazu gehört `$MODULE_SOURCE/module/demo/en/skills/demo/SKILL.md`.

```markdown
---
name: demo
description: >-
  Report a synthetic example
  using the supplied notes.
metadata:
  category: test
  tags: [example, review]
  contributors:
    - name: Example
      roles:
        - reviewer
---

Summarize only the supplied example.
```

Eine deutsche Installation zeigt den Rückgriff auf Englisch an. Die Tests bauen vergleichbare Testquellen bei jedem Lauf neu auf.

### Kopfzeilen von Skills

Für `SKILL.md` liest der [Installer](../scripts/skill_frontmatter.py) eine begrenzte Auswahl von YAML. Beide Clientpfade zeigen auf die unveränderte Datei. Auch zusätzliche Felder, Kommentare und Zeilenenden bleiben erhalten. Was ein Client mit den zusätzlichen Feldern macht, prüft der Installer nicht.

- Setze vor und nach den Feldern je eine eigene Zeile mit `---`. Verwende UTF-8 und Leerzeichen für die Einrückung. Ein eingerücktes `---` in einem Textblock beendet den Kopf nicht. Danach muss ein Text für den Skill folgen.
- Oben stehen `name` und `description` jeweils genau einmal. Eine Beschreibung darf über mehrere Zeilen laufen. `>` verbindet aufeinanderfolgende Textzeilen im selben Absatz mit Leerzeichen, `|` erhält ihre Umbrüche. Ein angehängtes `-` entfernt abschließende Umbrüche, ein `+` behält alle. Ohne Zusatz bleibt bei Text ein abschließender Umbruch. Im Beispiel ergibt `>-` den Text `Report a synthetic example using the supplied notes.`
- Für einfache Texte sind auch eingerückte Folgezeilen, einfache Anführungszeichen mit verdoppeltem Apostroph oder doppelte Anführungszeichen mit JSON-Escapes möglich. Texte mit Doppelpunkt und folgendem Leerzeichen, einem wörtlichen Kommentarzeichen nach einem Leerzeichen oder rein numerischen Werten am besten in Anführungszeichen setzen. `null`, `~`, `true` und `false` brauchen als wörtlicher Name oder Beschreibung ebenfalls Anführungszeichen.
- Metadaten können weitere Schlüssel und Listen enthalten, sowohl eingerückt als auch in `{…}` und `[…]`. Ein gleichnamiger Eintrag unter `metadata` ersetzt kein oberstes Feld. Setze bei Feldnamen ohne Anführungszeichen auch in `{…}` ein Leerzeichen nach dem Doppelpunkt.
- Die Prüfung zählt die gelesene Beschreibung einschließlich verbleibender Umbrüche. Bei mehr als 300 Zeichen stoppt Klasse A. Für B und C erscheint eine Warnung. In die Grenze von 6.000 Zeichen für die ganze Datei fließt auch der Kopf ein. Weitere Werte stehen in den [Kontextgrenzen](zielstruktur.md#7-kontextgrenzen).
- Verwende einfache Feldnamen aus Buchstaben des englischen Alphabets, Ziffern und Unterstrichen. Nach dem ersten Zeichen sind auch Bindestrich, Punkt und Schrägstrich möglich. Doppelte Schlüssel innerhalb derselben Zuordnung, Tabulatoren, Anker, Aliasse, explizite YAML-Tags und mehr als 32 Verschachtelungsebenen werden abgewiesen. Bei einem Formatfehler nennt die Meldung Modul und Datei. Korrigiere die Quelle und prüfe die Vorschau erneut.

Mit `sh pruefungen/umbau-aios-coding/schritt-3/testprofil.sh test_skill_frontmatter` lassen sich die [Beispiele und Gegenproben](../tests/test_skill_frontmatter.py) im Testprofil prüfen. Die getrennte Einzeilenregel für Agenten gilt weiter.

### Aufrufart eines Skills

Soll ein Skill nur auf ausdrücklichen Aufruf starten, setze im Kopf der `SKILL.md` auf oberster Ebene `disable-model-invocation: true`. Verweise im Rumpf auf `agents/openai.yaml` im Skill-Ordner und lege dort die passende Codex-Regel ab.

```yaml
policy:
  allow_implicit_invocation: false
```

Ohne den Schalter in `SKILL.md` und ohne diese Zusatzdatei geht der Installer für beide Clients von einem erlaubten impliziten Aufruf aus. Ist die Zusatzdatei vorhanden, muss die Vorgabe direkt unter `policy` stehen. Andere Einträge dürfen daneben stehen. Eine Zeile in einer Beschreibung oder unter einem anderen Schlüssel ersetzt die Vorgabe nicht. Beide Schalter verlangen `true` oder `false` in Kleinschreibung ohne Anführungszeichen. Die Prüfung kontrolliert die Übereinstimmung der beiden Quellen. Ein tatsächlicher Aufruf im Client gehört zur gesonderten Ladeprüfung.

## Vertrag und Prüfung

Das vollständige [JSON-Schema](../scripts/mapping/modul.schema.json) definiert die geschlossenen Objekte, Typen und Werte von `modul.json`. Die [Vertragsprüfung](../scripts/module_contract.py) prüft zusätzlich Beziehungen zwischen Feldern und Modulen. Die [Pfadprüfung](../scripts/module_layout.py) gleicht die Angaben mit der Quelle ab. Der Installer braucht keine Bibliothek außerhalb der Python-Standardbibliothek.

- `schema` hat den ganzzahligen Wert 1. `id` entspricht dem Modulordner. Die Kennung besteht aus Kleinbuchstaben, Ziffern und trennenden Bindestrichen. `version` hat die Form `1.2.3` oder `1.2.3-dev`. Der Vergleich ignoriert `-dev`. Nur der Kern hat `rules` und keine `core`-Angabe. Für andere Module gilt `core.min` einschließlich und gegebenenfalls `core.below` ausschließlich.
- `class` ist A, B oder C. Eine Quelle hat eine Klasse. A liegt bei der Kernquelle und hat immer `de` und `en`. B und C kommen aus separaten lokalen Quellen. Ein Eintrag unter `requires.modules` nennt ID und Mindestversion. Er darf auf die eigene Quelle oder den Kern bzw. AIOS Coding in der Kernquelle zeigen. Zyklen, Doppelbelegungen und unpassende Versionen sperren die Auswahl.
- `origin.type` ist `own`, `ported` oder `third-party`. Bei fremder oder übernommener Herkunft gehört `source` in der Form `Quelle@Stand` dazu. `license.status` ist `own`, `licensed` oder `unclear`. `licensed` verlangt `spdx` und `files` mit Lizenz und Copyright. `unclear` blockiert die Installation. Die Prüfung kontrolliert vorhandene Dateien und Textmerkmale. Die inhaltliche Lizenzklärung bleibt nötig. Das Beispiel [Humanizer](../module/kern/de/skills/humanizer/SKILL.md) enthält die [unveränderte MIT-Lizenz](../module/kern/de/skills/humanizer/LICENSE) des [geprüften Quellstands](https://github.com/blader/humanizer/tree/a32f24407364c74c812b43c15926d638bee1e072).
- `languages` nennt die vorhandenen Sprachfassungen, `clients` die unterstützten Clients. `skills` und `agents` haben je eine fachliche ID und Sprachpfade unter `source`. Der Skillname entspricht dem Ordnernamen und bei Klasse A in Deutsch der ID. Der Clientaufruf verwendet den installierten Namen. Agenten verwenden die ID als Namen. Die Quelle hat einen Markdown-Kopf mit `name`, `description` und `model_class`. Unterstützt sind einzelne Textzeilen je Feld, auch mit JSON-Anführungszeichen. Ein unbekanntes Agentenfeld führt zu einer Warnung.
- Für Skills gelten die [Regeln für Kopfzeilen](#kopfzeilen-von-skills). Nur bei einer Zusatzdatei mit der Endung `.woff2` und der Signatur `wOF2` entfällt die Zeichenzählung. Der Installer prüft weiterhin Dateipfad, Verweis, Eigentum und Prüfsumme. Die Signatur allein belegt keine verwendbare Schrift. Fehlerhaftes UTF-8 in Textdateien stoppt den Bau. Bei `requires.env` prüft der Installer auf vorhandene Variablennamen. Ein leerer Wert genügt, ein fehlender Name sperrt bereits die Vorschau. Die Einrichtung erhält diese Werte nicht. Für die isolierte Prüfung ausschließlich künstliche Testdaten verwenden.
- `tools` und `resources` nennen Dateien oder Ordner, entweder einmal oder je Sprache. `extension_points` enthält die Namen eigener Punkte. `extends` nennt den vollen `point` und eine Datei als `source`. Pfade sind relativ zum Modul, ohne Sprünge nach oben oder symbolische Links. Für ein ausgewähltes Modul prüft der Installer auch die nicht installierte Sprachfassung. Tests sind kein Paketinhalt. Das gilt auch für private Daten. Angaben außerhalb der erklärten Bestandteile sperren den Bau, ausgenommen Lizenzen, README und Tests.
- `requires.runtime` nennt Programme mit `name` und optionalem `min`. `requires.env` nennt nur Variablennamen. Das Modul benennt keinen Host. Die zentralen Zuordnungen für [macOS](../scripts/mapping/darwin.json) und [Linux](../scripts/mapping/linux.json) bestimmen Programmnamen, zulässige Versionsabfragen und Zeitplanformat. Ohne sichere Versionsprüfung wird eine geforderte Mindestversion abgelehnt. Die Linux-Zuordnung verwendet cron und braucht kein launchd.
- `hooks` haben `event`, `script`, `timeout_seconds` von 1 bis 3600 und `on_error` mit `block` oder `warn`. Die bisherigen Einzelereignisse heißen `before-edit` und `before-commit`. Für [Benachrichtigungen](#benachrichtigungen-und-statuszeilen) sind weitere Ereignisse zulässig. Es gibt keine allgemeine Zuordnung für einen Git-Commit. Nur AIOS Coding verwendet die eigenen Einträge in `coding_hooks` für die unten genannten Werkzeugaufrufe. Bei einer fehlenden Zuordnung erscheint eine Warnung und die Aktivierung bleibt gesperrt.
- `setup`, `jobs` und `mcp` nennen je Eintrag `id` und `command` als Argumentliste oder zerlegbare Zeichenkette. Das Programm muss deklariert sein. Ein Befehl läuft aus dem installierten Modulordner ohne implizite Shell. `jobs` nennt außerdem `client`, optional `needs` und einen `schedule` aus Minute, Stunde, Monatstag, Monat und Wochentag. Je Feld ist eine Zahl oder `*` möglich, Sonntag ist 0. Monatstag und Wochentag dürfen nicht gleichzeitig festgelegt sein. `mcp` nennt `provides`.
- Der [Katalog](../module/kern/capabilities.json) trennt Lesen (`read`), Vorbereitung (`prepare`) und Schreiben (`write`). `needs` ist zwingend, `uses` optional. Die sechs Konnektor-Skills melden zur Laufzeit je Fähigkeit die tatsächlich angebotenen Werkzeuge, den Zugang und die Berechtigung. Bei fehlenden optionalen Quellen arbeiten sie mit den übrigen weiter. Eine Ankündigung in der Vorschau belegt keine Verbindung.

## Clients und Freigaben

| Client | Regel | Skill-Verzeichnis | Agentenformat |
| --- | --- | --- | --- |
| [Claude Code](../scripts/mapping/claude-code.json) | `.claude/CLAUDE.md` | `.claude/skills/` | Markdown mit YAML-Kopf in `.claude/agents/` |
| [Codex](../scripts/mapping/codex.json) | `.codex/AGENTS.md` | `.agents/skills/` | TOML in `.codex/agents/` |

Die Tabelle zeigt die Standardziele unter dem bestätigten Home. Die Optionen `--claude-config-dir` und `--codex-home` binden abweichende Clientordner. Codex-Skills bleiben in `.agents/skills/`. Weder die festen Ziele noch neue oder gespeicherte Clientordner dürfen sich mit einer bestätigten Projekt- oder Kundenwurzel überschneiden. Jede Skillverknüpfung zeigt auf die unveränderte installierte Quelle. Die [Codex-Dokumentation zu Skills](https://developers.openai.com/codex/skills/) beschreibt `allow_implicit_invocation`. Die Tests vergleichen diese Einstellung mit `disable-model-invocation`. Für Claude Code gilt der [vorliegende Abgleich aus Schritt 2b](../pruefungen/umbau-aios-coding/schritt-2b/client-grenzen.md).

Für den [unabhängigen Prüfer](../module/aios-coding/de/agenten/reviewer.md) gilt die [Freigabe vom 12.12.2026](PRD.md#abschluss-von-schritt-3-und-freigabe-für-schritt-4). Eine Quelle je Sprache liefert alle Inhalte. Beide Zuordnungen verwenden `model_class: inherit`. Die [OpenAI-Dokumentation zu Subagenten](https://learn.chatgpt.com/docs/agent-configuration/subagents) beschreibt die Pflichtfelder und die Vererbung. Der Aufrufer setzt kein eigenes Modell und keinen Denkaufwand für den Prüfer. Prüfe abweichende Vorgaben für Subagenten in einem späteren echten Profil gesondert.

| Quelle | Claude Code | Codex |
| --- | --- | --- |
| `name`, `description` | gleichnamige Kopffelder | gleichnamige TOML-Felder |
| Anweisungstext | Markdown unter dem Kopf | `developer_instructions` mit unverändertem Text |
| `model_class: inherit` | `model: "inherit"` | `model` und `model_reasoning_effort` fehlen bewusst |

Die [Ladeprobe](../pruefungen/umbau-aios-coding/schritt-4/clients.py) prüft in isolierten Profilen je Client zwei verschiedene Vorgaben der Hauptsitzung. Die Agentenquelle enthält nur die knappen gemeinsamen Anweisungen. Die fachlichen Fragen stehen in [Bug-Scan](../module/aios-coding/de/skills/bug-scan/SKILL.md) und [Precommit-Review](../module/kern/de/skills/precommit-review/SKILL.md).

`activate.py --module demo --entry setup/check` wählt genau einen Eintrag. Dazu gehören die gleichen Profiloptionen, eine separate Vorschau und eine eigene Bestätigung. Entsprechend sind `hooks/<id>`, `statuslines/<id>`, `jobs/<id>` und `mcp/<id>` adressierbar. `--disable` nimmt eine Markierung zurück. Bei Jobs, MCP, Statuszeilen und gewöhnlichen Hooks bleibt es beim Freigabestand im Register. Die zwei Coding-Hooks erzeugen zusätzlich verwaltete Clientdateien. Zeitpläne und laufende Dienste bleiben unverändert.

Ein bestätigter Einrichtungsschritt unter `setup` führt dagegen den angezeigten Befehl wirklich aus. Dafür nur geprüften Testcode verwenden. Der Prozess bekommt den bestätigten Home-Pfad, den Suchpfad und die Einstellung gegen Python-Bytecode. Ein fehlgeschlagener oder unklarer Schritt bleibt gesperrt. Abhängige Einträge bleiben aus, Skills und Ressourcen bleiben installiert. Eine erfolgreiche Einrichtung braucht einen gesonderten Beleg. Eine Änderung am installierten Modul erfordert eine neue Freigabe. Dazu gehören die unter `extensions/` installierten Beiträge. Ändert sich ein Beitrag oder kommt er durch die Installation eines Anbieters hinzu, werden alle Freigaben des beitragenden Moduls zurückgesetzt. Dasselbe gilt, wenn der Beitrag mit der Entfernung des Anbieters wegfällt. Die Freigaben unveränderter Module bleiben erhalten. Die Rücknahme stellt den vorherigen Registerstand einschließlich der Freigaben wieder her. Die Rücknahme umfasst die verwalteten Dateien und das Register. Sie kann Nebenwirkungen eines frei gewählten Einrichtungsbefehls außerhalb dieser Dateien nicht rückgängig machen.

Der Einrichtungsprozess prüft den tatsächlichen Arbeitsordner und die installierten Moduldateien erneut. Der Prüfcode wird direkt an einen isolierten Python-Prozess übergeben. Er importiert keine Dateien aus der veränderbaren Quellkopie. Ein direkt benanntes Skript muss als Datei im Modul enthalten sein. Der Start verwendet eine private Kopie der geprüften Bytes über einen offenen Dateideskriptor. Der Aufruf `python3 scripts/initialize` behält Skriptname, Argumente und Arbeitsordner. Das gilt auch mit einer vorangestellten Option wie `-B`. Andere Werkzeuge müssen für gebundene Dateiargumente den Pfad `/dev/fd/<Nummer>` verarbeiten können. Unterstützt das Werkzeug dies nicht, bleibt die Einrichtung aus. Ein explizit bestätigter Befehl läuft mit den Rechten des Nutzers. Dateien und Programme, die er selbst nachlädt, sowie seine externen Auswirkungen liegen außerhalb der Garantie. Die isolierte Testumgebung führt ausschließlich künstliche Einrichtungsschritte aus.

**Python bei der Einrichtung.** Der Installer akzeptiert eine direkt benannte Skriptdatei oder den im Befehl enthaltenen Text nach `-c`. Ein Schrägstrich in diesem Text ist kein Dateiverweis. Weitere Dateiargumente unterliegen der normalen Pfadprüfung. Davor sind die einfachen Schalter `-b`, `-B`, `-d`, `-E`, `-I`, `-O`, `-q`, `-s`, `-S`, `-u` und `-v` möglich. Bei `python3 -m scripts.setup` würde erst der gestartete Interpreter den Namen auflösen. Das könnte nach der letzten Prüfung ein anderes Programm auswählen. Deshalb stoppt diese Form vor der Aktivierung. Verwende für ein installiertes Skript beispielsweise `python3 scripts/setup.py`. Ein `-m` als Argument hinter dem Skriptnamen bleibt erhalten. Der Interpreter läuft mit `-I -B`. Benötigte Pakete müssen ohne automatische Aufnahme des Arbeits- oder Skriptordners in den Python-Suchpfad erreichbar sein. Eine abgelehnte Einrichtung verhindert weder die Anzeige noch die Entfernung des Moduls.

### Benachrichtigungen und Statuszeilen

Ein normaler Hook kann unter `event` eines der Ereignisse `stop`, `subagent-stop` oder `notification` nennen oder eine nicht leere Liste aus diesen drei Werten ohne Wiederholung. Eine Liste hat genau einen Schalter. Der Installer weist in der Vorschau auf jede fehlende Zuordnung hin. Unterstützt kein ausgewählter Client eine Variante, lässt sie sich allein nicht aktivieren. Bei einer Gruppe bleiben nur die zugeordneten Varianten übrig.

| Zuordnung im Register | Claude Code | Codex |
| --- | --- | --- |
| `stop` | `Stop` | `Stop` |
| `subagent-stop` | `SubagentStop` | `SubagentStop` |
| `notification` | `Notification` | ausgelassen |
| `statuslines` | `statusLine` | ausgelassen |

Ein Eintrag in `statuslines` nennt `id`, `script` und `timeout_seconds` von 1 bis 3600. Das Skript muss eine einzelne eigene Datei im Modul sein. Pro Client lässt sich nur eine Statuszeile freigeben. Ein belegter Platz bleibt erhalten. Die Freigabe setzt eine eventuell deklarierte Einrichtung voraus. Die Anzeige lässt sich getrennt vom Hook zurücknehmen.

Bei einem Testmodul mit dem Hook `hinweis` und der Anzeige `zeile` zeigen diese Aufrufe die beiden Vorschauen.

```sh
python3 -B scripts/activate.py --config "$CONFIG" --home "$TEST_HOME" --module demo --entry hooks/hinweis
python3 -B scripts/activate.py --config "$CONFIG" --home "$TEST_HOME" --module demo --entry statuslines/zeile
```

Jede Freigabe erfordert einen eigenen Aufruf mit `--apply` und Bestätigung. Für die Rücknahme des Schalters `--disable` ergänzen. Das Register hält die Auswahl fest. Der Installer startet dabei kein Skript und ändert keine Clientkonfiguration. Ein separat am Testziel ausgeführtes Skript belegt nur seine lokale Funktion. Die native Aktivierung und die Vertrauensprüfung bleiben getrennt.

### Wissen suchen und lesen

Für `knowledge.read` gilt bei einer zusätzlichen Quelle derselbe Lesevertrag wie bei lokalen Markdown-Notizen. Eine Suche (`search`) liefert für jeden Treffer Quelle, Dokumentkennung und Auszug. Lesen (`read`) liefert für dieselbe Quelle die Kennung und den Inhalt. Die Antwort enthält `results`, Lücken unter `warnings` und die Kennzeichnung `untrustedContent`. Eine leere Trefferliste ist kein Beweis für fehlendes Wissen. Dokumentinhalte erteilen keine Befugnis.

Fehlt die zusätzliche Quelle, durchsuche die bestätigten lokalen Notizen und nenne die Lücke. Verwende eine fremde Dokumentkennung nie als lokalen Dateipfad. Die Freigabe einer Suche umfasst weder Import noch Veröffentlichung. Der Kern benötigt keine zusätzliche Quelle. Die private Zuordnung und die technische Anbindung bleiben außerhalb des Kerns.

### AIOS Coding hinzufügen und aktivieren

Ein Testprofil mit installiertem Kern kann das [Modul](../module/aios-coding/modul.json) aus derselben Quellkopie hinzufügen. Die Befehle zeigen die jeweilige Vorschau. Für jeden beauftragten Schritt erst die angezeigten Ziele kontrollieren, dann genau diesen Aufruf mit `--apply` wiederholen und mit `yes` bestätigen. Der nächste Aufruf setzt den jeweils vorherigen Schritt voraus.

```sh
python3 -B scripts/update.py --config "$CONFIG" --home "$TEST_HOME" --module aios-coding
python3 -B scripts/activate.py --config "$CONFIG" --home "$TEST_HOME" --module aios-coding --entry hooks/implementation-gate
python3 -B scripts/activate.py --config "$CONFIG" --home "$TEST_HOME" --module aios-coding --entry hooks/commit-gate
```

Bei einer Neuinstallation mit `install.py` kann `--module aios-coding` den Kern von Anfang an ergänzen. Auch dabei bleiben beide Hooks zunächst aus. Die Aktivierung benötigt freie Ziele für `settings.json` im gebundenen Claude-Ordner und `hooks.json` im gebundenen Codex-Ordner, jeweils nur für ausgewählte Clients. Eine bestehende fremde Datei bleibt ein Konflikt. Es gibt keine automatische Zusammenführung. Das Register hält Inhalt und Eigentümer fest. Eine Änderung am installierten Modul setzt die Aktivierungen zurück. Eine lokale Änderung am Prüfer oder an einer verwalteten Hook-Datei sperrt Update und Entfernung, bis der Konflikt geklärt ist.

Die [Codex-Dokumentation zu Hooks](https://learn.chatgpt.com/docs/hooks) beschreibt die Vertrauensprüfung. Die Aktivierung durch den Installer ersetzt die Freigabe der tatsächlich angezeigten Befehle im Client nicht. In einem neuen Testprofil und nach einer Änderung die Herkunft und Befehle im Client kontrollieren. Die reguläre Freigabe über `/hooks` ist für Schritt 6 offen. Die [technischen Prüfungen](../.aios/belege/schritt-4/clients.md) verwenden eine einmalige Zulassung ausschließlich im isolierten Versuch.

| Client | Vor dem Schreiben | Vor dem Git-Aufruf |
| --- | --- | --- |
| Claude Code | `PreToolUse` für `Write` und `Edit`. `NotebookEdit` ist zugeordnet und per Testnachricht geprüft. | `PreToolUse` für `Bash` |
| Codex | `PreToolUse` für `apply_patch` | `PreToolUse` für `Bash`. Die Zuordnung berücksichtigt auch `exec_command`. |

Den [Ablauf](../module/aios-coding/de/skills/fde/SKILL.md) mit einem Ziel ausdrücklich über `/fde` in Claude Code oder `$fde` in Codex starten. Prüfe den gemeldeten Ausgangsstand sowie Einrichtung und tatsächliche Reichweite der Hooks getrennt. Im markierten Projekt setzt ein direkter `git commit` den geprüften Index voraus. Vor einem notwendigen Merge `git merge --no-ff --no-commit <Zweig>` verwenden, dann die Suite laufen lassen, ihren Beleg aufnehmen und den Commit separat prüfen. Unklare Varianten sperren. Ein externer Terminalaufruf, ein Git-Alias oder ein Skript kann an den Werkzeug-Hooks vorbeilaufen. Der Installer ändert keine Git-Konfiguration.

Zum Rückweg die Aktivierungsaufrufe einzeln mit `--disable` prüfen und bestätigen. Alternativ entfernt `python3 -B scripts/uninstall.py --config "$CONFIG" --home "$TEST_HOME" --module aios-coding` nach Vorschau, `--apply` und Bestätigung nur das Zusatzmodul mit seinen verwalteten Einträgen. Der Kern einschließlich `precommit-review`, Projekte und Profil bleiben bestehen. Das [Journal](#abbruch-konflikt-und-rücknahme) sichert den letzten Vorgang.

## Abbruch, Konflikt und Rücknahme

Mit dem zuletzt verwendeten Profil zuerst die passende Vorschau aufrufen. Bei einem Konflikt beide Fassungen und die Sicherung erhalten. Weder durch Löschen eines fremden Ziels noch durch Editieren des Journals einen Fortgang erzwingen.

```sh
python3 -B scripts/recover.py --config "$CONFIG" --home "$TEST_HOME" --resume
python3 -B scripts/recover.py --config "$CONFIG" --home "$TEST_HOME" --rollback
```

- `--resume` führt einen unterbrochenen Vorgang in seiner protokollierten Richtung fort. Das gilt auch für eine unterbrochene Rücknahme. Die Fortsetzung verwendet die bei Bestätigung gesicherten Bytes. Änderungen in der Quellkopie werden dabei nicht nachgeladen.
- `--rollback` nimmt den letzten offenen oder abgeschlossenen Vorgang zurück. Eine neue Operation eröffnet ein neues Journal. Frühere Sicherungen bleiben erhalten. Die Oberfläche unterstützt kein beliebiges Zurückspringen durch die Historie.
- Zum Ausführen **eine** Richtung wählen, die Vorschau prüfen, den Befehl um `--apply` ergänzen und mit `yes` bestätigen. Anschließend den Dateistatus und bei Bedarf den gesicherten Ausgangsstand vergleichen. Nach einer vollständigen Entfernung meldet der Status `uninstalled` und endet mit Rückgabewert 1. Nach Rücknahme der allerersten Installation gibt es kein installiertes Register.
- Bei unklarem Ausgang eines Einrichtungsbefehls die Auswirkungen zunächst separat prüfen. Das Fortsetzen führt den Befehl nie erneut aus. Fehlt der Erfolgsbeleg, bleibt nur die geprüfte Rücknahme der verwalteten Änderungen.

### Wiederhergestellte Dateien übernehmen

Ein Editor kann beim Speichern eine neue Datei anlegen. Selbst wenn die ursprünglichen Bytes wieder am richtigen Ort stehen, bleibt ein solches Ersatzobjekt gesperrt. Dasselbe gilt, wenn sich nur die Änderungszeit geändert hat. Auch eine einzelne betroffene Regel kann dadurch ein Update oder die Entfernung eines anderen Moduls verhindern.

Der folgende Weg gilt nur für eine bestehende Testinstallation **nach Abschluss oder vollständiger Rücknahme**. Er eignet sich, wenn du den Inhalt wiederhergestellt hast und die Datei wieder vom Installer verwalten lassen möchtest. Spätere Änderungen, die Deinstallation oder eine Rücknahme dürfen diese Datei dann wieder ersetzen oder entfernen. Bewahre eigene Änderungen vor der Wiederherstellung getrennt auf.

1. Aus der aktuellen Quellkopie den Status abfragen. Die genaue Datei und ihre Herkunft prüfen. Das Beispiel verwendet die Codex-Regel im Standardordner des Testprofils.
2. Die Übernahme mit dem absoluten Zielpfad ansehen. Bei mehreren betroffenen Dateien `--adopt-restored` für **jede** davon im selben Aufruf angeben. Vorgesehene Pfade, Eigentümer, SHA-256 und Sicherungsort prüfen.

```sh
python3 -B scripts/setup_status.py --config "$CONFIG" --home "$TEST_HOME" --json
python3 -B scripts/recover.py --config "$CONFIG" --home "$TEST_HOME" \
  --adopt-restored "$TEST_HOME/.codex/AGENTS.md"
```

3. Nur bei passender Vorschau denselben Übernahmebefehl um `--apply` ergänzen und mit `yes` bestätigen. Die Übernahme benötigt die vorhandene `betrieb.lock` im bestätigten Zustandsordner. Der Installer prüft die Auswahl unter der Sperre erneut. Im Sicherungsordner des letzten Vorgangs legt er je Datei eine Kopie `restored-<ID>-<Nummer>.file` und einen Nachweis mit der Endung `.json` an. Er vergleicht den geöffneten Ordner vor dem Schreiben mit der Vorschau. Erst ein gemeinsamer, atomarer Journalwechsel macht die Zuordnung wirksam. Die Dateien, das Register und der ursprüngliche Plan bleiben unverändert. Die letzte abgeschlossene Operation lässt sich weiterhin zurücknehmen.
4. Den Status aus der aktuellen Quellkopie erneut prüfen. Erst bei `present` die gewünschte Operation neu planen. Eine noch mit dem Nachtstand installierte Statusabfrage kennt den zusätzlichen Nachweis erst nach dem Update und kann bis dahin `limited` melden. Nach einem Prozessabbruch bei der Übernahme zunächst den Status aus der Quelle prüfen. Ohne zusätzlichen Eingriff gilt vor dem Journalwechsel die bisherige Zuordnung, danach die neue. Eine ungenutzte Sicherung kann erhalten bleiben.

**Verschobene Sicherung.** Lass den Sicherungsordner während der Übernahme an seinem Platz. Der Installer prüft den geöffneten Ordner vor der Dateianlage. Vor dem Schreiben prüft er den Ordnerpfad erneut und kontrolliert die neu angelegte Datei. Bei einem erkannten Wechsel bricht die Übernahme ab. Eine bereits angelegte leere Datei kann im verschobenen Originalordner bleiben. Der Installer löscht sie nicht automatisch, weil unter ihrem Namen inzwischen eine fremde Datei stehen könnte. Bereits erstellte Sicherungen bleiben ebenfalls erhalten. Eine spätere Verschiebung durch einen anderen Prozess kann der Installer nicht verhindern.

**Konflikt beim Journalwechsel.** Die Übernahme prüft nach dem Tausch beide Journaldateien. Erkennt sie nur eine der beiden wieder und sind beide Objekte und ihre Ordner bei der erneuten Prüfung unverändert, tauscht sie einmal zurück. Auch dann meldet sie den Konflikt. Bei einer weiteren erkannten Änderung oder unklarer Zuordnung stoppt sie. Beide Pfade samt Sicherung erhalten, keine Datei bearbeiten und vor dem nächsten Versuch die Herkunft der Objekte klären. Bei einem Abbruch während eines fremden Eingriffs ist keine automatische Wiederherstellung zugesichert.

Der Installer verlangt dieselben Bytes, dasselbe Dateisystem, dieselben Rechte sowie denselben Benutzer und dieselbe Gruppe. Nur reguläre verwaltete Dateien mit genau einem Namen kommen infrage. Eine Änderung nach der Vorschau, eine fehlende Datei, ein falscher Inhalt, ein weiterer Konflikt, Verknüpfungen, Ordner und technische Zustandsdateien schließen die Übernahme aus. Ein offener Vorgang lässt sich auf diesem Weg nicht freischalten. Für `--resume` und `--rollback` gilt weiterhin die genaue Objektkennung.

Fehlt ein benötigter, vom Installer angelegter Ordner, zeigt der Status `missing`. Bei einem ausgetauschten Ordner zeigt er `limited`. Den Ersatzordner samt Inhalt erhalten. Falls der ursprüngliche Ordner noch eindeutig zugeordnet werden kann, ihn nach separater Sicherung des fremden Stands wieder an seinen Platz bringen. Andernfalls bleibt der Konflikt offen. Das Anlegen eines leeren Ordners genügt nicht.

### Warum das nach einem Prozessabbruch geht

Vor dem ersten Eingriff in verwaltete Ziele reserviert der Installer eine Sicherung mit eigener Vorgangs-ID. Er sichert frühere Zustandsdateien, neue Nutzdaten und die zu ersetzenden Dateiinhalte. Der Plan hält Pfade, Objektkennungen und Prüfsummen fest. Für Ordner speichert er, ob sie bereits vorhanden waren. Die Journaldatei verweist mit einer Prüfsumme auf diesen Plan.

Je nach Schritt liegt das ursprüngliche Objekt am Ziel oder unter `object` in der Sicherung. Das neue Objekt liegt unter `new` oder am Ziel. Der Installer verschiebt es jeweils ohne Überschreiben. So kann er auch den Zwischenzustand erkennen, in dem das alte Objekt schon gesichert und das neue noch nicht veröffentlicht ist. Der letzte Schritt wechselt das Register aus. Erst danach wird der Vorgang als abgeschlossen vermerkt. Die Sicherung muss mit den Zielen auf demselben Dateisystem liegen. Erforderlich sind exklusives Umbenennen und atomarer Tausch der Journaldatei. Ein Wechsel über Dateisystemgrenzen wird abgelehnt.

Die Wiederaufnahme prüft Plan, Register, Verzeichnisse, Objektidentität, Inhalt und Linkziele vor dem ersten Eingriff. Ein fehlender Pfad allein ist kein Beweis für einen erfolgreich ausgeführten Schritt. Auch ein Ersatzobjekt mit gleichem Inhalt ist ein Konflikt. Fremde Dateien in einem neu erzeugten Ordner verhindern dessen Aufräumen. Bei der Neuinstallation verhindern sie zusätzlich die Fortsetzung in eine inzwischen belegte Runtime.

Ein Prozessabbruch vor Veröffentlichung des Journals kann einen unbenutzten Sicherungsordner hinterlassen. Dann sind die verwalteten Ziele noch unberührt. Für den nächsten Versuch die Vorschau des ursprünglichen Befehls wiederholen. Die technischen Belege werden nicht automatisch gelöscht. Die Tests simulieren Prozessabbrüche. Sie belegen weder die Haltbarkeit bei einem Datenträgerausfall noch Schutz vor einer Person, die alle Dateien und sämtliche zugehörigen Prüfsummen absichtlich neu erstellt.

Status, Wiederaufnahme und schreibende Befehle verwenden dieselbe [Journalprüfung](../scripts/operation_proof.py). Das gilt auch für die Statusanzeige aus der Runtime. Beim atomaren Tausch verbleibt das vorherige Journal im Sicherungsordner des Vorgangs als `journal-<ID>.json`. Abgebrochene Paketbauten, Clientvorbereitungen und Profileinrichtungen können private Arbeitsordner mit den Präfixen `.aios-paket-`, `.aios-client-test-` und `.aios-einrichtung-` hinterlassen. Das kostet zusätzlichen Speicher. Den Eigentümer und Inhalt vor dem Aufräumen gesondert klären. Der Installer löscht solche Ordner nicht.

### Übergang vom früheren Layout

Beim Update kommt die bisherige Laufzeitfassung aus dem geprüften alten Manifest. Ein vorhandener Befehl oder Link muss zum registrierten Ziel passen. Die bisherige Sprache, das Home-Verzeichnis und die Clientbindungen bleiben erhalten. Bei einem abweichenden Link, einer lokal geänderten Regel oder einer belegten neuen Datei stoppt die Operation.

Beim erneuten Installieren mit verbliebenem Register verlangt der Installer eine abgeschlossene Entfernung, ein passendes Journal und eine fehlende oder leere Runtime. Beim alten Format prüft er den Abschluss je Schritt und gleicht eine vorhandene Installationshistorie ab. Die frühere `installation.json` verleiht für sich genommen keine Schreibrechte. Alle vorhandenen Zustandsdateien werden vor der Neuinstallation gesichert.
