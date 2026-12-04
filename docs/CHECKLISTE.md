# Prinzipien-Checkliste für unser Team-Projekt

- Name: Alexander Pohl 
- Team: Gruppe2
- Projekt: Stromvorhersage
- Stand: 27.11.2026
- **!Fehlerhaft!**

Jede Person füllt die Checkliste einzeln aus, für das Projekt ihres Teams.

Für jede Frage: Stand (ja, teilweise, nein), ein Beleg (Datei, Befehl oder Stelle im Code) und der nächste Schritt. Die Kurstage in der letzten Spalte sagen, wann das passende Werkzeug drankommt.

## Versionierung

| Nr. | Frage | Stand | Beleg | Nächster Schritt | Kurstag |
| --- | --- | --- | --- | --- | --- |
| 1 | Hat der Code eine Version, sodass wir sagen können, welcher Stand ein Modell erzeugt hat? | Nein | es gibt nur Dateien | Git-Repository einrichten | Git: Tag 11 |
| 2 | Ist der Datenstand eindeutig festgehalten: Zeitraum, Abfrage, Prüfsumme? | Ja | es gibt die Datei `/models/modell.json` mit allen relevanten Metadaten | die Modelle Versionieren | DVC: Tag 9 und 10 |
| 3 | Stehen alle Paketversionen fest, auch indirekte wie numpy? | Teilweise | in `requirements.txt` sind die direkten Abhänigkeiten hinterlegt, aber nicht die indirekten | indirekte Abhänigkeiten hinterlegen | Tag 12 |
| 4 | Können wir zu jedem gespeicherten Modell sagen, mit welchen Daten, welchem Code und welchen Einstellungen es entstand? | Ja | aus `/models/modell.json` geht hervor welche Einstellungen für das Training verwendet wurden | die Einstellungen Versionieren | MLflow: Tag 6 bis 8 |

## Trennung von Experiment, Pipeline und Deployment

| Nr. | Frage | Stand | Beleg | Nächster Schritt | Kurstag |
| --- | --- | --- | --- | --- | --- |
| 5 | Ist der Code, der regelmäßig läuft, getrennt vom Notebook zum Ausprobieren? | Ja | Code ist unter `/src/code/` und das Notebook unter `/src/notebooks`. Es gibt für jeden Use-Case ein dockerfile und Dokumentation | - | heute |
| 6 | Nutzt die Vorhersage denselben Code für die Merkmale wie das Training? | Nein | es gibt noch keine Vorhersage | Vorhersage implementieren | Tag 21 und 22 |
| 7 | Stehen alle Einstellungen an einer Stelle statt verstreut im Code? | Ja | am Anfang von `/src/code/pipeline.py` sind alle wichtigen EINSTELLUNGEN hinterlegt | Einstellungen von außen Anpassbar machen | heute |

## Automatisierung

| Nr. | Frage | Stand | Beleg | Nächster Schritt | Kurstag |
| --- | --- | --- | --- | --- | --- |
| 8 | Läuft die ganze Pipeline mit einem Befehl, ohne Klicks und ohne Zellen einzeln auszuführen? | Teilweise | Docker-Image starten oder `pipeline.py` ausführen baut das Model, es muss aber händisch gestartet werden und die Dateien müssen händisch weiter verarbeitet werden | Ausführung und Weiterverarbeitung automatisieren | heute |
| 9 | Kommt die Pipeline ohne Handgriffe aus, also ohne Dateien von Hand zu kopieren, umzubenennen oder zu verschicken? Als Beleg die Handgriffe nennen, die es noch gibt. | Nein | siehe darüber | siehe darüber | CI: Tag 13 und 14 |
| 10 | Bricht die Pipeline mit einer klaren Meldung ab, wenn Daten fehlen oder eine Schnittstelle nicht antwortet? | Nein | Es gibt keine Fehlerbehandlung, bei Fehlern werden die unverständlichen python-Error gemeldet, es gibt kein Logging zum nachvollziehen | Error-Handling und Logging | Tag 24 |

## Dokumentation und Wiederholbarkeit

| Nr. | Frage | Stand | Beleg | Nächster Schritt | Kurstag |
| --- | --- | --- | --- | --- | --- |
| 11 | Hat ein anderes Team unser Ergebnis nur mit der README nachgebaut? Wie weit lag es daneben? (Falls noch unbekannt: eintragen, was ihr selbst beim Nachbau des anderen Projekts erlebt habt) | | | | heute |
| 12 | Beschreibt die README erwartetes Ergebnis, Datenquelle mit Lizenz und die Grenzen des Modells? | | | | heute |

## Die größte Lücke aus meiner Sicht

Die größte Lücke aus meiner Sicht ist gerade das es keine Versionierung der Modelle, des Codes oder Daten ist. Der Code wird händisch übermittelt und getauscht, die Daten immer wieder neu heruntergeladen und die Modelle immer wieder neu erstellt. 
Dadurch kann es leicht dazu kommen, das niemand mehr weis wie ein Model erstellt wurde oder ob der Code gerade überhaupt der aktuelle ist. 
Wir lösen das mit Versioning/Tracking Tag 9-11 Code/Data Versioning und Tag 6-7 MlFlow/Experiment Tracking und der Model Registry an Tag 8.