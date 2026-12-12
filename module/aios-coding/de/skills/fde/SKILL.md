---
name: fde
description: Führt einen Coding-Auftrag in sechs Phasen vom Ziel bis zur geprüften Übergabe. Nur auf ausdrücklichen Aufruf mit einem Ziel in ein bis zwei Sätzen.
disable-model-invocation: true
---

# AIOS Coding

Starte ausschließlich nach ausdrücklichem Aufruf. [Aufrufregel für Codex](agents/openai.yaml). Lade je Phase nur die verlinkte Anleitung. Verwende den einen Projektplan und die Notizen. Bei einer Wiederaufnahme lies zusätzlich die letzte Übergabe und prüfe den heutigen Stand erneut.

1. [Anforderungen](phases/01.md) klären. Der Start ist geprüft, Ziel, Grenzen und offene Entscheidungen sind festgehalten.
2. [Plan](phases/02.md) schreiben. Jede Anforderung hat eine Kennung und eine prüfbare Abnahme. Nur ein unabhängiger Schritt beginnt.
3. [Contract](phases/03.md) vereinbaren. Der Schritt ist startfähig und sein erforderlicher Contract vollständig.
4. [Implementierung](phases/04.md) testen und umsetzen. Die Nachweise zur Schrittart liegen vor. Vor einem beauftragten Commit muss die Prüfung des Index bestehen. Für weitere Schritte zurück zu Phase 2.
5. [Prüfung](phases/05.md) mit `bug-scan` und `precommit-review`. Beide Berichte gelten für den gesamten aktuellen Stand. Bei Änderungen wiederhole die betroffenen Phasen.
6. [Übergabe](phases/06.md) schreiben. Nenne Ergebnis, offene Entscheidungen und Grenzen. Melde den Auftrag erst bei erfüllter Abnahme und gültiger Übergabe als fertig.
