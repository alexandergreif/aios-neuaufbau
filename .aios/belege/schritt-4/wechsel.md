# Vom abgenommenen Kern zu AIOS Coding und zurück

Am 12.12.2026 auf dem Arbeits-Mac gelang der [Wechsel](../../../pruefungen/umbau-aios-coding/schritt-4/wechsel.py) in einem deutschen und einem englischen Testprofil. Ausgangspunkt war der lokale Commit `38fa7cd6f6bcc96c28e09aad004b1e3ee5dc68c1` mit 165 Paketdateien. Ein erster Durchlauf mit dem für Schritt 4 vorgefundenen Stand `8a604f5` hatte dieselben Ergebnisse geliefert. Der Git-Vergleich dieser beiden Stände war für `install.sh`, `scripts/` und `module/` leer.

## Nachstellen

Aus der Projektwurzel mit lokal vorhandener Git-Historie, Python 3.13 und macOS-Sandbox ausführen. Die Probe erstellt je Sprache ein eigenes temporäres Home, verwendet die Kommandozeilen des Installers und startet keinen der beiden Clients. Sie benötigt keine Anmeldung und lädt keine Git-Objekte nach.

```sh
python3 -IBS pruefungen/umbau-aios-coding/schritt-4/wechsel.py
```

Pro Sprache gelten diese Vergleiche.

1. Der frühere Installer installiert den damaligen Kern. Keine Prüferdatei und keine der späteren Hook-Dateien ist vorhanden. Die Vorschau des Updates ändert das Home nicht.
2. Das Update mit `--module aios-coding` hebt den Kern auf den aktuellen Stand. Aus 64 Kerneinträgen werden 65. Geändert werden der Modulvertrag und die beiden Skills `precommit-review` und `skill-builder`. Hinzu kommt der Quellgenerator. Beide Prüferdateien sind da. Die Hooks bleiben aus.
3. Die Rücknahme stellt das frühere Register bytegleich wieder her. In der Runtime stimmen die relativen Pfade, Rechte und Inhalte regulärer Dateien sowie die Ziele symbolischer Links mit der Ausgangsmessung überein. Nach dem erneuten Update liegt derselbe neue Kern vor.
4. Beide Hooks werden getrennt aktiviert. Nach einer lokalen Änderung zuerst am Claude-Prüfer, dann am Codex-Prüfer melden Update und Entfernung jeweils den betroffenen Prüfer als Konflikt. Das Home bleibt nach jedem abgelehnten Aufruf im Vergleich unverändert. Erst im Testprofil wird der künstlich geänderte Inhalt wiederhergestellt und nach Prüfung ausdrücklich übernommen.
5. Die Entfernung des Zusatzmoduls erhält den aktualisierten Kern. Die Rücknahme stellt Register, Runtime, beide Agenten und beide Hook-Dateien wieder her. Auch die zweite Entfernung erhält den Kern. Nach jeder Operation vergleicht die Probe die sieben geschützten Dateien mit den Ausgangsbytes. Das sind Konfiguration, Profil, Projektregister, zwei Projektdateien, fremder Skill und frühere Ausgabe.

Der [reguläre Modultest](../../../tests/test_coding_module.py) beginnt zusätzlich mit dem aktuellen Kern und aktualisiert die Quelle des Prüfers. Dabei behalten beide Clientfassungen ihre gemeinsame Herkunft. Dieser Fall trennt die Aktualisierung des Kerns beim Versionswechsel vom bloßen Hinzufügen und Entfernen des Moduls.

## Ausgabe

Die Prüfsummen in der Ausgabe beziehen sich je Sprache auf die sortierte JSON-Darstellung der Dateiliste unter `runtime/modules/kern`. Eingeschlossen sind Pfad, Modus und SHA-256 des Inhalts oder das unveränderte Linkziel. Das Skript vergleicht das Register separat. Journal, Laufzeiten und Identitäten der Dateisystemobjekte sind keine Bestandteile dieser Prüfsumme.

```text
de former inputs 165 core 64 81960ef219db1650a18e95d86e7784bb720da114daa477fcbc648b1db2cfce68
de upgraded core 65 1810a009b9d9bb4c67199232262341fc1d737471274feb705d053606b7b15cb2 ['de/skills/precommit-review/SKILL.md', 'de/skills/skill-builder/SKILL.md', 'modul.json', 'tools/skill_builder.py']
de rollback to former runtime and registry OK
de PASS. Both modified agents block update and uninstall. Removal, rollback and second removal OK. 7 protected fixtures unchanged
en former inputs 165 core 64 a0173e612f99132159cbf0046c84a6cf0b6eed53a5833ac791f51172c0f06004
en upgraded core 65 7a555969fcf079144b721f2245dd7336c6d4692ea4ff9cad02ba429fbe1b1d5c ['en/skills/precommit-review/SKILL.md', 'en/skills/skill-builder/SKILL.md', 'modul.json', 'tools/skill_builder.py']
en rollback to former runtime and registry OK
en PASS. Both modified agents block update and uninstall. Removal, rollback and second removal OK. 7 protected fixtures unchanged
```
