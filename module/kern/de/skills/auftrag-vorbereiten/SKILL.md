---
name: auftrag-vorbereiten
description: Formuliert auf bewussten Aufruf einen kopierbaren Arbeitsauftrag aus einer groben Idee, bei längerer autonomer Arbeit mit Blockaden und Zwischenständen. Führt den Auftrag nicht aus.
disable-model-invocation: true
---

# Auftrag vorbereiten

Lies die [gemeinsamen Regeln](../../regeln/kern.md), soweit sie für die Vorbereitung nötig sind. Dieser Skill ergänzt sie und erteilt keine neuen Befugnisse.

Übernimm bereits genannte Ziele, Entscheidungen und Grenzen. Kläre nur wesentliche Lücken. Stelle eine gezielte Frage, wenn Ergebnis, Abnahme, Befugnisse oder ein echter Zielkonflikt keine belastbare Formulierung erlauben. Erfinde keine Quellen, Pfade, Zusagen oder Rechte. Ein unbekannter Arbeitsort kann als zu prüfender Startschritt im späteren Auftrag stehen. Fehlt eine für den Auftrag benötigte Quelle, benenne die Lücke und frage nach dem weiteren Vorgehen. Formuliere keine pauschale Erlaubnis, ohne sie fortzufahren.

Gib einen kopierbaren Prompt für den gewünschten Client aus, für beide Clients nur auf Wunsch. Halte Inhalt und Befugnisse beider Fassungen gleich. Der Prompt nennt Ergebnis, beobachtbare Abnahme, Grenzen und einen bekannten Startpunkt oder die nötige Bestandsprüfung. Bewahre vorhandene Änderungen, wenn der Auftrag an bestehenden Dateien arbeitet. Übernimm externe Schreib-, Sende-, Veröffentlichungs-, Lösch- oder Produktionsrechte nur aus dem konkreten Nutzerauftrag. Eine bei Bugfixes nötige Diagnosebestätigung bleibt bestehen, sofern sie nicht bereits vorliegt.

Für ausdrücklich längere autonome Arbeit ergänze erlaubte Mittel, Zwischenstände, echte Blockaden und eine Stoppbedingung. Ein Blocker ist kein erreichtes Ergebnis. Zeit-, Kosten- oder Tokenbudget nur aufnehmen, wenn es vorgegeben oder für die Aufgabe entscheidend ist. Prüfe die tatsächlichen Fähigkeiten des Zielclients, bevor du eine spezielle Eingabeform empfiehlst. Ein normaler Promptkörper muss auch ohne Goal-Funktion nutzbar bleiben. Erzwinge keinen `/goal`-Befehl.

Gib den fertigen Prompt in einem beschrifteten Codeblock aus und nenne nötige Annahmen kurz darunter. Ist noch kein belastbarer Prompt möglich, stelle die entscheidende Rückfrage statt Platzhalter als fertig auszugeben. Die Vorbereitung allein startet keinen Auftrag oder autonomen Lauf und verändert keine Dateien oder externen Systeme. Hat der Nutzer zusätzlich ausdrücklich die anschließende Ausführung beauftragt, bearbeite diesen Folgeauftrag nach der Vorbereitung im bereits autorisierten Umfang. Erhalte nötige Diagnosefreigaben und Quellenklärungen. Die bloße Formulierung eines ausführbaren Prompts ist keine solche Beauftragung.

[Synthetische Prüffälle](references/prueffaelle.md) dienen der späteren Verhaltensprüfung. Ihre Aufnahme ist kein Nachweis für bestandene Modelltests.

Für die Prüfung der Aufrufart in Codex siehe [Aufrufregel](agents/openai.yaml).
