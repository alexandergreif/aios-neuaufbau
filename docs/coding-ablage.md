# Ablage und Kennungen in Coding-Projekten

Stand 12.12.2026. Axel hat die Festlegungen aus Schritt 2b am 11.12.2026 mit offenen Punkten für Schritt 4 abgenommen. Die [damalige Übergabe](../pruefungen/umbau-aios-coding/schritt-2b-uebergabe.md) dokumentiert die Prüfungen 1 bis 10. Die sieben Vorgaben und Korrekturen der zehnten Prüfung stehen jetzt in den Detailabschnitten. [Abschnitt 13](#13-offene-punkte-für-schritt-4) nennt Entscheidungen, Tests und Grenzen. Die Abnahme von Schritt 4 liegt bei Axel.

Maßgeblich ist das [PRD](PRD.md), vor allem Abschnitte 6, 7 und 14. Zur [Zielstruktur](zielstruktur.md) kommen hier die Regeln für die Projektdateien. [Skripte](../module/aios-coding/scripts) und [Hooks](../module/aios-coding/hooks) teilen sich die Prüfungen. Die zusätzlichen Festlegungen stehen in Abschnitt 12, die Grenzen in Abschnitt 9.

## 1. Geltung

- Die Festlegungen gelten nur in Projekten, deren Plan die Zeile `Modus: aios-coding` trägt. Der Ablauf-Skill setzt sie beim Start. Ohne die Zeile bleiben alle Hooks still.
- Der Modus gilt, wenn die Zeile im letzten Commit, im Index oder im Arbeitsbaum steht. Am Sperrpunkt Commit gilt er damit auch, wenn nur der Plan des anstehenden Commits die Zeile enthält. Wer sie nur im Arbeitsbaum löscht, schaltet die Sperren damit nicht ab, solange sie im Index oder im letzten Commit steht. Der Sperrpunkt Commit lehnt jeden Commit ab, der die Zeile entfernt oder ändert, solange sie im letzten Commit steht. Den Modus beendet nur der Auftraggeber selbst, mit einem Commit außerhalb des Clients. Commits mit Code-Änderungen seit der Basis, in deren Plan die Zeile fehlt, listet die Übergabe, siehe Abschnitt 7.
- AIOS Coding setzt ein Git-Repository voraus. Hat das Repository noch keinen Commit, zählt als letzter Commit der leere Stand.
- Der Start prüft die gesonderte [Aktivierung der Hooks](installer.md#aios-coding-hinzufügen-und-aktivieren). Er prüft Register, Clientordner und Hashes, meldet eine fehlende oder unklare Einrichtung und nennt die im isolierten Versuch beobachteten Werkzeugaufrufe. Das Vertrauen und die Wirkung in der jeweiligen Sitzung müssen getrennt nachgewiesen werden.
- Beim Start sind die Klassen Code, Build, Test und Contract ohne uncommittete Änderung. Sonst meldet der Ablauf-Skill das und setzt die Modus-Zeile nicht. Ein Repository ohne Commit, in dem schon Dateien liegen, bekommt deshalb zuerst einen Commit.
- Der Ablauf-Skill legt die Notizdatei an, bevor er die Modus-Zeile setzt.
- Kennungen, Dateinamen der Testbelege und Feldnamen in JSON sind in Deutsch und Englisch gleich. Für Überschriften und Statuswörter lesen die Skripte beide Sprachen.
- Die Sprache eines Projekts erkennt das Skript an der Notizdatei: `NOTIZEN.md` steht für die deutschen Namen, `NOTES.md` für die englischen. Liegen beide oder keine vor, bricht es mit einer Meldung ab.

## 2. Ordner im Projekt

```
.aios/
├── PLAN.md               Plan mit Coding-Teil
├── NOTIZEN.md            Entscheidungen und Befunde
├── config.json           nur bei Abweichung von den Standardwerten
├── contracts/
│   └── REQ-01-export.md
└── belege/
    ├── REQ-02/
    │   ├── red.json      Rot-Beleg
    │   └── test.json     letztes Testergebnis zur Kennung
    ├── suite.json        letzter Lauf der ganzen Suite
    ├── bug-scan.md       letzter Bug-Scan
    ├── review.md         letztes Code-Review
    └── uebergabe.md      Stand je Anforderung und noch nötige Entscheidung
prototyp/                 in der Projektwurzel, steht in .gitignore
```

In einem englischen Projekt heißen die Dateien `NOTES.md` und `handover.md` und der Ordner `evidence/`. `contracts/` heißt in beiden Sprachen gleich.

`.aios/` wird committet, auch `belege/`. Je Kennung und Art liegt nur der letzte Beleg im Ordner, ältere Stände stehen in der Git-Historie. Nach einem Merge werden Testergebnisse und der Beleg der Suite neu erzeugt, statt Konflikte von Hand zu lösen. Für Rot-Belege gilt die Regel zum Merge in Abschnitt 9.

## 3. Coding-Teil im Plan

Der Coding-Teil ist ein eigener Abschnitt in `.aios/PLAN.md`. Die vier Abschnitte der Kernvorlage bleiben unverändert.

```markdown
## Coding

Modus: aios-coding
Basis: `4c1d9e2`
Testbefehl: `python3 -m unittest discover -s tests`
Testbefehl je Kennung: `python3 -m unittest discover -s tests -k {req_ident}`

### Anforderungen

| Kennung | Anforderung | Abnahme |
| --- | --- | --- |
| REQ-01 | Der Export schreibt eine Datei je Woche. | Datei liegt nach dem Lauf im Zielordner. |
| REQ-02 | Fehlt der Zielordner, bricht der Export mit einer Meldung ab. | Meldung nennt den Pfad. |

### Offene Entscheidungen

| Kennung | Entscheidung |
| --- | --- |
| DEC-01 | Dateiformat des Exports |

### Schritte

| Nr. | Schritt | Anforderungen | Art | Contract | Wartet auf | Status |
| --- | --- | --- | --- | --- | --- | --- |
| S1 | Testgerüst einrichten | | Einrichtung | nein | | erledigt |
| S2 | Abbruch bei fehlendem Zielordner | REQ-02 | Verhalten | nein | | in Arbeit |
| S3 | Export schreiben | REQ-01 | Verhalten | ja | DEC-01, S2 | offen |

### Freigaben

Diese Zeilen schreibt nur der Auftraggeber.
```

### Schreibweisen

| Gegenstand | Schreibweise |
| --- | --- |
| Anforderung | `REQ-01`, `REQ-02` und so weiter. Die Stellenzahl ist im Projekt einheitlich, Standard sind zwei Stellen. Eine Kennung wird nie neu vergeben. Eine gestrichene Anforderung bleibt mit dem Vermerk „entfällt“ stehen |
| Offene Entscheidung | `DEC-01`, `DEC-02` und so weiter. Die Frage bleibt im Plan. Nur ein ausdrücklicher Beschluss in den Notizen löst die Abhängigkeit |
| Schritt | `S1`, `S2` und so weiter. Auch eine Schrittnummer wird nie neu vergeben |
| Anforderungen eines Schritts | Kennungen, getrennt durch Komma und Leerzeichen |
| Art eines Schritts | `Verhalten`, `Refactoring` oder `Einrichtung`, siehe Abschnitt 9 |
| Contract | `ja`, wenn der Schritt Schnittstellenverhalten ändert oder bestehende Daten, Konfiguration oder installierte Dateien verändert. Sonst `nein` |
| Wartet auf | Kennungen der Entscheidungen und Schritte, von denen der Schritt abhängt, getrennt durch Komma und Leerzeichen. Das ist die Markierung abhängiger Schritte |
| Status eines Schritts | `offen`, `in Arbeit`, `erledigt` oder `entfällt` |
| Basis | Der Commit, auf dem der Auftrag aufsetzt, in der Kurzform von Git. Ohne Commit steht dort `leer`. Das bezeichnet den leeren Ausgangsstand und braucht kein Commit-Objekt. Der Ablauf-Skill trägt die Basis beim Start ein und nennt sie in seiner Startmeldung. Bug-Scan, Review und die Listen der Übergabe beziehen sich auf alle Änderungen seit der Basis |
| Testbefehl | Der Befehl, der die ganze Suite startet. Hat ein Projekt mehrere Testwerkzeuge, fasst es sie in einem Befehl zusammen |
| Testbefehl je Kennung | Der Befehl, der nur die Tests einer Kennung startet. Platzhalter: `{req}` wird zu `REQ-01`, `{req_ident}` zu `req_01` |
| Freigabe für einen Prototyp | `Freigabe Prototyp: <Name>, <Datum>, Frage: <Beobachtungsfrage>`. Der Agent schreibt diese Zeile nie |
| Senkrechter Strich im Text | In einer Tabellenzelle als `\|` |

Beide Testbefehle sind Pflicht. In einem Projekt ohne lauffähigen Test stehen sie spätestens im ersten Commit des Einrichtungsschritts. Findet das Skript eine Tabellenzeile, die es nicht lesen kann, bricht es mit der Zeilennummer ab und rät nicht.

### Wann eine Entscheidung zählt

Für den Export in Schritt `S3` kann die Frage nach dem Format offen bleiben, während `S1` und `S2` weiterlaufen. Erst nach der Entscheidung steht in `NOTIZEN.md` eine eigene Zeile wie `DEC-01 [entschieden]: CSV`. Im englischen Projekt lautet sie in `NOTES.md` entsprechend `DEC-01 [decided]: CSV`. Die Kennung muss im Plan stehen. Nach dem Doppelpunkt folgen ein Leerzeichen und der tatsächliche Beschluss. Die Markierung bestätigt den Status. Ob der Text einen erteilten Beschluss richtig wiedergibt, prüft ein Mensch.

Die Kennung steht genau einmal am Zeilenanfang, ohne Einrückung oder Aufzählungszeichen. Beispiele in Markdown-Codeblöcken zählen nicht. Ein HTML-Kommentar verbirgt dagegen nichts. Beginnt eine Zeile in einem mehrzeiligen Kommentar mit der Kennung, entscheidet sie nichts, zählt aber als weiterer Eintrag. Ein so auskommentierter alter Eintrag neben dem gültigen Beschluss lässt die Abhängigkeit also bestehen, bis er gelöscht ist. Steht der Kommentarbeginn in derselben Zeile vor der Kennung, etwa `<!-- DEC-01: noch offen -->`, beginnt die Zeile nicht mit der Kennung und ist kein Eintrag. Die genauen Grenzfälle stehen im [Vertrag zu REQ-12](../.aios/contracts/REQ-12-entscheidungsstatus.md). `DEC-01: noch offen`, `DEC-01: CSV`, eine leere Antwort oder mehrere Einträge mit derselben Kennung lassen die Abhängigkeit bestehen. Bei alten Notizen erst den Beschluss prüfen und gegebenenfalls die bestehende Zeile von Hand aktualisieren. Bei unklarer Lage nachfragen. Keine automatische Umschreibung. Persönliche Freigabezeilen bleiben getrennt.

### Status

Im Plan stehen nur vier Status. Der Agent setzt sie. Alles Weitere berechnet das Skript aus Plan, Notizen und Belegen und zeigt es in der Übergabe. So kann der Plan nicht behaupten, was die Belege nicht hergeben.

| Im Plan | Bedeutung |
| --- | --- |
| `offen` | Noch nicht begonnen |
| `in Arbeit` | Begonnen. Es ist höchstens ein Schritt in Arbeit |
| `erledigt` | Umgesetzt |
| `entfällt` | Gestrichen, bleibt zur Nachvollziehbarkeit stehen |

| Berechnet | Gilt für | Bedingung |
| --- | --- | --- |
| wartet | Schritte, die `offen` oder `in Arbeit` sind | Unter „Wartet auf“ steht eine Entscheidung ohne eindeutigen Beschluss in den Notizen oder ein Schritt, der nicht `erledigt` ist |
| umgesetzt | Schritte, die `in Arbeit` oder `erledigt` sind | Alle Kennungen des Schritts stehen nach der Tabelle in Abschnitt 7 auf `grün`. Trägt der Schritt keine Kennung, gilt für die Suite ein grüner Beleg nach Abschnitt 7 |
| geprüft | Schritte, die `erledigt` sind | Der Schritt ist umgesetzt, und Bug-Scan und Code-Review gelten nach Abschnitt 7 für den aktuellen Stand. Ihr Ergebnis zeigt die Übergabe daneben |

Plan und Notizen können im letzten Commit, im Index und im Arbeitsbaum verschieden stehen. Der erste Sperrpunkt und die Übergabe lesen Plan und Notizen im Arbeitsbaum, also den Status und die übrigen Spalten der Schritte, die Tabelle Anforderungen, die Basis und die Entscheidungen. Am Sperrpunkt Commit zählen Plan und Notizen des anstehenden Commits, also die Fassung im Index. Eine Entscheidung, die nur im Arbeitsbaum steht, gibt deshalb keinen Commit frei. Der Index zählt daneben für die Änderungslisten der Übergabe, siehe Abschnitt 7. Für die Modus-Zeile gilt Abschnitt 1, für Testbefehle und Konfiguration gelten die Abschnitte 7 und 10.

Ein Schritt darf nur `in Arbeit` sein, wenn er nicht wartet. Das Skript prüft das beim Start des Schritts und an den Sperrpunkten. Der Agent setzt einen Schritt erst auf `erledigt`, wenn er umgesetzt ist. Bei einem Schritt mit Kennungen lässt er dafür die Tests jeder Kennung am Endstand laufen und prüft, dass ihr Stand `grün` ist. Der Sperrpunkt Commit prüft das nicht, er prüft die Suite. Ist ein Schritt `erledigt`, aber nicht umgesetzt, zeigt die Übergabe das. Für die Wiederaufnahme in einer neuen Sitzung nennt die zuletzt erzeugte Übergabe den letzten geprüften Schritt. Das ist der geprüfte Schritt, der zuletzt auf `erledigt` gesetzt wurde. Die Reihenfolge liest das Skript aus den Commits auf der Linie der ersten Elternteile. Für jeden Schritt zählt der jüngste Commit, der ihn neu auf `erledigt` setzt: In seinem Plan ist der Schritt `erledigt`, im Plan seines ersten Elternteils nicht. Fehlt der Elternteil, zählt der leere Stand. Ein Commit, der kein Merge-Commit ist, setzt höchstens einen Schritt neu auf `erledigt`, siehe Abschnitt 9. Schließt der Agent mehrere Schritte ab, committet er jeden Abschluss einzeln. Die Reihenfolge ist damit die der Commits. Ein Abschluss, der noch nicht committet ist, zählt als der jüngste, und die Übergabe nennt ihn mit dem Vermerk „vorläufig“. Noch nicht committet ist ein Abschluss, wenn der Schritt im Arbeitsbaum `erledigt` ist und im letzten Commit einen anderen Status hat oder fehlt. Gleichstand heißt: Bei mehreren geprüften Schritten ist derselbe Commit der jüngste, der sie neu auf `erledigt` setzt, oder ihre Abschlüsse sind noch nicht committet. Dann zählt von ihnen der Schritt, der in der Tabelle Schritte weiter unten steht. Unter den Commits kommt das nur noch bei einem Merge-Commit vor oder bei einem Commit, den die Sperre nicht geprüft hat, etwa weil er außerhalb des Clients, ohne aktiven Modus oder in einem vorgespulten Zweig entstanden ist. Der nächste offene Schritt steht im Plan. Bei jedem Commit zählt der Index, auch ohne Code. Höchstens ein Schritt ist in Arbeit.

Eine einmal erledigte Schrittnummer beginnt nur mit einem eigenen Commit ohne Code von `erledigt` auf `in Arbeit` erneut. Auch wenn sie zwischenzeitlich auf `offen` oder `entfällt` stand oder fehlte, wird vor der Wiederöffnung erst `erledigt` wiederhergestellt. Der Agent setzt ihn dafür wieder auf `in Arbeit` und committet diesen Wechsel ohne Code-Änderung, bevor er neue Tests oder neuen Code schreibt. Der Sperrpunkt Commit lehnt einen Commit mit Code-Änderung ab, der einen Schritt von `erledigt` auf `in Arbeit` setzt, siehe Abschnitt 9. Steht der Schritt im letzten Commit noch auf `erledigt` und nur im Arbeitsbaum auf `in Arbeit`, ist die Wiederöffnung nicht committet. Das Skript schreibt dann keinen Rot-Beleg für ihn, und der erste Sperrpunkt lehnt Code-Änderungen ab. Mit dem Commit der Wiederöffnung beginnt der Schritt für die Sperrpunkte neu: Seine früheren Rot-Belege sind nicht mehr verankert und gelten nicht weiter. Bei der Art `Verhalten` braucht jede Kennung einen neuen Rot-Beleg, der diesen Commit nennt, siehe Abschnitt 7. Fehlt dieser Commit und steht der Schritt im Vorgänger und im Commit auf `erledigt`, ordnet der Sperrpunkt Commit die Code-Änderung diesem Schritt nicht zu. Ist kein anderer Schritt `in Arbeit`, lehnt er ab. Die Übergabe listet jeden erneut begonnenen Schritt, siehe Abschnitt 7.

## 4. Kennung im Testnamen

Ein Test gehört zu einer Anforderung, wenn sein Name die Kennung trägt. Es gibt genau zwei Schreibweisen:

- `REQ-01`, wo der Testname freier Text ist, etwa `test("REQ-01: Export schreibt eine Datei je Woche")`.
- `req_01`, wo der Testname ein Bezeichner ist, etwa `def test_req_01_export_schreibt_datei()`.

Die Zahl ist dieselbe wie im Plan. Auf die Kennung folgt keine weitere Ziffer, damit `req_01` nicht auch `req_010` trifft. Ein Test darf mehrere Kennungen tragen, und eine Kennung darf in mehreren Testdateien stehen. Das Skript sucht die Kennungen in den Dateien der Pfadklasse Test.

## 5. Contract

Ein Contract hält vor der Implementierung fest, was von außen beobachtbar gelten soll. Er liegt als Markdown-Datei unter `.aios/contracts/`. Der Dateiname beginnt mit der ersten Kennung, gefolgt von einem Kurznamen: `REQ-01-export.md`. Maßgeblich für die Zuordnung ist die Kopfzeile „Anforderungen“, nicht der Dateiname. Trägt ein Schritt keine Anforderung und sagt seine Spalte Contract `ja`, etwa ein Einrichtungsschritt, der eine bestehende Testkonfiguration ändert, steht im Kopf statt „Anforderungen“ die Zeile „Schritt“ mit der Schrittnummer, etwa `Schritt: S1`. Der Dateiname beginnt dann mit der Schrittnummer: `S1-testaufbau.md`. Das Skript ordnet den Contract über diese Zeile zu.

```markdown
# Contract: Export der Wochendatei

Anforderungen: REQ-01
Schnittstelle: Befehl `export --woche <KW>`

## Sollfall

Beobachtbar aus Sicht des Aufrufers: Eingabe, Ergebnis, Ort des Ergebnisses.

## Fehler- und Grenzfälle

Jeder vereinbarte Fall mit Eingabe und erwarteter Reaktion.

## Bestand und Rückfallweg

Was erhalten bleiben muss und wie der alte Zustand zurückkommt, wenn der Schritt bestehende Daten, Konfiguration oder installierte Dateien ändert. Sonst „entfällt“.

## Tests

Namen der Tests, die diesen Contract aus Sicht des Aufrufers prüfen. Ändert der Schritt Bestand, steht hier auch der Test, der Erhalt und Rückfallweg tatsächlich durchspielt.
```

- Die vier Abschnitte sind Pflicht. Das Skript prüft, dass sie vorhanden und nicht leer sind und dass jede genannte Kennung und jeder genannte Schritt im Plan steht.
- Sagt die Spalte Contract eines Schritts `ja`, verlangen der erste Sperrpunkt und der Sperrpunkt Commit den vollständigen Contract, bei jeder Art des Schritts. Vollständig heißt: Zu jeder Kennung des Schritts gibt es einen Contract, der sie in der Kopfzeile nennt und die Prüfung oben besteht. Trägt der Schritt keine Anforderung, gibt es einen solchen Contract mit seiner Schrittnummer. Auch bei einem Schritt ganz ohne Code prüft das Skript beim Start den Contract im Arbeitsbaum und beim Abschluss im Index.
- Ein maschinenlesbares Schema, etwa OpenAPI, darf im Projekt liegen. Der Contract verweist dann darauf. Träger bleibt die Markdown-Datei.

## 6. Stand-Fingerprint

Der Fingerprint ist eine Prüfsumme über die Dateien, die für eine Prüfung zählen. Er beschreibt den Stand, der geprüft wurde, so wie Git ihn führt. Die Grenze steht unten bei den Folgen. Er hängt nicht am Commit und erfasst auch uncommittete Dateien.

1. **Dateiliste.** Alle von Git erfassten Dateien und alle nicht erfassten, die nicht ignoriert sind. Im Arbeitsbaum gelöschte Dateien fallen heraus.
2. **Auswahl.** Es zählen nur die Pfadklassen Code, Build, Test und Contract, siehe Abschnitt 8.
3. **Je Datei zwei Angaben**, so wie `git add` sie für den aktuellen Stand im Arbeitsbaum eintragen würde. Das gilt für erfasste und nicht erfasste Dateien gleich. Es zählt der Arbeitsbaum, nicht ein früher gestagter Inhalt. Für den Modus gelten die Einstellungen `core.fileMode` und `core.symlinks` des Repos so wie bei `git add`. Der Modus ist `100644` für eine normale Datei, `100755` für eine ausführbare, `120000` für einen symbolischen Link und `160000` für ein Untermodul. Die Objektkennung steht in voller Länge und in Kleinbuchstaben. Für eine normale Datei ist es der Wert von `git hash-object <pfad>`, damit zählen Zeilenenden nach den Regeln des Repos. Für einen symbolischen Link ist es die Kennung seines Linktexts, nicht die des Ziels. Für ein Untermodul ist es dessen aktueller Commit.
4. **Je Datei ein Eintrag** aus Modus, einem Leerzeichen, Objektkennung, einem Tabulator, Pfad und einem Nullbyte. Der Pfad ist relativ zur Wurzel des Repos, mit `/` getrennt und in den Bytes, in denen Git ihn führt, ohne Anführungszeichen und ohne Maskierung.
5. **Vier Teilsummen**, je eine für `code`, `build`, `test` und `contract`: SHA-256 über die aneinandergehängten Einträge der Klasse, nach den Bytes des Pfads aufsteigend sortiert. Eine Klasse ohne Datei hat die Prüfsumme der leeren Eingabe. Eine Teilsumme sind 64 Hexzeichen in Kleinbuchstaben.
6. **Gesamtwert** `total`: SHA-256 über vier Zeilen in der festen Reihenfolge `code`, `build`, `test`, `contract`. Jede Zeile besteht aus dem Namen, einem Leerzeichen, den 64 Hexzeichen der Teilsumme und einem Zeilenvorschub.

Ein Beleg speichert alle fünf Werte, jeden mit dem Vorsatz `sha256:`.

**Prüfwert.** An diesem Beispiel lässt sich eine Umsetzung prüfen. Das Repo nutzt SHA-1 als Objektformat, wandelt keine Zeilenenden um und hat `core.fileMode` eingeschaltet. Es enthält zwei Dateien. Jede Zeile endet mit einem Zeilenvorschub, die Einrückung sind vier Leerzeichen.

| Klasse | Modus | Pfad | Inhalt | Objektkennung |
| --- | --- | --- | --- | --- |
| Code | `100755` | `src/export.py` | eine Zeile `print("ok")`, zusammen 12 Bytes | `c9f9b6de4b0e0cba90f57d7def9794978b8f4408` |
| Test | `100644` | `tests/test_export.py` | zwei Zeilen `def test_req_01():` und eingerückt `assert True`, zusammen 35 Bytes | `2a238d3369bb7dc80e42e0e0a797fde9a4d0c731` |

| Wert | Ergebnis |
| --- | --- |
| `code` | `c314b63e5f14214bf3ac3819494bb3c52db1adefc6f5305d50b84281b97be70e` |
| `build` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `test` | `9eac08ec3b8f6991014f1efea7cbaafb3f09ecb4012aab3a120507a7c6b409df` |
| `contract` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `total` | `058becb695af3ba635edf7eb5ecdc69eb15212611eba438fbc44bc231e04ff1e` |

Verliert `src/export.py` nur das Ausführungsrecht, wird `code` zu `29bfce2e0339edaf85a113fcbc4d2cf581cc751ea693514bc01635d73a7a58cb`.

Folgen:

- Ändert sich Inhalt oder Modus einer Datei aus Code, Build, Test oder Contract so, wie Git sie führt, kommt dort eine Datei dazu oder fällt eine weg, gelten Testergebnisse, Bug-Scan und Review als veraltet.
- Änderungen an Doku, am Plan, an den Notizen und an den Belegen selbst ändern den Fingerprint nicht.
- Ein unveränderter Stand hat denselben Fingerprint. Gültige Ergebnisse werden wiederverwendet.
- Die Teilsummen erlauben gezielte Fragen, etwa ob sich seit einem Beleg nur der Code geändert hat.
- Verändert ein Testlauf selbst den Fingerprint, etwa durch Zwischendateien, meldet das Skript die betroffenen Dateien. Sie gehören in `.gitignore`.
- Der Fingerprint folgt Git. Bei abweichenden Bytes durch Normalisierung oder abweichendem Ausführungsrecht bei `core.fileMode=false` kann der Test andere Eingaben sehen. `fingerprint` und Übergabe weisen darauf hin. Ein externer Git-Filter oder ein nicht prüfbares Untermodul sperrt die Messung. Ignorierte Dateien bleiben eine Grenze.

## 7. Belege

Belege schreibt ein Skript, nicht das Modell. Belege zu Tests sind JSON-Dateien, Belege zu Bug-Scan und Review sind Markdown-Dateien mit festem Kopf.

### Belege zu Tests

| Datei | Entsteht | Inhalt |
| --- | --- | --- |
| `belege/REQ-02/red.json` | vor der Implementierung, wenn der Rot-Lauf gelingt | Der Test zur Kennung scheitert wie erwartet |
| `belege/REQ-02/test.json` | nach jedem Lauf zur Kennung, auch nach einem Rot-Lauf | Letztes Ergebnis der Tests zur Kennung |
| `belege/suite.json` | nach jedem Lauf der Suite | Letztes Ergebnis der ganzen Suite |

| Feld | Inhalt |
| --- | --- |
| `schema` | Version des Belegformats, zuerst `1` |
| `kind` | `red`, `test` oder `suite` |
| `requirement` | Genau eine Kennung. Bei `suite` entfällt das Feld |
| `step` | Nur bei `red`: die Nummer des Schritts, der beim Lauf in Arbeit war |
| `reopen_commit` | Nur bei `red`: die Kennung des Commits, der den Schritt zuletzt von `erledigt` wieder auf `in Arbeit` gesetzt hat. Wurde der Schritt nicht erneut begonnen, ist das Feld leer |
| `fingerprint` | Die fünf Werte aus Abschnitt 6 zum Zeitpunkt des Laufs |
| `config` | Die Fassung der Projektkonfiguration, mit der das Skript gerechnet hat, siehe Abschnitt 10 |
| `command` | Der ausgeführte Befehl |
| `exit_code` | Rückgabewert des Befehls |
| `tests_matched` | Zahl der gelaufenen Tests, deren Name die Kennung trägt. Bei `suite` entfällt das Feld |
| `tests_run` | Zahl aller gelaufenen Tests |
| `tests_failed` | Namen der gescheiterten Tests |
| `test_files` | Nur bei `red`: die Testdateien, die die Kennung tragen, je mit ihrer Objektkennung |
| `expected` | Nur bei `red`: der Fehlertext, den der Agent vor dem Lauf als erwartet erklärt |
| `result` | `red`, `green` oder `error` |
| `output_tail` | Die letzten höchstens 40 Zeilen der Ausgabe |
| `created` | Zeitpunkt in UTC |

### Wann ein Beleg gilt

Ein Rot-Beleg gilt für einen Schritt, wenn alle drei Bedingungen zutreffen:

1. **Ergebnis.** Der Rot-Lauf hat das Ergebnis `red`: Der Befehl scheitert, mindestens ein gescheiterter Test trägt die Kennung, und kein gescheiterter Test ist ohne sie. Der erwartete Fehlertext steht in der Fehlermeldung jedes gescheiterten Tests, der die Kennung trägt.
2. **Schritt.** Das Feld `step` nennt den Schritt, der gerade bearbeitet wird. Ein Rot-Beleg aus einem früheren Schritt gilt nicht weiter. Ändert ein späterer Schritt das Verhalten derselben Anforderung, braucht er einen neuen Rot-Beleg. Wurde der Schritt erneut begonnen, nennt das Feld `reopen_commit` den Commit seiner jüngsten Wiederöffnung. Sonst ist es leer. Ein Rot-Beleg aus der Zeit vor der Wiederöffnung gilt damit nicht weiter, auch wenn der Code-Stand wieder derselbe ist. Die jüngste Wiederöffnung bestimmen Skript und Sperrpunkte auf der Linie der ersten Elternteile. Steht der Schritt im letzten Commit auf `erledigt` und im Arbeitsbaum auf `in Arbeit`, ist die Wiederöffnung nicht committet, und kein Rot-Beleg erfüllt die Bedingung Schritt. Sonst gehen sie vom jüngsten Commit, in dessen Plan der Schritt `in Arbeit` ist, zurück bis zum ersten Commit, in dessen Plan er nicht `in Arbeit` ist. Fehlt der Elternteil, zählt der leere Stand. Ist der Schritt dort `erledigt`, ist der Commit danach die jüngste Wiederöffnung. Sonst, oder wenn der Schritt in keinem Commit `in Arbeit` ist, wurde er nicht erneut begonnen. Bei früher erledigten Nummern ist ein übersprungener Übergang ungültig. Eine fehlende Zeile oder ein Zwischenstatus löscht die Pflicht zur Wiederöffnung nicht.
3. **Zeitpunkt.** Der Beleg ist vor der ersten Code-Änderung des Schritts entstanden. Geprüft wird das in drei Lagen. Der erste Code-Commit eines Schritts ist dabei der erste Commit mit Code-Änderungen, der nach der Regel „Ein Commit, ein Schritt“ aus Abschnitt 9 zu ihm gehört, seit der Schritt zuletzt auf `in Arbeit` gesetzt wurde. Wie die Sperrpunkte ihn finden, steht in Abschnitt 9. Verankert sind die Rot-Belege eines Schritts nur, solange diese Suche seinen ersten Code-Commit findet.
   - **Vor dem ersten Code-Commit.** Die Teilsumme `code` des Belegs entspricht der des letzten Commits. Das prüft der erste Sperrpunkt bei jedem Schreiben.
   - **Am ersten Code-Commit.** Der Sperrpunkt Commit prüft für jede Kennung des Schritts: Der Rot-Beleg gehört zu dem Stand, der committet wird, und seine Teilsumme `code` entspricht der des Vorgängers dieses Commits. Hat der Commit keinen Vorgänger, zählt der leere Stand. Erst wenn der Commit steht, sind die Belege verankert. Bei seiner eigenen Prüfung zählt er also noch nicht als erster Code-Commit.
   - **Danach.** Mit dem ersten Code-Commit sind die Rot-Belege aller Kennungen des Schritts verankert. Für den Schritt gelten nur noch diese Belege in der Fassung dieses Commits. Der erste Sperrpunkt verlangt, dass sie unverändert im Arbeitsbaum liegen. Der Sperrpunkt Commit lehnt jeden Commit ab, der einen von ihnen ändert oder entfernt, solange der Schritt `in Arbeit` ist oder mit diesem Commit `erledigt` wird. Das gilt auch für einen Merge-Commit. Ein später erzeugter Rot-Beleg gilt für diesen Schritt nicht.

**Testdateien bis zur Verankerung.** Axel hat am 12.12.2026 entschieden, dass jede unter `test_files` verzeichnete Datei bis einschließlich des ersten Code-Commits am selben Pfad als reguläre Datei der Klasse Test vorhanden sein muss. Beim Schreiben zählt der Arbeitsbaum, beim ersten Code-Commit der Index. Der Inhalt darf sich ändern. Die Übergabe nennt solche Änderungen für das Review.

Vor der Verankerung darf ein neuer Rot-Lauf einen Rot-Beleg ersetzen, solange der Code dem letzten Commit entspricht. Hat sich der Code seit dem letzten Commit schon geändert, überschreibt das Skript einen gültigen Rot-Beleg des laufenden Schritts nicht. Einen verankerten Rot-Beleg überschreibt es nicht, solange sein Schritt `in Arbeit` ist. Kommt nach der Verankerung eine Kennung zum Schritt dazu, lässt sich für sie kein Rot-Beleg mehr erzeugen. Sie gehört in einen neuen Schritt.

Die neuen Tests und ihre Rot-Belege bleiben bis zum ersten Code-Commit im Arbeitsbaum und gehen mit ihm mit. Ein eigener Commit nur mit Tests und Rot-Belegen ist nicht vorgesehen: Solange die Suite die neuen Tests ausführt, ist sie rot, und das PRD verlangt für jeden Commit eine grüne Suite. Der erste Code-Commit macht diese Tests deshalb grün, und zwar für alle Kennungen des Schritts. Ein Schritt, der dafür zu groß ist, wird geteilt.

Der Vergleich der Teilsumme belegt den Code-Stand, auf dem der Rot-Lauf lief. Die Reihenfolge der Schreibvorgänge belegt er nicht: Code, der vor dem Rot-Lauf geschrieben und wieder vollständig zurückgenommen wurde, erkennt er nicht. Der Weg steht in der Tabelle in Abschnitt 9.

| Beleg | Gilt, wenn |
| --- | --- |
| Testergebnis grün | Das Feld `result` ist `green`, und `total` entspricht dem aktuellen Stand |
| Suite grün | Das Feld `result` ist `green`, und `total` entspricht dem aktuellen Stand |

Wann ein Lauf das Ergebnis `green`, `red` oder `error` hat, legen die Punkte unten fest. Dazu kommen die Bedingungen zu Befehl und Konfiguration.

- Jeder Beleg zu Tests gilt nur, wenn sein Feld `command` dem Befehl im Plan entspricht. Bei `suite` ist das der Testbefehl, bei `red` und `test` der Testbefehl je Kennung mit eingesetzten Platzhaltern. Für `suite` und `test` zählt der Plan bei der Prüfung: am Commit der Plan des Commits, sonst der Plan im Arbeitsbaum. Ein Beleg aus einem vorübergehend verkürzten Befehl, der nicht committet ist, gilt damit nicht. Wird die Verkürzung committet, gilt der Beleg für diesen Commit, und die Übergabe listet die Änderung, siehe Abschnitt 9.
- Für einen Rot-Beleg zählt vor der Verankerung der Plan im Arbeitsbaum, wenn der erste Sperrpunkt prüft, und der Plan im Index, wenn der erste Code-Commit geprüft wird. Nach der Verankerung zählt der Plan des verankernden Commits, auch bei jedem weiteren Code-Commit des Schritts. Eine spätere Änderung der Testbefehle macht einen verankerten Rot-Beleg deshalb nicht ungültig. Die Übergabe listet sie.
- Jeder Beleg zu Tests gilt außerdem nur, wenn sein Feld `config` die Fassung der Projektkonfiguration nennt, mit der die Prüfung rechnet, siehe Abschnitt 10. Für einen Rot-Beleg gilt das bis zur Verankerung.
- Eine Änderung an den Testbefehlen wird wie die Konfiguration committet, bevor der nächste Schritt beginnt. Gibt es noch keinen lauffähigen Test, legt der Einrichtungsschritt die Testbefehle fest, und sie gehen mit seinem ersten Commit mit. Nach einer Änderung gilt ein Testergebnis oder ein Beleg der Suite weiter, solange sein eigener Befehl dem Plan entspricht und die übrigen Bedingungen zutreffen. Sonst wird er neu erzeugt.
- Während eines Schritts der Art `Verhalten` oder `Refactoring` ändert sich kein Testbefehl. Ist es doch nötig, legt der Agent seine Änderungen an Code und Tests beiseite und committet den neuen Befehl. Bei `Refactoring` holt er danach seine Änderungen zurück. Bei `Verhalten` kommt es auf die Rot-Belege an. Sind sie schon verankert, gelten sie weiter, und der Agent holt seine Änderungen zurück. Sind sie noch nicht verankert, holt der Agent die Tests zurück, erzeugt die Rot-Belege neu und holt dann die Code-Änderung zurück. Bringt ein Merge geänderte Testbefehle mit, gilt wie bei der Konfiguration allein die Merge-Regel aus Abschnitt 9. Sind die Rot-Belege noch nicht verankert, entstehen sie nach dem Merge mit dem neuen Befehl neu. Sind sie verankert, behalten sie ihren Bezug zum verankernden Commit.

- Jeder Lauf zur Kennung schreibt `test.json`, auch ein Rot-Lauf und auch mit dem Ergebnis `error`. `red.json` schreibt das Skript nur, wenn ein Rot-Lauf die Bedingung Ergebnis erfüllt und die Sperre gegen das Überschreiben oben nicht greift. Ein gescheiterter Rot-Versuch lässt einen gültigen Rot-Beleg also stehen, sein Ergebnis steht in `test.json`. Der Stand einer Kennung in der Übergabe folgt allein `test.json`.
- Das Ergebnis eines Laufs bestimmt das Skript in fester Reihenfolge. Die erste zutreffende Bedingung entscheidet, die Ergebnisse schließen einander also aus.
  1. `error`, wenn sich der Aufruf nicht vollständig auswerten lässt: Der Befehl oder ein Teil eines zusammengefassten Befehls bricht ab oder startet nicht, ein Testbericht fehlt oder ist ungültig, kein Test ist gelaufen, oder Rückgabewert und Testausgang widersprechen einander, also Erfolg mit einem gescheiterten Test oder Scheitern ohne gescheiterten Test. Das gilt auch, wenn schon ein passender gescheiterter Test gemeldet ist.
  2. `error` bei einem Lauf zur Kennung außerdem, wenn kein gelaufener Test die Kennung trägt oder ein gescheiterter Test sie nicht trägt. Bei einem Rot-Lauf außerdem, wenn der erwartete Fehlertext in der Meldung eines gescheiterten Tests fehlt.
  3. `red`, wenn mindestens ein Test gescheitert ist.
  4. `green` in jedem anderen Fall. Der Befehl ist dann erfolgreich beendet, mindestens ein Test ist gelaufen, bei einem Lauf zur Kennung mindestens einer mit der Kennung, und keiner ist gescheitert.
- Für die Suite gelten die Bedingungen 1, 3 und 4. Ein gewöhnlicher Lauf, in dem ein Test der Kennung wegen eines Fehlers im Programm scheitert, ist `red`. Ein Lauf der Suite, in dem kein einziger Test läuft, ist `error`. Ein Lauf mit dem Ergebnis `error` zählt nie als Rot-Beleg.
- Als erwartetes Scheitern zählt auch, dass der Test ein noch fehlendes Stück Code nicht findet, wenn genau dieser Fehler vorher als erwartet erklärt wurde. Voraussetzung bleibt, dass das Testwerkzeug den Test als gescheitert meldet. Bricht der Aufruf ab, bevor ein Test läuft, ist das Ergebnis `error`. Das ist eine Lesart des PRD-Satzes „Ein kaputter Testaufruf zählt nicht als Rot-Beleg“ und steht in Abschnitt 12.
- Den erwarteten Fehler vergleicht das Skript nur als Text. Ein falscher Befehl oder ein Lauf ohne Tests fällt sicher auf. Ein Tippfehler im Test fällt nur auf, wenn der erwartete Fehlertext genau genug ist. Deshalb steht der Text im Beleg, und das Review prüft ihn.
- Die Bedingung zum Zeitpunkt heißt praktisch: Vor einem neuen Schritt ist der Code committet. Der Test entsteht danach, der Rot-Beleg vor der ersten Zeile Code. Technisch belegt ist davon der Code-Stand, auf dem der Rot-Lauf lief.

### Belege zu Bug-Scan und Review

`belege/bug-scan.md` und `belege/review.md` beginnen mit festen Kopfzeilen, die das Skript beim Ablegen setzt:

```markdown
# Review

Stand: sha256:4f2a…
Anforderungen: sha256:91c0…
Basis: 4c1d9e2
Konfiguration: standard
Ergebnis: Befunde
Kontext: <Kennung des Prüflaufs>
Erstellt: 2026-12-12T09:30:00Z
Schreibkontext: <Kennung der schreibenden Sitzung>
Verlauf: <Prüfsumme der Listen>
Verlaufseinträge: <Einzelsummen>
```

- `Stand` ist der Gesamtwert des Fingerprints. `Basis` ist die Basis aus dem Plan. Geprüft wird der gesamte Änderungsstand seit der Basis.
- `Anforderungen` ist eine Prüfsumme über die Tabelle Anforderungen im Plan. Je Zeile der Tabelle entsteht ein Eintrag aus Kennung, Anforderung und Abnahme, getrennt durch je einen Tabulator und abgeschlossen mit einem Zeilenvorschub. Der Text einer Zelle zählt so, wie er im Plan steht, also mit `\|` für einen senkrechten Strich. Leerzeichen und Tabulatoren am Rand einer Zelle entfallen. Ein Tabulator innerhalb einer Zelle ist unzulässig. Findet das Skript einen, bricht es mit der Zeilennummer ab. Die Einträge sind nach Kennung sortiert. Die Prüfsumme ist SHA-256 über ihre Bytes in UTF-8.
- `Konfiguration` nennt die Fassung der Projektkonfiguration, mit der das Skript den Stand berechnet hat, siehe Abschnitt 10.
- Der Beleg gilt, solange `Stand` dem aktuellen Stand, `Anforderungen` der aktuellen Tabelle, `Basis` der Basis im Plan und `Konfiguration` der geltenden Fassung entspricht. Nennt die Basis einen Commit, dessen Objekt im Repo fehlt, gilt der Beleg nicht, weil sich der Änderungsstand seit der Basis dann nicht prüfen lässt. Ändert sich die Tabelle, etwa der Text einer Abnahme, oder kommt eine Anforderung dazu, laufen Bug-Scan und Review neu. Beide messen das Ergebnis am Auftragsziel, und das steht in dieser Tabelle. Testergebnisse bleiben davon unberührt.
- `Ergebnis` ist `ohne Befund` oder `Befunde`.
- `Kontext` nennt die Kennung des frischen, unbeteiligten Prüfkontexts. `Schreibkontext` nennt die Kennung der schreibenden Sitzung. Das Skript vergleicht beide sowie die beiden Prüfbelege miteinander. Ein späterer Beleg mit derselben Prüferkennung gilt nicht. Die Herkunft der IDs und die tatsächliche Unabhängigkeit müssen am Client belegt werden. Eine frei eingetragene Kennung allein beweist beides nicht.
- `Verlauf` ist die Prüfsumme über die Listen zum Prüfzeitpunkt. `Verlaufseinträge` enthält die zuordenbaren Einzelsummen. Die Übergabe markiert neue oder nicht zuordenbare Einträge je Prüfung. Hat sich die Liste zwischen Auftrag und Ablage geändert, wird ihr keine nachträgliche Prüfung zugeschrieben. Für die Gültigkeit des Berichts zählen weiter die vier oben genannten Werte.
- Darunter steht der Bericht des Prüflaufs unverändert.

### Übergabe

`belege/uebergabe.md` erzeugt das Skript bei jedem Aufruf neu, auch als Zwischenstand am Ende einer Sitzung. Ist der Sperrpunkt Übergabe nicht erfüllt, schreibt es die Datei trotzdem, vermerkt das im Kopf und endet mit einem Fehler. Kann es das Ziel der Datei nicht bestimmen oder die Datei nicht schreiben, etwa bei einer beschädigten Konfiguration im Index oder wenn ein Git-Aufruf in sein Zeitlimit läuft, endet der Aufruf mit einer Fehlermeldung und ohne neue Datei. Eine früher geschriebene Datei gilt dann nicht für den aktuellen Stand. Fängt das Skript beim Zusammenstellen einen Lese- oder Auswertungsfehler ab, etwa bei einer älteren Fassung der Notizen, die nicht als UTF-8 lesbar ist, schreibt es einen verkürzten Bericht. Er nennt den Fehler, ist gesperrt und führt die wartenden Schritte des Arbeitsbaums auf, soweit sich Plan und Notizen dort auswerten lassen. Die Angaben der folgenden Liste fehlen dann bis auf diese Schrittzeilen. Der Abschnitt zur noch nötigen Entscheidung bleibt erhalten, ebenso die Warnung bei einem Plan mit mehr als 12.000 Zeichen. Der vollständige Bericht zeigt:

- je Kennung einen von vier Ständen nach der Tabelle unten,
- je Kennung eines Schritts der Art `Verhalten`, ob ein Rot-Beleg zu diesem Schritt vorliegt, dessen Feld `reopen_commit` zur jüngsten Wiederöffnung des Schritts passt, und ob sich ihre Testdateien seit dem Rot-Beleg geändert haben. Bei einer Wiederöffnung im Arbeitsbaum seit dem letzten Abschluss meldet sie „Wiederöffnung noch nicht committet, kein passender Rot-Beleg“. Das gilt auch nach dem Stagen. Nach dem Commit passt nur dessen Kennung, das leere Feld nur beim erstmaligen Beginn. Maßgeblich ist der letzte solche Schritt, der die Kennung trägt,
- je Schritt, der `in Arbeit` oder `erledigt` ist oder der wartet, auch wenn er noch `offen` ist, Art, Contract-Angabe und den berechneten Stand aus Abschnitt 3,
- den letzten geprüften Schritt nach der Regel in Abschnitt 3, bei einem noch nicht committeten Abschluss mit dem Vermerk „vorläufig“,
- das Ergebnis von Bug-Scan und Code-Review,
- das letzte Ergebnis der Suite, die Zahl ihrer gelaufenen Tests und ob der Beleg zum aktuellen Stand und zum Testbefehl im Plan passt,
- jeden Schritt der Arten `Refactoring` und `Einrichtung` mit den Code-Dateien seiner Commits und ihrer Zeilenzahl. Die Zuordnung folgt dem Plan des jeweiligen Commits,
- jeden Commit seit der Basis mit Code-Änderungen, der keinem Schritt zugeordnet ist, etwa weil in seinem Plan die Modus-Zeile fehlt. Dazu jeden Merge-Commit. Beide je mit den Code-Dateien, beim Merge-Commit mit denen, die er gegenüber dem Elternteil auf der Linie zur Basis ändert,
- jede Datei, die seit der Basis geändert, gelöscht, umbenannt oder einer anderen Klasse zugeordnet wurde und davor oder danach zur Klasse Build gehört, mit ihren Commits oder dem Vermerk „uncommittet“. Die Klasse bestimmt sich jeweils nach der Konfiguration dieses Stands,
- jede Datei, auf die dasselbe für die Klasse Doku zutrifft. Das Review prüft, ob das Produkt eine davon zur Laufzeit liest. Es sieht dabei nur die Doku-Dateien, die bis zu seinem Lauf geändert waren,
- jede Änderung seit der Basis an `.aios/config.json`, an den Testbefehlen und an der Modus-Zeile. Dazu jede Änderung der Basis-Zeile gegenüber dem ersten Commit, der eine Basis-Zeile enthält, auch wenn er vor der aktuellen Basis liegt. Dazu die Basis selbst mit Kennung, Commit-Datum und Betreff ihres Commits. Bei der Basis `leer` steht dort nur „leerer Ausgangsstand“,
- jede nachträgliche Änderung an den Spalten Anforderungen, Art, Contract und Wartet auf eines Schritts, der schon einmal committet war. Dazu jede Anforderung, die neu auf „entfällt“ steht, und jede Zeile der Tabellen Anforderungen, Offene Entscheidungen und Schritte, die schon einmal committet war und seither gelöscht wurde, auch wenn sie wieder eingefügt ist. Dazu jede Änderung am Text von Anforderung oder Abnahme einer Kennung, die schon einmal committet war, mit altem und neuem Wortlaut,
- jeden Schritt, dessen Status seit der Basis von `erledigt` auf einen anderen gewechselt hat, mit dem Commit oder dem Vermerk „uncommittet“ und mit seinen Kennungen. Ein erneut begonnener Schritt der Art `Verhalten` bekommt neue Rot-Belege, die seine Testdateien neu festhalten. Das Review prüft deshalb die Tests dieser Kennungen wie nachträglich geänderte Tests. Eine Wiederöffnung, die nur in einem hereingemergten Zweig liegt, nennt diese Liste nicht, siehe Abschnitt 9,
- neue Vermerke zu Entscheidungskennungen in den Notizen und neue Freigabezeilen im Plan seit der Basis. Die Änderungsliste enthält auch alte Schreibweisen und offene Fragen. Für den Status zählt nur der eindeutige Beschluss aus Abschnitt 3.

Alle Listen seit der Basis gehen Commit für Commit vor und nehmen Index und Arbeitsbaum dazu. Sie folgen vom aktuellen Stand zurück zur Basis einer Linie: an jedem Commit dem ersten Elternteil, der die Basis ist oder von dem aus sie erreichbar ist. In der Regel ist das der erste Elternteil. Ist die Basis `leer`, folgt die Linie den ersten Elternteilen bis zum ersten Commit. Ein Merge-Commit zählt mit dem, was er gegenüber diesem Elternteil ändert. Die Übergabe rechnet einem Merge-Commit also die Unterschiede zu diesem Elternteil zu. Eine später zurückgenommene Änderung bleibt in der Liste. Weicht die Linie an einem Merge-Commit vom ersten Elternteil ab, etwa nach einem Vorspulen auf einen fremden Merge-Commit, meldet die Übergabe das im Kopf und nennt diesen Merge-Commit. Ist die Basis kein Vorfahr des aktuellen Stands, bildet die Übergabe die Listen aus dem Gesamtvergleich mit der Basis und nennt jede Liste, die sich daraus nicht ermitteln lässt, etwa Zwischenstände und die Zuordnung zu Commits. Fehlt das Commit-Objekt der Basis im Repo, ist kein Vergleich möglich. Die Übergabe meldet das im Kopf und bildet keine Listen seit der Basis. Bug-Scan und Review gelten dann nicht, und der Sperrpunkt Übergabe ist nicht erfüllt. Das Skript schreibt den Zwischenstand mit diesem Grund.

| Stand der Kennung | Bedingung |
| --- | --- |
| `kein Test gefunden` | Kein Testname trägt die Kennung |
| `veraltet` | `test.json` fehlt oder passt nicht. Der Beleg passt, wenn sein `total` dem aktuellen Stand, sein `command` dem Befehl im Plan und sein `config` der geltenden Projektkonfiguration entspricht |
| `rot` | `test.json` passt und ist rot oder hat das Ergebnis `error`. Bei `error` steht das als Vermerk daneben |
| `grün` | `test.json` passt und hat das Ergebnis `green`. Das ist das gültige grüne Testergebnis aus „Wann ein Beleg gilt“ |

Die Bedingungen gelten in dieser Reihenfolge, die erste zutreffende entscheidet. Hat `test.json` das Ergebnis `error`, steht das bei jedem Stand als Vermerk daneben, auch bei `kein Test gefunden` und `veraltet`. Ein fehlender Rot-Beleg ändert den Stand nicht, er steht als eigener Vermerk daneben. Den Text zur noch nötigen Entscheidung übergibt der Agent dem Skript, das ihn in einen eigenen Abschnitt derselben Datei schreibt. Die Übergabe ist keine zweite Aufgabenliste.

## 8. Pfadklassen

Jede Datei gehört zu genau einer Klasse. Die Standardmuster liegen im Modul `aios-coding`. Ein Projekt ergänzt oder ändert sie in `.aios/config.json`. Die Muster des Projekts haben Vorrang vor allen Standardmustern. Danach gilt die Reihenfolge der Tabelle, der erste Treffer entscheidet.

Die Muster sind wie in `.gitignore` geschrieben: `**` steht für beliebig viele Ordner, `*` für beliebige Zeichen in einem Namen. Sie unterscheiden immer Groß- und Kleinschreibung, auch wenn Git auf dem Rechner anders eingestellt ist.

| Klasse | Standardmuster | Im Fingerprint | Schreiben ohne Rot-Beleg |
| --- | --- | --- | --- |
| Arbeitsstand | `.aios/PLAN.md`, `.aios/NOTIZEN.md`, `.aios/NOTES.md`, `.aios/config.json` | nein | erlaubt |
| Beleg | `.aios/belege/**`, `.aios/evidence/**` | nein | nur durch das Skript. Der Hook sperrt den Ordner für das Schreibwerkzeug |
| Prototyp | `prototyp/**` | nein | erlaubt. Die Hooks prüfen den Ordner nicht |
| Contract | `.aios/contracts/**` | ja | erlaubt |
| Test | `tests/**`, `test/**`, `spec/**`, `**/tests/**`, `**/test/**`, `**/__tests__/**`, `**/*.test.*`, `**/*.spec.*`, `**/*_spec.*`, `**/test_*.py`, `**/*_test.*`, `**/*Test.java`, `**/*Test.kt`, `**/*Tests.cs`, `**/*Tests.swift` | ja | erlaubt |
| Build | Manifeste und Sperrdateien der Paketverwaltung, etwa `package.json`, `pyproject.toml` und `*.lock`. Dazu `.gitignore`, `.gitattributes`, `.github/workflows/**` und `.github/dependabot.yml` | ja | erlaubt. Die Übergabe listet jede geänderte Datei |
| Doku | `**/*.md`, `LICENSE*` | nein | erlaubt. Die Übergabe listet jede geänderte Datei |
| Code | alles andere | ja | gesperrt |

- Eine unbekannte Datei gilt als Code.
- Ein Projekt, dessen Produkt aus Markdown besteht, etwa ein Skill-Paket, ordnet die betroffenen Ordner in seiner Konfiguration der Klasse Code zu.
- Eine Datei, die das Produkt zur Laufzeit liest, gehört in die Klasse Code, auch wenn sie auf `.md` endet. Das Projekt ordnet sie in seiner Konfiguration zu. Weil das Standardmuster sie sonst als Doku führt, listet die Übergabe jede geänderte Doku-Datei, und das Review prüft die, die bis zu seinem Lauf geändert waren.
- **Build.** In die Klasse gehören nur Dateien, die Abhängigkeiten, Paketierung oder die Pipeline beschreiben. Eine Datei mit eigener Programmlogik ist Code, auch wenn sie dem Bau dient, etwa ein Makefile mit Installationsschritten oder ein Bauskript. Auch eine Build-Datei kann Verhalten ändern, etwa über ein Skript im Manifest. Einen Rot-Beleg verlangt die Klasse trotzdem nicht. Deshalb listet die Übergabe jede Änderung in dieser Klasse, und das Review prüft sie.
- Die vollständigen [Standardlisten](../module/aios-coding/config/classes.json) gehören zum Modul. Es gibt keine Stichprobe. Git liefert die Pfadbytes einschließlich der auf dem jeweiligen System eingestellten Unicode-Behandlung. Abweichende Inhalte und Ausführungsrechte werden gemeldet, ungeklärte oder geänderte Untermodulinhalte sperren. Der Start eines Schritts mit vereinbartem Contract prüft diesen auch bei reinen Änderungen außerhalb der Klasse Code. Das ändert die einzelnen Schreibregeln nicht.
- **Prototyp.** Wegwerfcode liegt nur unter `prototyp/` und nur nach einer Freigabezeile im Plan. Die Hooks prüfen den Ordner nicht. Der Commit lehnt jede Datei aus dem Ordner ab. Die Ausnahme für das Schreiben gilt nur für tatsächliche Ziele im Ordner. Eine symbolische Weiterleitung oder ein weiterer harter Link macht ein Schreibziel mehrdeutig und sperrt vor der Einordnung.

## 9. Sperrpunkte und Art eines Schritts

### Sperrpunkte

| Sperrpunkt | Verlangt |
| --- | --- |
| Beginn der Implementierung | Genau ein Schritt ist `in Arbeit`, wartet nicht und erfüllt die Bedingung seiner Art |
| Commit | Suite grün für den Stand, der committet wird. Keine Datei unter `prototyp/`. Enthält ein Commit, der kein Merge-Commit ist, Code-Änderungen, erfüllt der Schritt, zu dem er gehört, im Plan des Commits die Bedingung seiner Art und wartet nicht. Einzelheiten stehen unter „Der Commit je Art“ |
| Übergabe | Bug-Scan und Code-Review gelten nach Abschnitt 7 für den aktuellen Stand. Sie gelten nicht, solange die Basis einen Commit nennt, dessen Objekt im Repo fehlt. Die Basis `leer` braucht kein Objekt |

Die ersten zwei Sperrpunkte sind Hooks. Der dritte ist das Übergabe-Skript selbst: Es endet mit einem Fehler, wenn die Bedingung nicht erfüllt ist.

Zum Commit gehören vier Regeln, damit der geprüfte Stand auch der committete ist:

- **Nichts bleibt draußen.** In den Klassen Code, Build, Test und Contract gibt es keine Änderung außerhalb des Commits, also nichts Ungestagtes und keine nicht erfasste Datei. Dann ist der Fingerprint des Arbeitsbaums der des Commits. Er belegt die Gleichheit des Stands, den Git führt, mit der Grenze aus Abschnitt 6.
- **Belege gehen mit.** Der Beleg der Suite, die Rot-Belege und die Testergebnisse des Schritts liegen im selben Commit. Der Hook startet die Suite nicht selbst. Er prüft den Beleg, der im Commit liegt.
- **Ein Commit, ein Schritt.** Ein Commit mit Code-Änderungen, der kein Merge-Commit ist, gehört zu genau einem Schritt. Fehlt in seinem Plan die Modus-Zeile, ist er keinem Schritt zugeordnet. Setzt er einen Schritt neu auf `erledigt`, gehört er zu diesem. Sonst gehört er zu dem Schritt, der im Plan des Commits `in Arbeit` ist. Ein solcher Commit setzt höchstens einen Schritt neu auf `erledigt` und dann keinen anderen neu auf `in Arbeit`. Gibt es keinen passenden Schritt, wird der Commit abgelehnt. Die Übergabe ordnet Commits nach derselben Regel den Schritten zu.
- **Merge-Commit.** Er gehört zu keinem Schritt. Für ihn gelten: grüne Suite für seinen Stand, nichts bleibt draußen, nichts unter `prototyp/`. Bringt er Code-Änderungen, öffnet er keinen erledigten Schritt wieder, siehe „Der Commit je Art“. Von den Belegen verlangt er nur den Beleg der Suite, und der liegt im Commit. Rot-Belege und Testergebnisse je Kennung verlangt er nicht, auch nicht für einen Schritt, der gerade `in Arbeit` ist. Einen verankerten Rot-Beleg dieses Schritts ändert oder entfernt er nicht, siehe Abschnitt 7. Ein Merge läuft deshalb in drei Zügen: zusammenführen ohne Commit, Suite laufen lassen, committen. Was er hereinholt, zählt zum Änderungsstand seit der Basis und wird von Bug-Scan und Review mitgeprüft. Die Übergabe listet jeden Merge-Commit mit den Code-Dateien, die er gegenüber dem Elternteil auf der Linie zur Basis ändert, siehe Abschnitt 7. Ein Vorspulen erzeugt keinen Merge-Commit. Die drei Züge und die Sperre am Commit greifen dafür nicht. Was es hereinholt, zählt zum Änderungsstand seit der Basis. Belege gelten danach nach den üblichen Bedingungen aus Abschnitt 7. Solange ein Schritt der Art `Verhalten` `in Arbeit` ist, spult der Agent nicht vor, siehe „Weitere Regeln zum Commit“.

### Der Commit je Art

Diese Übersicht fasst zusammen, welche Belege, welcher Plan und welche Konfiguration am Sperrpunkt Commit zählen. Weicht eine andere Stelle dieses Entwurfs in diesen Fragen ab, geht die Übersicht vor.

Für jeden Commit gilt die Grundregel:
- Plan und Notizen im Index sind gültig. Höchstens ein Schritt ist `in Arbeit` und dieser wartet nicht. Ein neu abgeschlossener Schritt mit `Contract ja` hat den vollständigen Contract im Index. Das gilt auch ohne Code und bei Merges.

- Im Commit liegt ein Beleg der Suite mit dem Ergebnis `green`. Sein `total` entspricht dem Stand des Commits, sein `command` dem Testbefehl im Plan des Commits und sein `config` der Konfiguration im Commit.
- Nichts bleibt draußen, und keine Datei liegt unter `prototyp/`.
- Kein verankerter Rot-Beleg ist geändert oder entfernt, solange sein Schritt `in Arbeit` ist oder mit diesem Commit `erledigt` wird.
- Steht die Modus-Zeile im letzten Commit, steht sie unverändert auch im Plan des Commits.
- Ein Commit, der kein Merge-Commit ist, setzt höchstens einen Schritt neu auf `erledigt`. Neu heißt: Im Plan des Commits ist der Schritt `erledigt`, im Plan des Vorgängers nicht. Fehlt der Vorgänger, zählt der leere Stand.
- Ein Commit mit Code-Änderung öffnet keinen erledigten Schritt wieder: Ist ein Schritt im Plan des Vorgängers `erledigt`, ist er im Plan des Commits nicht `in Arbeit`. Das gilt auch für einen Merge-Commit, bei ihm zählt der erste Elternteil als Vorgänger. Die Wiederöffnung ist ein eigener Commit ohne Code-Änderung, siehe Abschnitt 3. Ein erneuter Beginn über einen Zwischenstatus oder eine fehlende Planzeile und ein erneuter Abschluss mit Code ohne vorgeschriebenen Übergang werden abgelehnt.

Jeder Commit hat genau eine der folgenden Arten. Ein Merge-Commit hat mehr als einen Elternteil. Ein Code-Commit ist kein Merge-Commit und ändert mindestens eine Datei der Klasse Code. Er gehört nach der Regel „Ein Commit, ein Schritt“ zu genau einem Schritt. Den Schritt prüft der Sperrpunkt im Plan des Commits. Ein Schritt, den der Commit neu auf `erledigt` setzt, zählt dabei wie `in Arbeit`. Der Schritt wartet nicht und erfüllt die Bedingung seiner Art nach der Tabelle. Sagt die Spalte Contract des Schritts `ja`, liegt bei jeder Art der vollständige Contract im Commit, siehe Abschnitt 5.

Der erste Code-Commit eines Schritts ist der älteste Code-Commit, der zu ihm gehört, seit der Schritt zuletzt auf `in Arbeit` gesetzt wurde. Die Sperrpunkte suchen ihn auf der Linie der ersten Elternteile vom letzten Commit zurück und hören bei dem ersten Commit auf, in dessen Plan der Schritt nicht `in Arbeit` ist oder fehlt. Die Basis brauchen sie dafür nicht. Die Suche gelingt also auch, wenn die Basis kein Vorfahr des aktuellen Stands ist. Ob die Rot-Belege eines Schritts verankert sind, entscheidet allein diese Suche. Findet sie keinen ersten Code-Commit, gelten sie als nicht verankert. Für sie gelten dann die ersten zwei Lagen der Bedingung Zeitpunkt aus Abschnitt 7.

| Art des Commits | Was er über die Grundregel hinaus verlangt | Konfiguration ändern |
| --- | --- | --- |
| Merge-Commit | Nichts. Er braucht keine Rot-Belege und keine Testergebnisse je Kennung, auch wenn ein Schritt `in Arbeit` ist. Er darf geänderte Testbefehle mitbringen. Von den Zeilen dieser Tabelle gilt für ihn allein diese. Die Grundregel zur Wiederöffnung oben gilt auch für ihn | erlaubt, auch zusammen mit Code |
| Commit ohne Code-Änderung | Nichts. Er gehört zu keinem Schritt. Hierher gehören eine Änderung der Konfiguration oder der Testbefehle, der Beleg der Suite vor einem Refactoring und der Wechsel eines erledigten Schritts zurück auf `in Arbeit` | erlaubt |
| Erster Code-Commit eines Schritts der Art `Verhalten` | Der Schritt trägt mindestens eine Kennung. Für jede Kennung des Schritts liegt ein Rot-Beleg im Commit. Er erfüllt die Bedingungen Ergebnis und Schritt. Seine Teilsumme `code` entspricht der des Vorgängers, sein `command` dem Testbefehl je Kennung im Plan des Commits, sein `config` der Konfiguration im Commit. Dazu der vollständige Contract, wenn die Spalte Contract `ja` sagt | nicht erlaubt |
| Weiterer Code-Commit eines Schritts der Art `Verhalten` | Der Schritt trägt mindestens eine Kennung. Für jede seiner Kennungen liegt der verankerte Rot-Beleg unverändert im Commit. Für diese Belege zählen Plan und Konfiguration des verankernden Commits, gegen den aktuellen Plan werden sie nicht neu geprüft. Contract wie oben | nicht erlaubt |
| Code-Commit eines Schritts der Art `Refactoring` | Im Vorgänger liegt ein Beleg der Suite mit dem Ergebnis `green`, der zu Stand, Plan und Konfiguration des Vorgängers passt. Jede Kennung, die im Vorgänger in einem Testnamen steht, steht auch im Commit in einem Testnamen. Dazu der vollständige Contract, wenn die Spalte Contract `ja` sagt | nicht erlaubt |
| Code-Commit eines Schritts der Art `Einrichtung` | Der Schritt trägt keine Anforderung. Dazu der vollständige Contract, wenn die Spalte Contract `ja` sagt. Sonst nichts | erlaubt |
| Code-Commit ohne passenden Schritt | Er wird abgelehnt, siehe „Ein Commit, ein Schritt“ | entfällt |

Die Regel „Belege gehen mit“ bleibt daneben bestehen: Testergebnisse des Schritts, die im Arbeitsbaum liegen, gehen in seinen Code-Commit mit. Ihr Ergebnis prüft der Sperrpunkt Commit nicht, darüber entscheidet die Suite. Ob ein Commit, der die Konfiguration ändert, Code ändert, entscheidet sich nach Abschnitt 10.

Passt ein Commit zu keiner Zeile oder lässt sich eine der Prüfungen nicht durchführen, lehnt der Sperrpunkt ihn ab und nennt den Grund. Der Agent legt den Fall dem Auftraggeber vor und legt keinen Ersatz selbst fest.

### Weitere Regeln zum Commit

Der erste Sperrpunkt hängt am Schreibwerkzeug des Clients. Schreibt ein Agent Code über die Shell, sieht dieser Hook das nicht. Deshalb prüft der Commit dieselbe Bedingung noch einmal. Sie lässt sich nachträglich prüfen, weil der Rot-Beleg die Teilsumme des Codes vor der Änderung trägt. Geprüft ist damit der Code-Stand des Rot-Laufs, nicht die Reihenfolge der Schreibvorgänge.

Der erste Commit eines Coding-Auftrags enthält mindestens einen lauffähigen Test, sonst ist die Suite nicht grün. Ein bestehendes Projekt mit bekannten roten Tests nimmt sie im Testbefehl aus.

Zwischen dem Rot-Beleg und dem letzten Commit eines Schritts wird nicht gemergt und nicht umgestellt (Rebase). Ist ein Merge doch nötig, kommt es darauf an, ob die Rot-Belege des Schritts schon verankert sind:

- **Noch nicht verankert.** Der Agent legt seine Änderungen an Code und Tests beiseite, führt den Merge aus, holt die Tests zurück, erzeugt die Rot-Belege neu und holt dann die Code-Änderung zurück. Der neue Rot-Lauf darf die bisherigen Belege ersetzen, weil der Code dann dem letzten Commit entspricht. Testergebnisse zu den zurückgestellten Tests entstehen erst nach ihrer Rückkehr und gehen mit dem nächsten Commit des Schritts mit.
- **Schon verankert.** Die verankerten Rot-Belege jeder Kennung bleiben unverändert. Würde der Merge einen davon ändern oder entfernen, löst der Agent den Konflikt zugunsten der verankerten Fassung auf. Geht das fachlich nicht, plant er die verbleibende Arbeit als neuen Schritt. Umgestellt wird ein Schritt nach der Verankerung nicht.

Solange ein Schritt der Art `Verhalten` `in Arbeit` ist, spult der Agent nicht vor, auch nicht über einen Pull. Das Verbot gilt, solange der Schritt im letzten Commit oder im Arbeitsbaum `in Arbeit` ist. Ein Abschluss hebt es erst mit seinem Commit auf, ein noch nicht committeter Abschluss also nicht. Einen nötigen Merge führt er als Merge-Commit aus, dessen erster Elternteil der bisherige letzte Commit ist. So bleibt der Schritt auf der Linie der ersten Elternteile, auf der die Sperrpunkte seinen ersten Code-Commit suchen. Nach einem Vorspulen kann diese Suche den verankernden Commit verfehlen oder einen fremden Commit finden. Sie entscheidet auch dann allein. Findet sie einen fremden Commit, gilt dessen Fassung der Rot-Belege als verankert. Ob er unter den Sperrpunkten entstanden ist, lässt sich nicht prüfen, siehe unter „Was sich technisch nicht erzwingen lässt“ die Zeile zum Commit außerhalb des Clients. Erfüllen die Rot-Belege des Schritts danach die Bedingung Zeitpunkt nicht mehr, lehnen beide Sperrpunkte Code-Änderungen ab. Hatte der Schritt vor dem Vorspulen schon einen Code-Commit, erzeugt der Agent keine neuen Rot-Belege für ihn und plant die verbleibende Arbeit als neuen Schritt. Sonst gilt der Weg „Noch nicht verankert“ oben.

Ist ein Schritt auf der Ziellinie erledigt und im Seitenzweig noch in Arbeit, behält der Merge den Abschluss bei, wenn er fachlich stimmt. Soll die Arbeit weitergehen, öffnet der Agent den Schritt zuerst auf der Ziellinie separat ohne Code wieder. Die Ziellinie bleibt erster Elternteil. Vor eigenen Code-Änderungen gilt der Weg für frische Rot-Belege nach dem Merge.

### Art eines Schritts

Das PRD lässt offen, welche Ausnahmen es gibt, etwa für Refactoring ohne Verhaltensänderung oder für Doku. Der Vorschlag kennt drei Arten. Für Doku braucht es keine eigene Art, weil die Pfadklasse Doku nie gesperrt ist.

| Art | Wofür | Bedingung für das Schreiben von Code |
| --- | --- | --- |
| `Verhalten` | Jede Änderung, die Verhalten ändert. Das ist der Normalfall | Der Schritt trägt mindestens eine Kennung. Für jede Kennung liegt ein gültiger Rot-Beleg vor. Dazu ein vollständiger Contract, wenn die Spalte Contract `ja` sagt |
| `Refactoring` | Umbau ohne Verhaltensänderung | Im letzten Commit liegt ein grüner Beleg der Suite, der für den Stand dieses Commits gilt. Am Ende ist die Suite wieder grün, und aus den Testnamen ist keine Kennung verschwunden. Dazu ein vollständiger Contract, wenn die Spalte Contract `ja` sagt |
| `Einrichtung` | Gerüst und Testaufbau, bevor es einen lauffähigen Test gibt | Der Schritt trägt keine Anforderung. Dazu ein vollständiger Contract, wenn die Spalte Contract `ja` sagt. Sonst keine |

Bei `Refactoring` zählt als Beleg vor Beginn der Beleg der Suite im letzten Commit, nicht der im Arbeitsbaum. Jeder Lauf der Suite überschreibt `suite.json`, die Fassung im Commit bleibt. Sie gilt, wenn ihr Ergebnis `green` ist und `total`, `command` und `config` zum Stand, zum Plan und zur Konfiguration dieses Commits passen. Der Sperrpunkt Commit prüft dasselbe am Vorgänger des Commits. Den Erhalt der Kennungen prüft er an jedem Code-Commit des Schritts gegen dessen Vorgänger. Fehlt ein solcher Beleg im letzten Commit, etwa in einem bestehenden Projekt oder nach einem Vorspulen, lässt der Agent die Suite laufen und committet den Beleg zuerst ohne Code-Änderung.

### Was sich technisch nicht erzwingen lässt

Die Sperrpunkte machen Abkürzungen sichtbar, aber nicht unmöglich. Diese Wege bleiben offen:

| Weg | Was dagegen steht |
| --- | --- |
| Der Agent trägt einen Schritt, der Verhalten ändert, als `Refactoring` oder `Einrichtung` ein oder setzt Contract auf `nein` | Die Übergabe zeigt je Schritt Art und Contract-Angabe und listet bei `Refactoring` und `Einrichtung` die Code-Dateien. Das Review prüft, ob beides zutrifft |
| Der Agent ändert oder löscht einen Planeintrag so, dass eine Bedingung entfällt, etwa eine Kennung oder einen Eintrag unter „Wartet auf“, oder er schwächt den Text einer Abnahme ab | Die Übergabe listet jede nachträgliche Änderung an diesen Spalten, jede Anforderung, die neu entfällt, jede gelöschte Zeile und jede Änderung am Text von Anforderung und Abnahme. Nach einer Änderung an der Tabelle Anforderungen gelten Bug-Scan und Review nicht weiter |
| Der Agent ändert Verhalten über eine Datei der Klasse Build, etwa über ein Skript im Manifest oder einen Schritt der Pipeline | Die Klasse verlangt keinen Rot-Beleg. Die Übergabe listet jede geänderte Build-Datei seit der Basis. Bug-Scan und Review prüfen sie mit, weil Build im Fingerprint zählt |
| Ein Merge, ein Vorspulen oder ein Commit ohne Modus bringt Code ohne Schrittzuordnung herein | Die Übergabe nennt nicht zugeordnete Code-Commits und Merges seit der Basis. Sie vergleicht die Basis mit dem Stand vor dem ersten erkennbaren Coding-Plan. Änderungen vor diesem Zeitpunkt lassen sich allein aus den Projektdateien nicht zweifelsfrei datieren. Beide Prüfer vergleichen den Stand seit der angegebenen Basis mit dem Ziel. |
| Der Agent schreibt eine Entscheidung oder eine Freigabezeile selbst | Die Übergabe listet jede neue Entscheidung und jede neue Freigabezeile seit der Basis |
| Der Agent schwächt einen Test nach dem Rot-Beleg ab | Der Rot-Beleg hält die Testdateien fest. Die Übergabe nennt jede Kennung, deren Testdateien sich danach geändert haben. Das Review prüft diese Tests. Ein erneut begonnener Schritt bekommt neue Rot-Belege, die die Testdateien neu festhalten. Die Übergabe listet deshalb jeden solchen Schritt mit seinen Kennungen, und das Review prüft auch deren Tests. Erzeugt der Agent nach einem Vorspulen entgegen der Regel dazu neue Rot-Belege für einen verankerten Schritt, zeigt die Übergabe das nicht. Das Review sieht die Tests dann nur im Gesamtvergleich |
| Ein Schritt wird in einem Seitenzweig erneut begonnen und wieder abgeschlossen, und der Zweig kommt per Merge herein | Auf der Linie zur Basis steht der Schritt vor und nach dem Merge auf `erledigt`. Die Liste der erneut begonnenen Schritte in der Übergabe nennt ihn deshalb nicht. Die Übergabe listet den Merge-Commit mit seinen Code-Dateien, und Bug-Scan und Review prüfen den hereingeholten Stand mit. Die Tests des Schritts sieht das Review dabei nur im Gesamtvergleich. Der Rot-Vermerk folgt unabhängig von der Linie zur Basis den ersten Elternteilen. Ein abweichender Wiederöffnungs-Commit bedeutet, dass ein passender Rot-Beleg fehlt. Bleibt ein älterer, zur Ziellinie passender Beleg liegen, kann hier weiterhin „vorhanden“ stehen |
| Der Agent schreibt vor dem Rot-Lauf Code über die Shell und nimmt ihn vollständig zurück | Der Rot-Beleg belegt den Code zum Messzeitpunkt. Keiner der beiden beobachteten Werkzeugpfade erfasst lückenlos jeden vorherigen Schreibvorgang. |
| Der Agent erklärt einen allgemeinen Fehlertext wie „Error“ als erwartet | Der Text steht im Rot-Beleg. Das Review prüft, ob er den fehlenden Teil benennt |
| Der Agent lockert Pfadklassen oder Testbefehle und committet das | Die Übergabe listet jede solche Änderung seit der Basis |
| Testauswahl oder Ergebnis ändern sich durch die Umgebung | Jeder Teilbefehl bekommt ein temporäres Home, einen eigenen Bericht und festgelegte Umgebungsvariablen. Ignorierte Dateien, installierte Programme und von ihnen gelesene Einstellungen können dennoch wirken. Die Übergabe nennt die Testzahl. |
| Eine Datei des Produkts fällt unter ein Muster von Doku oder Test, etwa eine `.md`-Datei, die das Produkt zur Laufzeit liest, oder Produktcode in einem Ordner namens `test` | Beide Klassen brauchen keinen Rot-Beleg, und Doku zählt nicht im Fingerprint. Die Übergabe listet jede geänderte Doku-Datei seit der Basis. Das Review prüft, ob das Produkt eine davon zur Laufzeit liest. Es sieht nur die Doku-Dateien, die bis zu seinem Lauf geändert waren. Eine spätere Doku-Änderung macht es nicht ungültig und steht dann nur in der Liste. Dateien der Klasse Test zählen im Fingerprint. Bug-Scan und Review sehen sie mit, eine eigene Liste gibt es für sie nicht |
| Nach dem Review kommt ein Listeneintrag dazu, ohne dass sich der Endstand ändert | Der Prüfbeleg gilt weiter. Die Übergabe markiert die neuen oder nicht zuordenbaren Einträge, etwa nach einer Build-Änderung und ihrer Rücknahme. |
| Die Arbeitskopie weicht trotz gleichen Git-Stands ab | Die Messung nennt Unterschiede bei Zeilenenden und Ausführungsrechten. Belege bleiben bei gleichem Fingerprint gültig. |
| Jemand schreibt einen Beleg von Hand über die Shell | Nichts Technisches. Der Hook sperrt nur das Schreibwerkzeug |
| Ein Bericht nennt eine fremde oder erfundene Kontextkennung | Das Skript erkennt gleiche Kennungen und unzulässige Kombinationen. Es kann keine Clientidentität beglaubigen. Maßgeblich bleiben die beobachteten Prüfkontexte. |
| Ein Commit läuft außerhalb des Clients, durch einen Wrapper oder ein Alias | Es gibt keine Änderung der Git-Konfiguration. Der Werkzeug-Hook sieht die geprüften direkten Aufrufe. Ein anderes Terminal oder ein undurchsichtiger Aufruf ist dadurch nicht abgesichert. |
| Der Agent meldet fertig, obwohl die Übergabe gesperrt ist | Das Skript meldet die Sperre in der Datei und mit Fehlerstatus. Beide Clients konnten bei einem synthetischen `Stop`-Ereignis eine weitere Runde anfordern. Das beweist keine Sperre beliebiger Aussagen. Der Versuch ist kein installierter dritter Hook. |
| Code liegt ohne Freigabezeile unter `prototyp/` | Die Hooks prüfen den Ordner nicht, so sieht es das PRD vor. Der Commit lehnt den Ordner ab |

Die Gegenmittel geben dem Code-Review zusätzliche Prüfpunkte: Art und Contract-Angabe, nachträglich geänderte Tests, der erwartete Fehlertext, geänderte Build-Dateien, geänderte Texte von Anforderung und Abnahme und geänderte Doku-Dateien. Die letzten drei sind nach den zwei Prüfungen durch Codex dazugekommen. Axel hat am 11.12.2026 entschieden, dass die Listen in der Übergabe und die Prüfung im Review reichen. Eine Freigabe je Ausnahme gibt es nicht, siehe Wahl 3 in [zielstruktur.md](zielstruktur.md), Abschnitt 9. Nach der Zweitmeinung von Codex hat er am selben Tag bestätigt, dass das auch für Build-Dateien gilt: Liste in der Übergabe und Prüfung im Review, keine eigene Sperre am Commit.

## 10. Projektkonfiguration

`.aios/config.json` ist nur nötig, wenn ein Projekt von den Standardwerten abweicht. Die Datei hat je Modul einen Abschnitt.

```json
{
  "aios-coding": {
    "paths": {
      "code": ["module/**"],
      "test": ["pruefung/**"],
      "build": ["requirements/*.txt"]
    }
  }
}
```

- Überschreibbar sind die Muster jeder Pfadklasse und die Ordner für Contracts und Belege. Die Klassen Contract und Beleg folgen diesen Ordnern.
- Die Hooks lesen die Pfade nur aus den Standardwerten und dieser Datei.
- Welche Fassung gilt, hängt am Vorgang. Die Sperre am Schreibwerkzeug rechnet mit der Fassung des letzten Commits. Fehlt die Datei dort, gelten die Standardwerte. Gibt es noch keinen Commit, gilt für sie die Fassung im Arbeitsbaum.
- Das Skript und der Sperrpunkt Commit rechnen mit der Fassung im Index. Fehlt die Datei dort, gelten die Standardwerte. Solange keine Änderung der Konfiguration gestagt ist, ist das die Fassung des letzten Commits. Ist eine gestagt, rechnet auch ein gewöhnlicher Lauf des Skripts schon mit ihr. So gehört die grüne Suite zu dem Stand, den der Commit erzeugt. Eine Änderung, die nur im Arbeitsbaum liegt, wirkt noch nicht.
- Jeder Beleg hält fest, mit welcher Fassung das Skript gerechnet hat: ein Beleg zu Tests im Feld `config`, ein Beleg zu Bug-Scan oder Review in der Kopfzeile `Konfiguration`. Der Wert ist die Objektkennung der Datei in dieser Fassung. Gab es keine Datei, steht im Feld `config` der Wert `default` und in der Kopfzeile `standard`. Ein Beleg gilt nur, wenn dieser Wert die Fassung nennt, mit der die Prüfung rechnet. Nach jeder Änderung der Konfiguration werden Testergebnisse, der Beleg der Suite, Bug-Scan und Review also neu erzeugt, auch wenn der Fingerprint gleich bleibt.
- Eine neue oder geänderte Konfiguration wird committet, bevor der nächste Schritt beginnt. Ein Commit, der sie ändert, gehört zu keinem Schritt der Art `Verhalten` oder `Refactoring`. Er enthält also keine Code-Änderung, es sei denn, er ist ein Merge-Commit oder gehört zu einem Schritt der Art `Einrichtung`. Sonst lehnt der Sperrpunkt Commit ihn ab. Gibt es noch keinen lauffähigen Test, geht die Konfiguration mit dem ersten Commit des Einrichtungsschritts mit.
- Ob ein solcher Commit Code ändert, entscheidet der Sperrpunkt so: Für den Stand vor dem Commit zählt die alte Fassung, für den Stand danach die neue. Eine Datei, die der Commit ändert, löscht oder wegzieht, beurteilt er am alten Pfad nach der alten Fassung. Eine Datei, die er ändert, anlegt oder an einen neuen Pfad zieht, beurteilt er am neuen Pfad nach der neuen Fassung. Ist eine der beiden Seiten Code, ist es eine Code-Änderung. Ein Beleg oder Contract, der mit seinem Ordner umzieht, ist danach an beiden Orten Beleg oder Contract und keine Code-Änderung.
- Während eines Schritts der Art `Verhalten` oder `Refactoring` ändert der Agent die Konfiguration selbst nur auf dem Weg, den Abschnitt 7 für die Testbefehle beschreibt. Bringt ein Merge eine Änderung der Konfiguration mit, gilt allein die Merge-Regel aus Abschnitt 9: Der Agent legt seine eigenen Änderungen beiseite, die Suite läuft mit der Fassung im Index, und verankerte Rot-Belege bleiben geschützt.
- Verankerte Rot-Belege sind von der Erneuerung ausgenommen. Sie bleiben, wie sie sind, und behalten ihren Bezug: Wer sie nachprüft, rechnet mit dem Plan und der Konfiguration ihres verankernden Commits. Verlegt die neue Fassung den Ordner der Belege, liegen die Belege ab diesem Commit am neuen Ort. Ein verankerter Rot-Beleg zieht im selben Commit mit unverändertem Inhalt um und gilt dort weiter. Dieser Umzug zählt nicht als Änderung des Belegs.
- Im Beispiel zählen die Markdown-Dateien unter `module/` damit als Code.

## 11. Erweiterung der Projektvorlage

Die heutige Vorlage enthält in `PLAN.md` die Abschnitte Ziel, Aktueller Stand, Nächster Schritt und Grenzen. Dazu kommt der Coding-Teil aus Abschnitt 3. Axel hat am 11.12.2026 Option B gewählt.

| | Option A (verworfen) | Option B (entschieden) |
| --- | --- | --- |
| Ort | Die Kernvorlage trägt den Coding-Teil immer, aber ohne die Modus-Zeile | Der Coding-Teil ist eine eigene Vorlagendatei im Modul `aios-coding` |
| Wer fügt ihn ein | Er steht in jedem neuen Plan, auch bei Folien oder Doku | Der Ablauf-Skill fügt ihn beim Start ein |
| Folge | Jeder Plan lädt leere Tabellen in den Kontext | Pläne ohne Coding bleiben so kurz wie heute |

Der Satz im PRD zur Erweiterung der Projektvorlage ist entsprechend angepasst. Nur der Ablauf-Skill setzt die Zeile `Modus: aios-coding`, und es gibt je Projekt nur eine `PLAN.md`. `NOTIZEN.md` bleibt unverändert.

### Wortlaut Deutsch

```markdown
## Coding

Modus: aios-coding
Basis:
Testbefehl:
Testbefehl je Kennung:

### Anforderungen

| Kennung | Anforderung | Abnahme |
| --- | --- | --- |

### Offene Entscheidungen

Die Frage bleibt im Plan. Den Beschluss in `NOTIZEN.md` genau einmal am Zeilenanfang eintragen, etwa `DEC-01 [entschieden]: CSV`. Ohne Beschluss warten nur abhängige Schritte.

| Kennung | Entscheidung |
| --- | --- |

### Schritte

| Nr. | Schritt | Anforderungen | Art | Contract | Wartet auf | Status |
| --- | --- | --- | --- | --- | --- | --- |

### Freigaben

Diese Zeilen schreibt nur der Auftraggeber.
```

### Wortlaut Englisch

```markdown
## Coding

Mode: aios-coding
Base:
Test command:
Test command per requirement:

### Requirements

| ID | Requirement | Acceptance |
| --- | --- | --- |

### Open decisions

Keep the question in the plan. Record the decision once at the start of a line in `NOTES.md`, for example `DEC-01 [decided]: CSV`. Only dependent steps wait for a decision.

| ID | Decision |
| --- | --- |

### Steps

| No. | Step | Requirements | Type | Contract | Waits for | Status |
| --- | --- | --- | --- | --- | --- | --- |

### Approvals

Only the person who commissioned the work writes these lines.
```

### Bezeichnungen in beiden Sprachen

| Deutsch | Englisch |
| --- | --- |
| `Modus: aios-coding` | `Mode: aios-coding` |
| `DEC-01 [entschieden]: CSV` in `NOTIZEN.md` | `DEC-01 [decided]: CSV` in `NOTES.md` |
| `Basis`, `leer` | `Base`, `empty` |
| `offen`, `in Arbeit`, `erledigt`, `entfällt` | `open`, `in progress`, `done`, `dropped` |
| `wartet`, `umgesetzt`, `geprüft` | `waiting`, `implemented`, `verified` |
| `Verhalten`, `Refactoring`, `Einrichtung` | `behavior`, `refactoring`, `setup` |
| `ja`, `nein` | `yes`, `no` |
| `kein Test gefunden`, `veraltet`, `rot`, `grün` | `no test found`, `stale`, `red`, `green` |
| `ohne Befund`, `Befunde` | `no findings`, `findings` |
| `standard` in der Kopfzeile `Konfiguration` | `default` |
| Kopfzeilen im Contract: `Anforderungen`, `Schritt`, `Schnittstelle` | `Requirements`, `Step`, `Interface` |
| Abschnitte im Contract: `Sollfall`, `Fehler- und Grenzfälle`, `Bestand und Rückfallweg`, `Tests` | `Expected behavior`, `Error and edge cases`, `Existing state and rollback`, `Tests` |
| Kopfzeilen der Prüfbelege: `Stand`, `Anforderungen`, `Basis`, `Konfiguration`, `Ergebnis`, `Kontext`, `Erstellt` | `State`, `Requirements`, `Base`, `Configuration`, `Result`, `Context`, `Created` |
| `Freigabe Prototyp: <Name>, <Datum>, Frage: <Beobachtungsfrage>` | `Approval prototype: <name>, <date>, question: <observation question>` |
| `belege/uebergabe.md`, `NOTIZEN.md` | `evidence/handover.md`, `NOTES.md` |

Die Kennungen `REQ-01`, `DEC-01` und `S1` und die Platzhalter `{req}` und `{req_ident}` sind in beiden Sprachen gleich.

## 12. Ergänzungen zum PRD

Diese Punkte stehen so nicht im PRD. Sie gelten seit Axels Abnahme vom 11.12.2026. Wo Axel einen Punkt im Dialog einzeln entschieden hat, steht das dabei:

- **Projektkonfiguration.** Das PRD verlangt eine Projekt-Konfiguration für die Pfade, nennt aber keinen Ort. Vorschlag: `.aios/config.json`. Welche Fassung für welchen Vorgang gilt, regelt Abschnitt 10.
- **Übergabe.** Das PRD verlangt eine Übergabe, nennt aber keinen Ort. Vorschlag: `belege/uebergabe.md`. Unter `.aios/` kommt so zu den vier Einträgen aus dem PRD nur `config.json` dazu.
- **Offene Entscheidungen.** Der Plan führt sie mit der Kennung `DEC`, damit ein Schritt auf sie warten kann. Die Entscheidung selbst steht weiter nur in `NOTIZEN.md`.
- **Abhängigkeit von Schritten.** Das PRD kennt nur Schritte, die auf eine Entscheidung warten. Der Vorschlag lässt einen Schritt auch auf einen anderen Schritt warten.
- **Basis.** Der Plan hält den Commit fest, auf dem der Auftrag aufsetzt. Das PRD verlangt die Prüfung des gesamten neuen Änderungsstands, nennt aber keinen Bezugspunkt. Fehlt das Objekt dieses Commits im Repo, ist der Sperrpunkt Übergabe nicht erfüllt.
- **Zweiter Testbefehl.** Das PRD nennt einen Testbefehl im Plan. Der Vorschlag verlangt zusätzlich einen Testbefehl je Kennung.
- **Contract auch bei Bestandsänderung.** Das PRD macht den Contract nur bei geändertem Schnittstellenverhalten zur Pflicht. Der Vorschlag verlangt ihn auch, wenn ein Schritt bestehende Daten, Konfiguration oder installierte Dateien ändert, damit Bestand und Rückfallweg einen festen Ort haben. Bei Contract `ja` prüfen beide Sperrpunkte den vollständigen Contract bei jeder Art, und ein Einrichtungsschritt ohne Anforderung ordnet ihn über die Schrittnummer zu (Entscheidung Axel, 11.12.2026, nach der neunten Prüfung durch Codex). Dass das für jeden Schritt ohne Anforderung gilt, hat die Hauptsession ergänzt (Übergabe von Schritt 2b, Abschnitt 19).
- **Commit prüft mehr.** Das PRD verlangt beim Commit eine grüne Suite für den aktuellen Stand und keine Datei unter `prototyp/`. Aktuelle Belege von Bug-Scan und Review verlangt es erst zur Übergabe, so steht es im Absatz „Sperrpunkte genauer“. Der Commit prüft die Bedingungen der Schrittart bei zugeordneten Code-Commits nach. Bei Merges und Commits ohne Code gelten die eigenen Tabellenzeilen. Die Grundregel lässt in den Klassen Code, Build, Test und Contract keine Änderung außerhalb des Commits zu, verlangt die Belege im selben Commit und ordnet jeden Commit mit Code-Änderung, der kein Merge-Commit ist, einem Schritt zu. Kein Commit außer einem Merge-Commit setzt mehr als einen Schritt neu auf `erledigt`. Kein Commit mit Code-Änderung öffnet einen erledigten Schritt wieder, auch kein Merge-Commit. Der Commit schützt außerdem verankerte Rot-Belege und lässt eine Änderung der Konfiguration nur ohne Code-Änderung zu, ausgenommen im Einrichtungsschritt und im Merge-Commit. Für Merge-Commits gilt eine eigene Regel.
- **Start nur mit sauberem Stand.** Der Ablauf-Skill prüft beim Start, ob die Hooks aktiv sind und ob uncommittete Änderungen vorliegen.
- **Zusätzliche Prüfpunkte für das Review.** Das PRD nennt zwei Prüffragen für das Code-Review. Abschnitt 9 gibt ihm sechs weitere Prüfpunkte, weil sich diese Wege technisch nicht schließen lassen.
- **Rot-Beleg gehört zu einem Schritt.** Er trägt die Schrittnummer und die Testdateien. Vor einem neuen Schritt ist der Code committet. Mit dem ersten Code-Commit des Schritts sind seine Rot-Belege verankert. Nach einer Wiederöffnung nennt der Rot-Beleg außerdem deren Commit.
- **Höchstens ein Schritt in Arbeit.**
- **Modus-Zeile bleibt (Entscheidung Axel, 11.12.2026).** Der Commit lehnt das Entfernen oder Ändern der Zeile ab. Den Modus beendet nur der Auftraggeber selbst, außerhalb des Clients.
- **Erledigt erst nach grünen Läufen je Kennung (Entscheidung Axel, 11.12.2026).** Der Agent setzt einen Schritt erst auf `erledigt`, wenn die Tests jeder Kennung am Endstand grün belegt sind. Der Commit prüft das nicht.
- **Erneut begonnener Schritt (Entscheidung Axel, 11.12.2026).** Ein erledigter Schritt kann wieder auf `in Arbeit` gesetzt werden. Der Wechsel wird ohne Code-Änderung committet, und bei der Art `Verhalten` braucht jede Kennung danach einen neuen Rot-Beleg. Die Übergabe listet jeden solchen Schritt. Nach der neunten Prüfung durch Codex hat Axel am selben Tag dazu entschieden: Der Sperrpunkt Commit lehnt einen Commit mit Code-Änderung ab, der den Wechsel enthält, und ein Rot-Beleg zählt danach nur, wenn er den Commit der Wiederöffnung nennt. Eine Wiederöffnung, die nur in einem hereingemergten Zweig liegt, listet die Übergabe nicht. Das steht als offener Weg in Abschnitt 9.
- **Maßgebliche Fassung von Plan und Notizen (Entscheidung Axel, 11.12.2026, nach der neunten Prüfung durch Codex).** Der erste Sperrpunkt und die Übergabe lesen Status und Entscheidungen im Arbeitsbaum, der Sperrpunkt Commit liest den anstehenden Commit. Ein Abschluss ist vorläufig, bis er committet ist. Er hebt das Verbot des Vorspulens erst mit seinem Commit auf.
- **Letzter geprüfter Schritt (Entscheidung Axel, 11.12.2026).** Das PRD verlangt ihn für die Wiederaufnahme, nennt aber keine Reihenfolge. Ein Commit, der kein Merge-Commit ist, schließt höchstens einen Schritt ab. Die Reihenfolge folgt damit den Commits. Ist bei mehreren geprüften Schritten derselbe Commit der jüngste, der sie neu auf `erledigt` setzt, oder sind ihre Abschlüsse noch nicht committet, entscheidet die Tabelle Schritte. Unter den Commits betrifft das nur Merge-Commits und Commits, die die Sperre nicht geprüft hat. Diesen letzten Fall hat die Hauptsession nach der Prüfung der Änderungen aus dem Dialog ergänzt (Übergabe von Schritt 2b, Abschnitt 18), Axel hat ihn nicht einzeln entschieden. Ein noch nicht committeter Abschluss ist vorläufig.
- **Neue Tests bleiben bis zum ersten Code-Commit lokal (Entscheidung Axel, 11.12.2026).** Das folgt dem PRD, das für jeden Commit eine grüne Suite verlangt. Einen eigenen Commit nur mit scheiternden Tests gibt es nicht.
- **Ungeregelter Fall am Commit (Entscheidung Axel, 11.12.2026).** Passt ein Commit zu keiner Art oder lässt sich eine Prüfung nicht durchführen, lehnt der Sperrpunkt ab, und der Agent legt den Fall dem Auftraggeber vor.
- **Lesart zum Rot-Beleg.** Ein vorher erklärter Fehler wegen fehlenden Codes zählt als erwartetes Scheitern. Voraussetzung ist, dass das Testwerkzeug den Test als gescheitert meldet, siehe Abschnitt 7.
- **Pfadklassen Build und Beleg** und die Art `Einrichtung`. Die Übergabe listet jede geänderte Build-Datei und jede geänderte Doku-Datei.
- **Testbeleg hängt am Testbefehl.** Ein Beleg zu Tests gilt nur für den Befehl, der im Plan steht. Eine Änderung an den Testbefehlen wird committet, bevor der nächste Schritt beginnt.
- **Beleg nennt die Konfiguration.** Jeder Beleg hält die Fassung der Projektkonfiguration fest, mit der er entstanden ist, und gilt nur mit ihr. Verankerte Rot-Belege behalten den Bezug zur Konfiguration ihres verankernden Commits.
- **Anforderungen im Prüfstand.** Bug-Scan und Review halten zusätzlich eine Prüfsumme der Tabelle Anforderungen fest und gelten nur, solange sie passt. Das PRD bindet Prüfbelege nur an den Stand der Dateien.
- **Git als Voraussetzung.** Der Modus gilt, wenn seine Zeile im letzten Commit, im Index oder im Arbeitsbaum steht. Den Index hat Axel am 11.12.2026 mit der Regel zur Modus-Zeile entschieden.
- **Merge nur nach Abschnitt 9.** Vom Rot-Beleg bis zum letzten Commit des Schritts gilt die dortige Ausnahmeregel. Solange ein Schritt der Art `Verhalten` `in Arbeit` ist, wird nicht vorgespult (Entscheidung Axel, 11.12.2026). Ob Rot-Belege verankert sind, entscheidet allein die Suche auf der Linie der ersten Elternteile.
- **Englische Namen** `NOTES.md`, `evidence/` und `handover.md`. Das PRD nennt nur die deutschen. Die Sprache erkennt das Skript an der Notizdatei.
- **Auftraggeber statt Axel.** Die Freigabezeile nennt einen Namen, damit die Regel auch für andere Nutzer gilt. Im Umbau ist das Axel.

## 13. Offene Punkte für Schritt 4

### Bearbeitungsstand vom 12.12.2026

Die folgende Tabelle ordnet die offenen Punkte aus Schritt 2b den geprüften Regeln zu. Maßgeblich für den Nachweis sind die [Testliste](../.aios/belege/schritt-4/tests.tsv), die [Clientproben](../.aios/belege/schritt-4/clients.md) und die [Übergabe zu Schritt 4](../pruefungen/umbau-aios-coding/schritt-4-uebergabe.md).

| Frage | Ergebnis und Grenze |
| --- | --- |
| Testwerkzeuge, Abbruch, Fehlertext | [Runner](../module/aios-coding/scripts/runners.py) und [Gegenproben](../tests/test_coding_runners.py) prüfen Python unittest und vollständiges JUnit-XML. Ein einziger vorab genannter Text muss in jeder Fehlermeldung enthalten sein. |
| Kontextkennung | Claude Code liefert `agentId` für den Prüfer und eine Sitzungskennung. Codex liefert verschiedene `thread_id` auch bei gemeinsamer `session_id`. Das [Skript](../module/aios-coding/scripts/reviews.py) vergleicht Kennungen. Es hat keinen unabhängigen Identitätsnachweis. |
| Ereignisse und Merge | Die [Zuordnungen](installer.md#aios-coding-hinzufügen-und-aktivieren) nutzen `PreToolUse`. Axel hat direkte Commits aus dem Index und die Vorbereitung mit `git merge --no-ff --no-commit <Zweig>` gewählt. Suite und Commit folgen getrennt. Unklare Varianten sperren. Keine Git-Konfiguration wird verändert. |
| Pfadklassen und Größe | Die [feste Liste](../module/aios-coding/config/classes.json) ergänzt Projektmuster. Alle Git-Pfade werden verarbeitet, ohne Stichproben. Ein Messfehler ist kein positiver Nachweis. Die [Tests](../tests/test_coding_boundaries.py) prüfen auch Dateien jenseits der ersten zwei Gruppen zu je 128 Pfaden. |
| Umlaute und Untermodule | Maßgeblich sind die von Git gelieferten Pfadbytes. Die Messung prüft den Gitlink und den zugehörigen Stand, ein nicht prüfbarer oder lokal geänderter Untermodulinhalt sperrt. |
| Basis | Der Start trägt den aktuellen Git-Stand ein. Die Übergabe vergleicht mit dem ersten erkennbaren Coding-Plan und zeigt Änderungen. Eine von Git unabhängige Aufzeichnung des Startzeitpunkts gibt es nicht. |
| Normalisierung | Der [Vergleich](../module/aios-coding/scripts/repository.py) beachtet die Git-Einstellungen des Profils. Rohinhalt und Modus werden getrennt mit dem von Git geführten Stand verglichen. |
| Umgebung | Für jeden Lauf gibt es einen privaten Ordner. Der Runner übernimmt keine Zugangsdaten oder Testfilter aus der Prozessumgebung. Werkzeugwahl, installierte Abhängigkeiten und ignorierte Dateien bleiben Grenzen. |
| Nachträgliche Listeneinträge | [Übergabetests](../tests/test_coding_handover.py) prüfen neue und erneut veränderte Doku-Dateien, die Änderung während eines Reviews und zurückgenommene Build-Änderungen. Sie entwerten bei gleichem Prüfgegenstand keinen Bericht. |
| Frühere, zurückgenommene Eingriffe | Eine vollständige Schreibchronik ließ sich in keinem Client belegen. Die Prüfung bindet den Rot-Lauf an den gemessenen Code-Stand. |
| Tatsächliche Testnamen | Bei unittest zählt der gelaufene Methodenname, bei JUnit `testcase.name`. Tests zu dynamischen Namen, Umbenennungen und reinen Kommentaren stehen in [Gates](../tests/test_coding_gates.py), [Grenzfällen](../tests/test_coding_boundaries.py) und [Runner](../tests/test_coding_runners.py). |
| Abweichende Fassungen | Die [Hook-Tests](../tests/test_coding_hooks.py) und [Merge-Fälle](../tests/test_coding_merge.py) unterscheiden Arbeitsbaum, Index, letzten Commit, ersten Elternteil und Weg zur Basis. Der [Test zum entfernten Testpfad](../tests/test_coding_regressions.py) belegt die zusätzliche Entscheidung aus Abschnitt 7. |

### Befehle und vollständige Berichte

Bei Python gilt `python3 -m unittest discover -s tests`, für einzelne Kennungen etwa `python3 -m unittest discover -s tests -k {req_ident}`. Der [Unterprozess](../module/aios-coding/scripts/unittest_runner.py) erfasst aufgerufene Methoden, Fehlschläge und Fehler bei der Ermittlung der Tests. Ein Kommentar, Dateiname oder Klassenname allein zählt nie. Übersprungene Tests zählen nicht als ausgeführt.

Andere Programme schreiben je Teilbefehl genau einen neuen Bericht an den Platzhalter `{junit}`. Beispielsweise liefert `python3 -m pytest -p no:cacheprovider --junitxml={junit} tests` mit installiertem pytest einen solchen Bericht. Jede `testsuite` braucht die Zahl `tests`. Ein umschließendes `testsuites` darf sie weglassen. Alle vorhandenen Summen für Tests, Fehlschläge, Fehler und übersprungene Tests müssen zu den Fällen passen. Unbekannte Ergebnisformen oder unvollständiges XML sperren. Fehlt im Bericht die Zuordnung zur Quelldatei, hält der Rot-Beleg vorsichtig alle Testdateien fest.

Mehrere Teilbefehle trennt `&&`. Das ist eine Liste für den Runner. Er verwendet keine Shell und prüft nach fachlichem Scheitern auch den nächsten Teil. Startfehler, Abbruch durch Signal, Überschreiten von 60 Sekunden je Teil, ein fehlender Bericht, mehr als 8 MiB XML, keine ausgeführten Tests oder ein Widerspruch zwischen Bericht und Rückgabewert ergeben `error`. Die eingetragenen Programme führen Projektcode aus. Nur geprüfte Befehle in einem geeigneten Testziel verwenden. Ein temporäres Home allein isoliert weder Dateizugriffe noch das Netz.

### Ursprüngliche Fragen aus Schritt 2b

- Woran das Skript je Testwerkzeug den erwarteten Fehler, die Zahl der gelaufenen Tests und die Namen der gescheiterten Tests erkennt. Dazu, woran es erkennt, dass ein Teil eines zusammengefassten Befehls abgebrochen ist oder ein Testbericht ungültig ist. Naheliegend ist ein Bericht im Format JUnit, wo das Werkzeug ihn liefert. Je unterstütztem Werkzeug belegen Prüffälle, dass vollständige Berichte, Testnamen, Fehlertext und der Abbruch eines Teilbefehls richtig erkannt werden.
- Ob ein Rot-Beleg mehrere erwartete Fehlertexte tragen darf, wenn mehrere Tests einer Kennung aus verschiedenen Gründen scheitern. Heute muss ein Fehlertext in der Meldung jedes gescheiterten Tests stehen.
- Wie ein Client die Kennung eines Prüflaufs liefert, die als `Kontext` im Beleg steht, und woran das Skript erkennt, dass sie nicht zur Sitzung gehört, die den Code geschrieben hat.
- An welches Ereignis die Sperrpunkte je Client gehängt werden, ob der Hook einen Merge sieht und ob er in Codex auch Änderungen über das Patch-Werkzeug sieht. Die Hook-Anbindung wird laut PRD je Client getrennt nachgewiesen. Für Codex nennt die Beilage `client-grenzen.md` ein Ereignis vor einem Werkzeugaufruf, aber kein eigenes Ereignis vor einem Commit. Lässt sich die Commit-Sperre dort nicht nativ umsetzen, legt der Agent laut PRD Befund und Alternativen vor und legt keinen Ersatz selbst fest.
- Die vollständigen Standardlisten der Pfadklassen Test und Build und der Umgang mit sehr großen Repos.
- Die Schreibweise von Pfaden mit Umlauten im Fingerprint (Unicode-Normalform) und der Umgang mit geändertem Inhalt in einem Untermodul.
- Ob sich die Basis gegen den Stand beim Start prüfen lässt.
- Ob das Skript erkennt und meldet, wenn der Arbeitsbaum von dem Stand abweicht, den Git führt, etwa beim Ausführungsrecht mit ausgeschaltetem `core.fileMode` oder bei umgewandelten Zeilenenden.
- Ob das Skript die Umgebung eines Testlaufs festlegen oder protokollieren kann, damit sie weder die Suite verkürzt noch das Scheitern eines Rot-Belegs auslöst.
- Ob die Übergabe Listeneinträge kennzeichnen kann, die nach dem letzten Review dazugekommen sind, etwa geänderte Doku-Dateien oder eine zurückgenommene Änderung an einer Build-Datei.
- Ob ein Client eine belastbare Ereignisspur liefert, an der sich erkennen lässt, dass vor dem Rot-Lauf schon Code geschrieben und wieder zurückgenommen wurde.
- Je unterstütztem Testwerkzeug nachweisen, dass beim Refactoring Kennungen in tatsächlichen Testnamen erkannt werden. Die Prüffälle umfassen umbenannte Tests, Kennungen nur in Kommentaren und dynamisch gebildete Testnamen.
- Prüffälle für beide Hooks und das Übergabe-Skript, in denen Arbeitsbaum, Index und letzter Commit verschiedene Planstände zeigen, etwa bei der Modus-Zeile, beim Status eines Schritts und bei den Testbefehlen. Die Sollwerte folgen der Regel zur maßgeblichen Fassung in Abschnitt 3. Die achte, die neunte und die zehnte Prüfung durch Codex rechnen dort mit weiteren Lücken, die zehnte auch bei Merge-Fällen, in denen der erste Elternteil und der Elternteil auf der Linie zur Basis auseinanderfallen. Zeigt ein Prüffall eine Lücke in diesem Entwurf, legt der Agent sie dem Auftraggeber vor und legt keinen Ersatz selbst fest.

### Aus der zehnten Prüfung durch Codex

Codex hat den Stand `0a76948` am 11.12.2026 geprüft. Die sieben folgenden Vorgaben sind am 12.12.2026 vor dem Bau der betroffenen Teile in die Abschnitte 3, 5, 7, 8, 9 und 12 eingeflossen. Der Wortlaut unten dokumentiert den damaligen Befund. Einzelheiten stehen in der Übergabe von Schritt 2b, Abschnitt 20. Bei einem Widerspruch entscheidet der Auftraggeber.

Vorgaben (Entscheidung Axel, 11.12.2026, Wahl „Als Vorgabe für Schritt 4“). Die Fragen an Axel gaben die Vorschläge zum ersten und zum dritten Punkt verkürzt wieder, der volle Wortlaut von Codex steht hier:

- **Umweg über einen Zwischenstatus.** Heute greift die Sperre gegen die Wiederöffnung mit Code nicht, wenn ein erledigter Schritt erst auf `entfällt` oder `offen` und dann auf `in Arbeit` gesetzt wird. Die Suche in Abschnitt 7 erwartet dann ein leeres Feld `reopen_commit`, und ein früherer Rot-Beleg mit leerem Feld kann wieder zählen, wenn der Code wieder auf dem Stand des ursprünglichen Rot-Laufs ist. Vorgabe: „Eine bereits erledigte Schrittnummer wird nur durch einen eigenen Commit ohne Code-Änderung von `erledigt` auf `in Arbeit` erneut begonnen. `offen`, `entfällt` und eine fehlende Planzeile setzen diese Pflicht nicht zurück. Wurde der Schritt dazwischen anders geführt, wird `erledigt` vor der Wiederöffnung wiederhergestellt. Der Commit-Hook lehnt einen erneuten Beginn oder einen Code-Commit zum erneuten Abschluss ohne diesen Übergang ab.“ Betrifft die Abschnitte 3, 7 und 9.
- **Wartender Schritt im Commit ohne Code.** Heute prüft der Sperrpunkt Commit nur bei einem Code-Commit, dass der Schritt nicht wartet. Ein Commit ohne Code kann einen Schritt auf `in Arbeit` setzen, dessen Entscheidung nur im Arbeitsbaum steht. Vorgabe: „Zur Grundregel jedes Commits gehört die Prüfung von Plan und Notizen im Index. Höchstens ein Schritt steht auf `in Arbeit`. Steht einer auf `in Arbeit`, darf er nach diesen Fassungen nicht warten.“ Betrifft die Abschnitte 3 und 9.
- **Contract bei einem Schritt ohne Code-Datei.** Abschnitt 5 sagt die Prüfung durch beide Sperrpunkte zu. Nach den Abschnitten 8 und 9 greifen sie aber nur bei einer Änderung der Klasse Code. Ein Einrichtungsschritt, der nur die Konfiguration ändert und den ersten Test anlegt, kann ohne Contract abgeschlossen werden. Vorgabe: „Besteht ein Schritt mit `Contract ja` ausschließlich aus Änderungen außerhalb der Klasse Code, prüft das Skript beim Start des Schritts den vollständigen Contract im Arbeitsbaum. Der Abschluss-Commit prüft ihn im Index auch ohne Code-Änderung. Die Pfadklassen behalten ihre bisherigen Schreibregeln.“ Betrifft die Abschnitte 3, 5, 8 und 9.

Korrekturen am Wortlaut, ohne neue Entscheidung von Axel:

- **Vermerk der Übergabe bei einer Wiederöffnung, die nicht committet ist.** Der Vermerk je Kennung in Abschnitt 7 kann einen alten Rot-Beleg als passend lesen, obwohl nach der Bedingung Schritt keiner gilt. Korrektur: „Steht der Schritt im letzten Commit auf `erledigt` und im Arbeitsbaum auf `in Arbeit`, meldet die Übergabe je Kennung ‚Wiederöffnung noch nicht committet, kein passender Rot-Beleg‘. Das gilt auch bei gestagter Wiederöffnung. Nach ihrem Commit passt nur ein Beleg, der diesen Commit nennt. Ein leeres Feld passt beim erstmaligen Beginn.“
- **Zweig mit einem noch laufenden Schritt.** Abschnitt 9 beschreibt nicht, wie ein Zweig hereinkommt, in dem ein auf der Ziellinie erledigter Schritt noch `in Arbeit` ist. Der Ablauf ist gangbar. Korrektur: „Ist der Schritt auf der Ziellinie `erledigt` und im Seitenzweig noch `in Arbeit`, behält der Merge `erledigt` bei, sofern das fachlich zutrifft. Soll die Arbeit fortgesetzt werden, wird der Schritt zuerst auf der Ziellinie in einem eigenen Commit ohne Code wieder geöffnet. Der Merge behält die Ziellinie als ersten Elternteil. Vor eigenen Code-Änderungen entstehen die frischen Rot-Belege nach der Merge-Regel.“
- **Vermerk beim Seitenzweig.** Der letzte Satz der Zeile zum Seitenzweig in der Tabelle „Was sich technisch nicht erzwingen lässt“ ist zu weit gefasst. Die Übergabe meldet den fehlenden Rot-Beleg nicht in jedem Fall. Korrektur: „Bleibt die Wiederöffnung außerhalb der Linie zur Basis, fehlt sie in der Statusliste. Der Rot-Vermerk folgt unabhängig davon der Linie der ersten Elternteile. Ist der übernommene Beleg einem anderen Wiederöffnungs-Commit zugeordnet als dem dort ermittelten, meldet die Übergabe einen fehlenden passenden Rot-Beleg. Bleibt ein zur Ziellinie passender älterer Beleg liegen, kann der Vermerk weiterhin ‚vorhanden‘ lauten.“
- **Kurzfassungen in Abschnitt 12.** Drei Stellen kürzen die Detailregeln zu stark: die Nachprüfung beim Commit ohne Code, der Bezug verankerter Rot-Belege zur Konfiguration und der Zeitraum des Merge-Verbots. Es gelten die Detailregeln. Korrektur: „Der Commit prüft bei zugeordneten Code-Commits die Bedingungen der Schrittart nach. Für Merge-Commits und Commits ohne Code gelten ihre Tabellenzeilen. Verankerte Rot-Belege behalten den Bezug zur Konfiguration ihres verankernden Commits. Zwischen dem Rot-Beleg und dem letzten Commit des Schritts wird nur nach der Ausnahmeregel in Abschnitt 9 gemergt.“
