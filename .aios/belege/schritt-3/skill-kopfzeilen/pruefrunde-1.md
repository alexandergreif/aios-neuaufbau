# Erste Prüfung der Skill-Kopfzeilen am 12.12.2026

**Ergebnis vor der Korrektur der Aufrufprüfung.** Der Bug-Scan fand eine Lücke beim Lesen der Codex-Vorgabe für Skills. Das getrennte Code-Review meldete keinen weiteren belegten wichtigen oder blockierenden Fehler. Der erste Stand der Erweiterung wurde deshalb vor der Übergabe korrigiert.

## Auftrag und Umfang

Die beiden neuen Codex-Prüfer erhielten den vollständigen Stand ab `48dc0d0` einschließlich acht noch unversionierter Dateien, die Prüfbelege und den vorgesehenen Antworttext. Beide prüften nur lesend. Der Abgleich ergab 353 betroffene Pfade, 234 vorhandene Dateien mit übereinstimmenden Prüfsummen und Rechten sowie 119 entfernte Pfade. Die SHA-256-Summe der dazugehörigen Liste war `7c3726600a1dbaafa34e0ac50b4d0bb5d2b92d14063585702ad02ed461ac54a2`. Für die früher entfernten privaten Texte galt der [Archivnachweis](../archiv.txt).

Beide glichen die 194 Dateien des Teststands ab. Die SHA-256-Summe der damaligen Liste war `9a203724adcb1987b273c84b5c6d90deb4a5d96045943262e42e432a311df273`. Gegenüber dem [folgenden Prüfstand](pruefstand.tsv) hatten drei Dateien andere Inhalte. Die damaligen Einträge lauten

```text
cc881609f97a82c8cf260f0c1125af98e6b59bb16206e042e715f7e650496819	0644	scripts/module_layout.py
ccc20e62310feee031a4b7a558b4ebd91fe200a97d62c4c7c90a85c6177a3b90	0644	scripts/skill_frontmatter.py
216dc7a6b1ad5e0bc92519c29b344373258639821ec937afd7b2821003fd018e	0644	tests/test_skill_frontmatter.py
```

Die beiden vollständigen Läufe im isolierten Mac-Profil enthielten die bisherigen 273 Tests und zuerst 14 neue Fälle. Mit Python 3.13.16 liefen am 12.12.2026 von 13:18:11 bis 13:28:13 Uhr 287 Tests in 601,514 Sekunden. Mit Python 3.9.6 liefen von 13:18:14 bis 13:30:44 Uhr dieselben 287 Tests in 749,680 Sekunden. Alle bestanden ohne Auslassungen. Beide Abbruchmatrizen mit 115 und 114 Positionen waren grün. Die [Produktivmessung](../../../../pruefungen/umbau-aios-coding/schritt-3/produktiv.md#skill-kopfzeilen-auf-dem-mac) nach diesen Tests war um 13:30:52 Uhr.

## Bug-Scan zu REQ-02 und REQ-03

Der Prüfer fand eine ungenaue Prüfung in `scripts/module_layout.py`, Zeilen 164 bis 168 des ersten Prüfstands. Die seit `c8d74ef` in Schritt 3 verwendete Suche erfasste eine beliebige eingerückte Zeile mit `allow_implicit_invocation: false`. So konnte eine Zeile unter `other` oder in einer mehrzeiligen Notiz die Prüfung bestehen, obwohl `policy.allow_implicit_invocation` fehlte. Ein wirklicher automatischer Aufruf durch Codex ist damit nicht belegt.

Der Prüfer untersuchte außerdem Journal, Sicherung, Wiederaufnahme, Rücknahme, Status, Übernahme, Auswahl, Aktivierung und Teilentfernung. Er meldete dort keinen weiteren konkreten Fehler. Das bekannte Problem beim Austausch der Sperrdatei bleibt zurückgestellt.

## Getrenntes Code-Review

Der zweite Prüfer las die Vertrags- und Projektvorgaben, Übergaben, Anleitung, Antwortvorlage, zentrale Modul- und Zustandswege, Prüfung der Skill-Köpfe samt Aufrufstellen sowie die einschlägigen Tests und Belege. Er bestätigte den Abgleich der 287 Testnamen und die Trennung von Skill- und Agentenprüfung. Er meldete keinen neuen wichtigen oder blockierenden Befund. Keiner der Prüfer führte die Tests aus oder untersuchte produktive Dateien, native Clients, Linux oder externe Nebenwirkungen der Einrichtung.

## Gegenprobe und Korrektur

Die Hauptsession bestätigte den Befund im Testprofil. Die Vorschau akzeptierte alle drei Varianten. Die [fünf zusätzlichen Fehltests](rot.txt) zeigten unter anderem eine erfolgreiche bestätigte Installation mit falschem Schlüsselpfad und ein erfolgreiches Update mit bloßem Text. Ein zulässiger Kommentar hinter der wirklichen Vorgabe führte dagegen zur Ablehnung.

Die neue [Strukturprüfung](../../../../scripts/skill_frontmatter.py) liest die Codex-Vorgabe ausschließlich unter `policy.allow_implicit_invocation`. Für beide Schalter zählen nur die Wahrheitswerte `true` und `false`. Textblöcke und Werte in Anführungszeichen reichen nicht aus. Die [19 gezielten Tests](../../../../tests/test_skill_frontmatter.py) bestanden anschließend mit beiden Python-Versionen. Die Unterlagen zur erneuten vollständigen Prüfung beziehen sich auf den korrigierten Stand.
