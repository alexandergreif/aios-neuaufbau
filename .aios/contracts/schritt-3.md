# Schritt 3 im isolierten Profil

Stand 12.12.2026. Maßgeblich sind [PRD, insbesondere Abschnitt 14](../../docs/PRD.md) und die [Arbeitsliste](../../docs/zielstruktur.md#8-eingaben-für-schritt-3). Die Kennungen beziehen sich auf den [Umbauplan](../PLAN.md).

## Eingaben und Voraussetzungen

REQ-01, REQ-02. Der Installer verwendet ausschließlich bestätigte Pfade eines Testprofils, dessen Sprache, Clientauswahl und explizit ausgewählte Module aus lokalen Quellen. Der Kern liegt in der Quelle unter `module/kern`. Pro Modul gibt es einen vollständigen Vertrag. Die Version des Kerns stammt aus diesem Vertrag. Für alle Bestandteile müssen Pfade, Eigentümer, Version, Sprache, Herkunft und Lizenz feststellbar sein. Programmbedarf und Umgebungsvariablen werden über Namen deklariert. Werte von Zugangsdaten sind keine Eingaben.

## Beobachtbares Ergebnis

REQ-03, REQ-05, REQ-09. Vorschau und Ablehnung schreiben keine Installation. Erst nach ausdrücklicher Bestätigung werden der Kern und ausgewählte Testmodule unter `modules/<id>` innerhalb der Runtime abgelegt. Das Register weist jeden Zielpfad und Befehlsnamen genau einem Modul zu. Die Skills bleiben bytegleich. Die Clientregeln verweisen auf die bestätigten Pfade. Agententext bleibt in der jeweils erzeugten Fassung erhalten. Die reale Agentenzuordnung bleibt offen. Synthetische Daten prüfen die Formate ohne Modellaufruf. Getrennte Freigaben sind für Einrichtung, Hooks, Jobs und MCP erforderlich. Im Nachtlauf werden keine echten Dienste oder Jobs gestartet. Ein Beitrag zur Zeiterfassung ist optional. Nach Entfernung eines Testmoduls bleiben Profil, Projekte, Ausgaben, fremde Dateien und der Kern erhalten. Die private Ablage des Entscheidungsprotokolls und der drei Inventardateien wird vor dem Entfernen der öffentlichen Kopien byteweise geprüft.

## Fehler und Grenzen

REQ-02, REQ-04, REQ-05. Ungültige Quellen, unzulässige Abhängigkeiten, unklare Lizenzen, Kollisionen, belegte Ziele, unsichere Symlinks und lokale Änderungen führen zu einer Meldung und verhindern die betroffenen Schreibvorgänge. Der Installer rät keine Zuordnung. Updates ersetzen nur nachweislich eigene, unveränderte Dateien und Verweise, auch beim Wechsel vom bisherigen Layout. Änderungen zwischen Vorschau und Ausführung dürfen nicht überschrieben werden. Ein fehlender Anbieter eines Erweiterungspunkts stellt nur den Beitrag zurück.

## Nacharbeit nach der Zweitmeinung

REQ-04, REQ-07. Wird ein benötigter, vom Installer angelegter Ordner ausgetauscht, melden Dateistatus und Planung den Konflikt. Fremde Ordner und ihre Inhalte bleiben erhalten. Nach einem abgeschlossenen oder vollständig zurückgenommenen Vorgang kann der Nutzer eine wiederhergestellte, verwaltete Datei ausdrücklich wieder dem Installer zuordnen. Voraussetzung sind eine bestehende Installation, ein eindeutiger Zielpfad, übereinstimmende Bytes, Dateityp, Eigentümer und Rechte sowie genau ein Dateiname pro Objekt. Die Vorschau benennt die Auswahl und die Folgen. Erst nach Bestätigung, erneuter Prüfung und Sicherung darf die neue Zuordnung gelten. Die Datei selbst und der ursprüngliche Plan bleiben unverändert. Die Rücknahme des letzten abgeschlossenen Vorgangs bleibt möglich.

Ein Wechsel zwischen Vorschau und Bestätigung, ein weiterer ungelöster Konflikt, Verknüpfungen, Ordner, Register und fremde Ziele schließen die Übernahme aus. Auch die neuen Sicherungsdateien gehören nur in den bestätigten Vorgangsordner. In einem Ersatzordner darf die Übernahme nichts anlegen. Während eines offenen Vorgangs gilt für Fortsetzung und Rücknahme unverändert die volle Objektprüfung. Ein Prozessabbruch bei der Übernahme darf keine Teilfreigabe ergeben.

## Ergänzung für fremde Skills vom 12.12.2026

REQ-02, REQ-03. Der Installer versteht in `SKILL.md` auch mehrzeilige Beschreibungen, eingerückte Metadaten, Listen und verschachtelte Felder. Für die Kontextgrenzen zählt der gelesene Beschreibungstext einschließlich der verbleibenden Zeilenumbrüche. Ausschließlich die obersten Felder bestimmen Name, Beschreibung und Aufrufregel. Doppelte Schlüssel, fehlende Pflichtwerte, ungültige Einrückung, unzulässige Strukturen in Pflichtfeldern und widersprüchliche Aufrufregeln sperren den Vorgang vor der Installation. Die Feldprüfung lädt keinen fremden Code.

Die Vorschau verändert das Testprofil nicht. Bei Installation und Update bleibt die vollständige Quelldatei einschließlich zusätzlicher Felder und Zeilenenden für beide Clients bytegleich. Die Prüfung umfasst das Entfernen des Zusatzmoduls und den Erhalt des Kerns. Die Regeln für Agenten und die Freigabe ihrer Zuordnung bleiben unberührt.

REQ-02, REQ-03. Für den Abgleich der Aufrufart eines Skills zählt in einer vorhandenen `agents/openai.yaml` nur der eindeutige Wahrheitswert `policy.allow_implicit_invocation`. Weder ein gleichnamiger Eintrag unter einem anderen Schlüssel noch eine Zeile in einem Textblock darf diesen Wert ersetzen. Eine ungültige Vorgabe stoppt Installation und Update vor einer Änderung des Testprofils.

## Erhalt und Rücknahme

REQ-06, REQ-07, REQ-08. Vor dem ersten Eingriff in verwaltete Ziele liegt eine Sicherung vor. Nach einem Prozessabbruch beschreibt das Journal, welche Schritte sicher fortgesetzt oder umgekehrt werden können. Ein neuer Prozess prüft die tatsächlichen Ziele und die Sicherung. Er darf zwischenzeitlich entstandene Dateien, veränderte Inhalte, ausgetauschte Links und fremde Ersatzobjekte nicht überschreiben oder löschen. Ein unklarer Zustand bleibt als Konflikt stehen. Nach Rücknahme werden Dateien, Links und Register mit dem Ausgangszustand verglichen. Technische Belege bleiben erhalten. Die erneute Installation mit bestehenden Zustandsdateien ist nur nach belegter abgeschlossener Deinstallation, Sicherung und bei leerer oder fehlender Runtime zulässig. Keine Umschaltung einer produktiven Umgebung.
