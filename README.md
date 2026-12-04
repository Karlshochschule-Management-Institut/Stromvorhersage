# Stromvorhersage

Projekt zur stündlichen Stromvorhersage eines Tages mit Machine Learning.

- Steckbrief: [docs/team-steckbrief.md](./docs/team-steckbrief.md)
- Architektur: [docs/architektur.md](./docs/architektur.md)
- Version: stromvorhersage:0.5

## Daten

### Stromdaten
- Quelle: [Stromverbrauch (Netzlast) je Stunde: Bundesnetzagentur](https://www.smard.de/)
- Lizenz oder Nutzungsbedingungen: [Lizenz CC BY 4.0](https://www.smard.de/home/datennutzung)
- Zeitraum: 
  - 2024-10-01 - 2026-11-01 (Einstellung)
  - 2024-09-29 22:00:00+00:00 bis 2026-11-01 22:00:00+00:00 (Abgerufen)
- Umfang: 18313 Stunden
- Prüfsumme: 39ec9ec9 (ersten 8 Zeichen von sha256-strom)

### Wetterdaten
- Quelle: [Lufttemperatur je Stunde: Deutscher Wetterdienst, abgerufen über die Bright-Sky-API](https://brightsky.dev/)
- Lizenz oder Nutzungsbedingungen: [Lizenz CC BY 4.0](https://www.dwd.de/DE/service/rechtliche_hinweise/rechtliche_hinweise.html;jsessionid=B1DFDD9062C2211AEAD6C231BD8DE827.live21062?nn=16102&lsbId=625220)
- Zeitraum: 
  - 2024-10-01 - 2026-11-01 (Einstellung)
  - 2024-09-29 22:00:00+00:00 bis 2026-11-01 22:00:00+00:00 (Abgerufen)
- Umfang: 18313 Stunden
- Prüfsumme: e2ed7b08 (ersten 8 Zeichen von sha256-temperatur)

## Voraussetzungen

- Docker (Docker Desktop, unter Linux auch die Docker Engine)
- Internet für den Download der Daten
- MLflow muss unter [http://localhost:5050](http://localhost:5050) erreichbar sein

## Reproduzieren

> Alle Befehle aus dem Wurzelverzeichnis des Projects 

### Build Image

Es wird das Docker-Image `stromvorhersage:0.5` mit [Dockerfile](./Dockerfile) erstellt
```bash
docker build -t stromvorhersage:0.5 .
```

### Start Modell Training im Container

Startet das Model-Training in `stromvorhersage:0.5`. Die Modelle werden in [/Models](./models/) gespeichert. 

#### Start mit MLflow
```bash
docker run --rm --add-host=host.docker.internal:host-gateway -e MLFLOW_TRACKING_URI=http://host.docker.internal:5050 -e AUTOR=__ANGEBEN__ -e ZWECK=einzellauf -e LEARNING_RATE=0.1 -e MAX_ITER=100 -e LEARNING_RATE=0.1 --mount "type=bind,src=./,target=/work/" stromvorhersage:0.5
```

##### Umbebungsvariablen
Umgebungsvaraiblen werden `docker run` mit `-e <Name>=<Wert>` übergeben

| Name | Bedeutung | Typ | Standardwert |
| --- | --- | --- | --- |
| AUTOR | Kürzel des Autors des Trainingslaufes | string | unbekannt |
| ZWECK | Zweck des Trainingslaufes | string | einzellauf |
| LEARNING_RATE | "Learning rate" oder "shrinkage" - Multiplikator für Blattwerte (1 kein "shrinkage" | float | 0.1 |
| MAX_ITER | Maximale Iterationen des "boosting process" - Maximale Anzahl der Bäume | int | 100 |

#### Start unter Linux mit MLflow
```bash
docker run --user "$(id -u)" -e HOME=/tmp --rm --add-host=host.docker.internal:host-gateway -e MLFLOW_TRACKING_URI=http://host.docker.internal:5050 -e AUTOR=__ANGEBEN__ -e ZWECK=einzellauf -e LEARNING_RATE=0.1 -e MAX_ITER=100 -e LEARNING_RATE=0.1 --mount "type=bind,src=./,target=/work/" stromvorhersage:0.3
```

> Nur Linux: Kommt beim Schreiben in models `Permission denied`, läuft der Container als Benutzer mit der Nummer 1000 und eurer Benutzer hat eine andere (`id -u`). Dann vor dem Image-Namen `--user "$(id -u)" -e HOME=/tmp` ergänzen.

## Erwartetes Ergebnis

| Kennzahl | Wert | Erlaubte Abweichung |
| --- | --- | --- |
| MAPE (x64) | 0.0256 - 2,56% | ± 0,5% (Schätzwerte) |
| RMSE (x64) | 1,757 MWh | ± 0,35 MWh (Schätzwerte) | 
| <einfache Prognose> | <Wert> | <zum Beispiel ± 0,2 Prozentpunkte> |

Die Zahlen können Abweichen, wenn:
- ein anderer Prozessor verwendet wird
- andere Daten abgerufen werden

Fertiges Model: `/models/modell.pkl`
  - Model-Metadaten: `/models/modell.json`

## Aufbau

| Ordner            | Beschreibung |
| ---               | --- |
| `/`               | Wurzelverzeichnis mit Quellcode |
| `/docs`           | Dokumentation |
| `/docs/adr`       | Architectur Decision Records |
| `/models`         | Erstelle Modelle (werden von git ignoriert) |
| `/notebooks`      | Jupyter Notebooks |

| Datei | Aufgabe |
| --- | --- |
| [`/pipeline.py`](./pipeline.py) | Python Programm zum Ertellen des Models |
| [`/requirements.txt`](./requirements.txt) | python Paket Abhänigkeiten |
| [`/Dockerfile`](./Dockerfile) | Dockerfile für den python code |

## Grenzen und bekannte Abweichungen

- Trainingsdaten sind nur 2 Jahre (2024-10-01 - 2026-11-01), das könnte zu ungenauen Ergebnissen führen
- Es gibt noch Probleme mit der Zeitumrechnung, es könnte sein, dass auch einem PC mit nicht Deutscher-Zeit (CEST) andere Daten abgerufen werden
- die Abgerufen Daten sind nicht gleich der Einstellungen, durch Zeitumrechnungsfehler

## Team
von: Jean-Philippe, Amir & Alex (Gruppe 2)
