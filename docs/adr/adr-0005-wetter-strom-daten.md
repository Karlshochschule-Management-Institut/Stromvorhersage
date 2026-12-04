# ADR-0005: Wetter und Strom Daten Abruf und Speicherung

- **Status:** Angenommen 
- **Datum:** 26.11.2026
- **Beteiligte:** Amir & Alex

## Kontext

Abruf der Wetter und Stromdaten vor dem Trainingslauf. 

Welches Problem lösen wir? Welche Rahmenbedingungen gelten (Nutzer, Datenmenge, Latenz, Budget, Datenschutz)?

## Entscheidung

Wir entscheiden uns für die Daten einzeln abzurufen und zu verarbeiten und dann zusammen zu Speichern, es werden nur die notwendigen Trainingsdaten gespeichert, weil wir damit immer sicherstellen können das die Daten vorhanden sind und die notwendige Qualität für unser Training haben.

Ablauf:
 1. Daten Abrufen   
    1. Stromdaten
    2. Wetterdaten
 2. einzeln Aufbereiten und Filtern
 3. Validieren
 3. Zusammenführen in einen Datenformat
 4. In einen Datenspeicher speichern


## Betrachtete Alternativen

| Option | Vorteile | Nachteile |
| --- | --- | --- |
| A: komplette Daten herunterladen und Speichern und erst bei dem Training filtern | einfaches Anpassen der Daten in Trainings | mehr Validerung von Daten die wir nie benötigen (YAGNI)|


## Konsequenzen

Die Daten sind immer auf hoher Qualiät und vorhanden.
Nachträgliches Ändern des Trainings und der Features benötigt einen neuen Datenabruf.

Was wird dadurch einfacher? Was wird schwieriger? Was müssen wir später erneut prüfen?
