# ConvoyPulse – Closed Beta

ConvoyPulse ist ein inoffizielles Community-Tool und steht nicht in Verbindung
mit TruckersMP oder SCS Software.

## Voraussetzungen

- Windows 10 oder 11
- Python 3 für Windows mit Tcl/Tk (im Python-Installer die Tcl/Tk-Option aktiviert lassen)
- Schreibzugriff auf `%APPDATA%`

## Installation und Start

1. Python von [python.org](https://www.python.org/downloads/windows/) installieren.
   Beim Setup die Option **Add Python to PATH** aktivieren.
2. `ConvoyPulse_Beta_0.2 (2).py`, `requirements.txt` und diese Anleitung in denselben Ordner legen.
3. PowerShell in diesem Ordner öffnen und Abhängigkeiten installieren:

   ```powershell
   py -m pip install -r requirements.txt
   ```

4. Programm starten:

   ```powershell
   py ".\ConvoyPulse_Beta_0.2 (2).py"
   ```

Python mit Tkinter lässt sich vorab mit `py -m tkinter` prüfen. Pillow ist
optional und wird nur für eigene Hintergrundbilder benötigt:

```powershell
py -m pip install Pillow
```

## Datenschutz und Beta-Hinweise

- Beim ersten Start zeigt das Programm einen Datenschutzhinweis. Live-Daten
  werden von ETS2Map abgerufen; TruckersMP-Profile werden anhand ihrer TMP-ID
  abgefragt. Die Dienste erhalten technische Verbindungsdaten wie die IP-Adresse.
- Einstellungen, TMP-IDs und Namen, Freundes- und Sperrlisten sowie der Pfad
  eines gewählten Hintergrundbildes werden lokal unter
  `%APPDATA%\ConvoyPulse\settings.json` gespeichert. Diese Datei nicht an andere
  Tester senden.
- Windows-Autostart ist standardmäßig ausgeschaltet und kann in den Einstellungen
  eingeschaltet werden.
- Dies ist Beta-Software. Es wurde nicht auf allen Windows-/Python-Konfigurationen
  getestet. Bitte Fehler mit Beschreibung der Schritte melden und keine
  `settings.json` oder Screenshots mit persönlichen IDs/Namen anhängen.
