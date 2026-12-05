# ConvoyPulse Beta 0.3

ConvoyPulse ist ein inoffizielles Community-Tool und steht in keiner Verbindung
zu TruckersMP oder SCS Software.

## Starten

1. `ConvoyPulse.exe` in einen Ordner auf deinem Windows-PC legen.
2. Die EXE per Doppelklick starten.
3. Beim ersten Start den Datenschutzhinweis lesen und bestätigen. Anschließend
   kannst du deine TruckersMP-ID eingeben und das Programm einrichten.

Die EXE ist als einzelne Datei erstellt. Python und eine separate Installation
der Programm-Abhängigkeiten sind nicht erforderlich. Benötigt werden Windows
10 oder 11 (64-Bit), Schreibzugriff auf `%APPDATA%` und eine Internetverbindung
für die Live-Daten.

## Weitergeben

Zum Teilen genügt die Datei `ConvoyPulse.exe`. Die Quelldatei und
`requirements.txt` werden zum Starten nicht benötigt.

## Datenschutz

- ConvoyPulse ruft Live-Daten von ETS2Map ab und fragt TruckersMP-Profile anhand
  der TruckersMP-IDs ab. Diese Dienste erhalten dabei technische
  Verbindungsdaten, zum Beispiel deine IP-Adresse.
- Einstellungen, TruckersMP-IDs und Namen, Freundes- und Sperrlisten sowie der
  Pfad eines gewählten Hintergrundbildes werden lokal unter
  `%APPDATA%\ConvoyPulse\settings.json` gespeichert. Diese Datei kann
  persönliche Daten enthalten und sollte nicht mitgeteilt werden.
- Der Windows-Autostart ist standardmäßig ausgeschaltet und kann in den
  Einstellungen aktiviert werden.

## Beta-Hinweis

Dies ist Beta-Software und wurde nicht auf allen Windows-PCs getestet. Wenn du
einen Fehler meldest, beschreibe bitte die Schritte, mit denen er auftritt.
Füge keine `settings.json` und keine Screenshots mit persönlichen IDs oder
Namen bei.
