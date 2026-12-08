# ConvoyPulse Beta 0.4 Open Beta

ConvoyPulse ist ein inoffizielles Community-Tool und steht in keiner Verbindung
zu TruckersMP oder SCS Software.

## Neu in Beta 0.4

- Die Overlay-Fahrerliste ist scrollbar.
- Das Fenster kann in den Einstellungen aus dem Vordergrund-Modus genommen werden.
- Der Discord-Support-Link ist direkt im Overlay erreichbar.
- Die Stadtzuordnung und die Datenschutzhinweise wurden aktualisiert.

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

Bitte stelle `ConvoyPulse.exe` und diese `README.md` gemeinsam bereit, damit
Open-Beta-Tester Datenschutz- und Testhinweise nachlesen können. Die Quelldatei
und `requirements.txt` werden zum Starten nicht benötigt.

## Datenschutz

- ConvoyPulse fragt Live-Positionsdaten bei ETS2Map ab und TruckersMP-Profile
  anhand von TruckersMP-IDs. Dabei können die Dienste technische
  Verbindungsdaten wie deine IP-Adresse erhalten.
- Deine TruckersMP-ID und dein TMP-Name, VTC-Daten, Einstellungen, Freundes-
  und Sperrliste sowie der Pfad eines gewählten Hintergrundbildes werden lokal
  unter `%APPDATA%\ConvoyPulse\settings.json` gespeichert. ConvoyPulse lädt
  diese Datei nicht zum Projektbetreiber hoch.
- Teile die `settings.json` nicht. Sie kann persönliche Daten enthalten.
  Entferne IDs und Namen auch aus Screenshots, bevor du sie weitergibst.
- Der Windows-Autostart ist standardmäßig ausgeschaltet und kann in den
  Einstellungen aktiviert werden.

## Open-Beta-Tests und Feedback

Diese Beta-Version wurde nicht auf allen Windows-PCs getestet. Besonders
hilfreich sind Rückmeldungen zu Public-, Freunde- und Speditionsmodus,
gespeicherten Einstellungen, der scrollbaren Fahrerliste und dem
Vordergrund-Schalter.

Fehler bitte über den [ConvoyPulse-Support-Discord](https://discord.gg/maymfd4en)
melden. Gib die App-Version, die Schritte zum Reproduzieren und die erwartete
Anzeige an. Teile keine `settings.json` und keine Screenshots mit persönlichen
IDs oder Namen.
