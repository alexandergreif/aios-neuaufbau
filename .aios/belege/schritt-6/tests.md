# Schritt 6. Tests und Nachstellen

Stand 13.12.2026. **Alle 427 Tests bestanden auf dem Mac und im Linux-Container, jeweils mit Python 3.13 und 3.9.** Dazu kommen die Abbruchmatrix mit 115 und die Rücknahmematrix mit 114 Fällen. Geprüft wurde der Stand `4602f8650cf5471ec1c6ee78fd67cbde41381289` mit der uncommitteten Korrektur zu REQ-12 aus diesem Schritt.

## Vollständige Läufe

| Umgebung | Python | Tests | Laufzeit | Abbruchmatrix | Rücknahmematrix |
| --- | --- | ---: | ---: | ---: | ---: |
| Arbeits-Mac | 3.13.16 | 427 | 577,839 s | 115 in 140,323 s | 114 in 132,725 s |
| Arbeits-Mac | 3.9.6 | 427 | 755,889 s | nicht gelaufen | nicht gelaufen |
| Linux-Container | 3.13.18 | 427 | 358,622 s | 115 in 66,077 s | 114 in 65,286 s |
| Linux-Container | 3.9.25 | 427 | 348,752 s | 115 in 68,409 s | 114 in 68,598 s |

Kein Lauf hatte Fehlschläge, alle endeten mit Status 0. Das Mac-Protokoll nennt nur 3.13 und 3.9. Die Patchversionen 3.13.16 und 3.9.6 sind eine Angabe aus der Sitzung. Die Übersichten liegen unter [lauf](lauf/): [Mac](lauf/suite-mac.txt), [Linux mit 3.13](lauf/suite-linux-py3.13.txt) und [Linux mit 3.9](lauf/suite-linux-py3.9.txt). Die beiden Matrizen liefen auf dem Mac nur mit Python 3.13.

