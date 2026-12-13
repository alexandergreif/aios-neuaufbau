# Contract für Modulbeigaben und getrennte Freigaben

Anforderungen: REQ-18
Schnittstelle: Lokale Modulquelle, Installer, Aktivierungsregister und Journal

## Sollfall

Eine WOFF2-Schrift mit passender Endung und Signatur bleibt bytegleich in beiden Skillzielen. Nur die Zeichenzählung entfällt für sie. Ein normales Modul kann mehrere Benachrichtigungsereignisse mit einem Schalter verbinden. Der Installer ordnet Stop und SubagentStop beiden Clients zu, Notification und die Skriptanzeige nur Claude Code. Einträge in `statuslines` haben eine eigene ID, Skriptdatei und Zeitgrenze. Beide Schalter sind anfangs aus. Die Vorschau zeigt ausgelassene Varianten und die Wirkung im Register. Es entstehen keine neuen nativen Clientdateien.

## Fehler- und Grenzfälle

Ungültiges UTF-8 im Text, falsche Signatur, Verlinkung, fehlendes Skript, doppelte ID, Pfadwechsel und ungültige Ereignisse sperren. Ein bisheriges Ereignis ohne Zuordnung bleibt gesperrt. Ohne unterstützten Client gibt es keine Freigabe. Einrichtung ist zuerst erforderlich und kann bei aktiver Anzeige nicht abgeschaltet werden. Je Client darf nur eine Anzeige aktiv sein. Die alten Register ohne Anzeigegruppe bleiben gültig.

## Bestand und Rückfallweg

Bei Absage und Konflikt bleiben die Ziele erhalten. Lokale Änderungen einer Schrift sperren Update und Entfernung. Ein geändertes Modul verliert seine Freigaben. Rücknahme des letzten Vorgangs stellt die früheren Bytes und Freigaben wieder her. Kern, andere Module, Profil, fremde Dateien und Projekte bleiben intakt.

## Tests

`tests/test_module_additions.py` mit `test_req_18_font`, `test_req_18_text`, `test_req_18_switches`, `test_req_18_unsupported`, `test_req_18_setup` und `test_req_18_invalid` über die öffentlichen Befehle im isolierten Profil.
