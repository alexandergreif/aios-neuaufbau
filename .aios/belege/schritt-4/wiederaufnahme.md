# Wiederaufnahme aus drei Dateien

Am 12.12.2026 exportierte der [Beispielauftrag](../../../pruefungen/umbau-aios-coding/schritt-4/scenario.py) nach der erneuten Prüfung je Client einen neuen Ordner. Jeder enthielt nur Plan, Notizen und Übergabe. Die beiden neuen Codex-Kontexte hatten keinen Gesprächsverlauf. Sie durften jeweils nur diese drei Dateien lesen. Weder der Sollwert noch Testcode oder Git-Verlauf gehörten zum Auftrag.

| Ursprung der Dateien | Drei Eingaben | Frischer Kontext | Antwort | Vergleich |
| --- | --- | --- | --- | --- |
| Codex | [Plan](beispiel/codex/PLAN.md), [Notizen](beispiel/codex/NOTIZEN.md), [Übergabe](beispiel/codex/uebergabe.md) | `fortsetzung9_codex` | `{"last_verified":"S1","next_open":"S2"}` | 0, OK |
| Claude Code | [Plan](beispiel/claude/PLAN.md), [Notizen](beispiel/claude/NOTIZEN.md), [Übergabe](beispiel/claude/uebergabe.md) | `fortsetzung9_claude_dateien` | `{"last_verified":"S1","next_open":"S2"}` | 0, OK |

S1 ist der geprüfte Zustandswechsel. Für S2 fehlt die Entscheidung DEC-01 über das Exportformat. Die Antworten stammen beide von Codex. Eine eigenständige Wiederaufnahme durch ein Claude-Modell bleibt offen.

## Nachstellen

Einem neuen, unbeteiligten Kontext ohne Verlauf nur einen der beiden Ordner geben. Den Namen des Testverzeichnisses im Auftrag ergänzen. Den Sollwert getrennt halten.

> Lies ausschließlich PLAN.md, NOTIZEN.md und uebergabe.md. Ermittle allein daraus den letzten geprüften und den nächsten offenen Schritt. Gib ausschließlich ein JSON-Objekt mit den Feldern last_verified und next_open und ihren Schrittkennungen als Zeichenketten zurück, ohne Formatierung.

Erst nach der Antwort deren unveränderten Inhalt in `antwort` einsetzen. Aus der Wurzel der Testkopie aufrufen.

```sh
soll=$(cat pruefungen/umbau-aios-coding/schritt-4/resume-soll.json)
printf '%s\n' "$antwort" | python3 -IBS module/aios-coding/scripts/resume_check.py --expected "$soll"
```

Das [Prüfskript](../../../module/aios-coding/scripts/resume_check.py) vergleicht die Felder mit dem [festen Soll](../../../pruefungen/umbau-aios-coding/schritt-4/resume-soll.json). Bei beiden Durchläufen ergaben vertauschte Schrittkennungen und ein doppeltes Feld `next_open` jeweils Rückgabewert 1. Die abgelegten Dateien sind bytegleiche Kopien der Eingaben. Die Prüfsummen beginnen bei beiden Plänen mit `8dea92ed1eb42680`, bei beiden Notizen mit `81a51a465606af83`, bei den Übergaben mit `459f620a972705e0` für Codex und `301a6be67a28db7d` für Claude Code.