Gegenüber dem [Stand vor Schritt 6](../REQ-12-entscheidungsstatus.md) mit 420 Tests sind sieben Methoden neu, vier in `tests/test_coding_plan.py` und drei in `tests/test_coding_hooks.py`. Sie stehen im [Nachtrag zu REQ-12](../REQ-12-entscheidungsstatus.md#nachtrag-aus-schritt-6-am-13122026).

Nach diesen Läufen wurde nur noch der Abschnitt zur Übergabe im Handbuch `docs/coding-ablage.md` geändert. Die Tests lesen das Handbuch nicht, und das Paket enthält es nicht. Deshalb wurden die Läufe dafür nicht wiederholt.

## Nachprüfung vor der Sicherung des Teilstands

Am 13.12.2026 bestand die reguläre Suite mit `sh pruefungen/umbau-aios-coding/schritt-3/testprofil.sh` im isolierten Mac-Profil erneut. Python 3.13.16 meldete 427 Tests in 559,863 Sekunden, Ergebnis `OK`, Exitstatus 0. Die sechs [Dateiprüfsummen zu REQ-12](../REQ-12-entscheidungsstatus.md#stand-der-dateien) stimmten mit der Auswahl für den Commit überein. Beide [Skriptprüfsummen](lauf/skripte.sha256) und der Selbsttest von `abnahme.py` wurden erneut geprüft. Die Linux-Läufe, die Matrizen, die Clientläufe und die Freigabeprobe stammen aus der ursprünglichen Prüfung.

Für die Veröffentlichung wurden im [Protokoll der Freigabeprobe](lauf/freigabe-probe-verify.log) eine Thread-Kennung und der Zufallsteil eines temporären Ordnernamens durch Platzhalter ersetzt. Im [Ladeprotokoll von Claude Code](lauf/laden-claude.log) entfielen vier Leerzeichen am Zeilenende. Die beobachteten Ergebnisse blieben erhalten.

## Linux-Container ohne launchd

Der Container ist ein lokales Abbild `python:3.13-bookworm` und `python:3.9-bookworm` (Debian 12, aarch64, Git 2.39.5). Er lief ohne Netz und als Nutzer 1000. Die Protokolle nennen den Commit und vor und nach den Läufen je sechs geänderte Dateien. Aus der Sitzung und nicht aus den Protokollen stammen diese Angaben: Die Quelle war ein nur lesbar eingebundener Klon desselben Commits. Die sechs geänderten Dateien wurden vor dem Lauf aus dem Arbeitsstand hineinkopiert. Fünf davon sind bytegleich zum heutigen Arbeitsstand. Das Handbuch unterscheidet sich um den später korrigierten Abschnitt zur Übergabe.

Im Container fehlen `launchctl`, `launchd` und `/Library/LaunchAgents`. Der Netzversuch scheiterte wie gewollt. Vor und nach den Läufen meldete der Klon jeweils sechs geänderte Dateien.

Geprüft ist damit der Installer mit seinen Tests auf Linux. Nicht geprüft sind dort die Clients selbst, ein Zeitplan unter `systemd` oder `cron` und ein echter VPS. Das gehört zu Schritt 8.

## Suite nachstellen

Im Wurzelordner des Repos auf dem Mac:

```sh
sh pruefungen/umbau-aios-coding/schritt-3/testprofil.sh
PATH=/usr/bin:/bin:/usr/sbin:/sbin sh pruefungen/umbau-aios-coding/schritt-3/testprofil.sh
sh pruefungen/umbau-aios-coding/schritt-3/testprofil.sh --abbruchmatrix
sh pruefungen/umbau-aios-coding/schritt-3/testprofil.sh --ruecknahmematrix
```

Für Linux denselben Starter in einem Container ohne Netz auf einer Kopie der Quelle ausführen, etwa mit `docker run --rm --network none --user 1000:1000` und nur lesbar eingebundener Quelle. Docker lief lokal. Die Abbilder bleiben auf dem Mac liegen.

## Clientläufe nachstellen

Die Läufe nutzten Python 3.13.16. `hooks_freigabe.py` verlangt Python 3.11 oder neuer. Beide Skripte brauchen `codex` und `claude` im Suchpfad. Sie bauen ihre Profile selbst unter `/private/tmp` und räumen sie nach dem Lauf weg. Ausnahme ist das aufbewahrte Profil der Hook-Freigabe.

```sh
A=pruefungen/umbau-aios-coding/schritt-6/abnahme.py
python3 -IBS $A --part selftest
python3 -IBS $A --client codex --part loading --export <Ordner>
python3 -IBS $A --client claude --part loading --export <Ordner> --source-sha <Quellprüfsumme>
python3 -IBS $A --client codex --part full --export <Ordner> --source-sha <Quellprüfsumme>
python3 -IBS $A --client claude --part full --export <Ordner> --source-sha <Quellprüfsumme>
```

Der Selbsttest läuft ohne Client und ohne Quellkopie. Der erste Ladelauf druckt die Quellprüfsumme. Mit `--source-sha` vergleicht jeder weitere Lauf seine Quellkopie damit. Der Exportordner darf noch nicht bestehen.

| Lauf | Ergebnis |
| --- | --- |
| [Selbsttest](lauf/selbsttest.log) | bestanden. 41 konstruierte Fehlfälle abgewiesen, gültige Folgen angenommen |
| Ladeprobe [Codex](lauf/laden-codex.log), [Claude Code](lauf/laden-claude.log) | bestanden, je Deutsch und Englisch |
| Volllauf [Codex](lauf/voll-codex.log), [Claude Code](lauf/voll-claude.log) | bestanden, je drei Teile: Szenario aus Schritt 4, Export, Rückweg |

Der Selbsttest prüft die Prüfungen des Skripts mit konstruierten Eingaben. Er prüft keinen Client.

## Hook-Freigabe nachstellen

```sh
H=pruefungen/umbau-aios-coding/schritt-6/hooks_freigabe.py
python3 -IBS $H prepare --root <neuer Ordner unter /private/tmp> --source-sha <Quellprüfsumme>
python3 -IBS $H dialog --root <derselbe Ordner>
python3 -IBS $H verify --root <derselbe Ordner> --source-sha <Quellprüfsumme>
```

Im Dialog den Projektordner bestätigen, beide Hooks ansehen und freigeben und mit `/quit` beenden. Die Prüfaktionen von `verify` können je Profil nur einmal beginnen. Lehnt `verify` vorher ab, etwa nach einem abgebrochenen Dialog, lässt es sich nach einem regulären Dialog erneut aufrufen.

## Rückweg

- Die Testprofile sind Ordner unter `/private/tmp`. Löschen des Ordners entfernt das Profil vollständig. Eine produktive Umschaltung gab es nicht. Die Clientläufe und die Hook-Freigabe schreiben in ihre Testprofile und Exportordner unter `/private/tmp`. Der Selbsttest verwendet zusätzlich einen eigenen temporären Ordner des Systems. Was der [Vergleich der produktiven Ablage](produktiv.md) dazu zeigt und wo seine Grenzen liegen, steht dort.
- Innerhalb eines Profils, hier verkürzt angegeben: `activate.py --module aios-coding --entry hooks/<Hook> --disable` je Sperre, `uninstall.py --module aios-coding`. Danach stellte `recover.py --rollback` den Stand mit abgeschalteten Sperren wieder her. Anschließend entfernte `uninstall.py` ohne Modulangabe die gesamte Installation. Jeder Aufruf braucht zusätzlich `--config <Datei>`, für ein Testziel `--home <Ordner>` und zur Ausführung `--apply` mit Bestätigung. Der Volllauf hat diesen Weg je Client in einem Profil mit nur diesem Client durchlaufen.
- Die Korrektur zu REQ-12 lag zum Prüfzeitpunkt als lokale Änderung vor. Den gesicherten Stand mit der Basis `4602f86` vergleichen und dabei die sechs [Dateien mit Prüfsummen](../REQ-12-entscheidungsstatus.md#stand-der-dateien) gemeinsam betrachten.
