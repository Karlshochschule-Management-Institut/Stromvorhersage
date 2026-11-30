# Stromvorhersage

Projekt zur stündlichen Stromvorhersage eines Tages mit Machine Learning.

- Steckbrief: [docs/team-steckbrief.md](./docs/team-steckbrief.md)
- Architektur: [docs/architektur.md](./docs/architektur.md)
- Version: stromvorhersage:0.1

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
- Internet für den Download der DatJa dieen

## Reproduzieren

> Alle Befehle aus dem Wurzelverzeichnis des Projects 

### Build Image

Es wird das Docker-Image `stromvorhersage:0.1` mit [src/code.Dockerfile](./src/code.Dockerfile) erstellt
```bash
docker build -t stromvorhersage:0.1 -f ./src/code.Dockerfile ./src
```

### Start Modell Training im Container

Startet das Model-Training in `stromvorhersage:0.1`. Die Modelle werden in [/Models](./models/) gespeichert. 

```bash
docker run --rm --mount "type=bind,src=./models,target=/work/models" stromvorhersage:0.1
```

#### Start unter Linux 
```bash
docker run --rm --user "$(id -u)" -e HOME=/tmp --mount "type=bind,src=./models,target=/work/models" stromvorhersage:0.1
```

> Nur Linux: Kommt beim Schreiben in models `Permission denied`, läuft der Container als Benutzer mit der Nummer 1000 und eurer Benutzer hat eine andere (`id -u`). Dann vor dem Image-Namen `--user "$(id -u)" -e HOME=/tmp` ergänzen.

## Erwartetes Ergebnis

| Kennzahl | Wert | Erlaubte Abweichung |
| --- | --- | --- |
| MAPE (x64) | 2,56% | ± 0,5% (Schätzwerte) |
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
| `docs`            | Dokumentation |
| `docs/adr`        | Architectur Decision Records |
| `src`             | Quellcode |
| `src/code`        | Python Code |
| `src/notebooks`   | Jupyter Notebooks |
| `models`          | Erstelle Modelle (werden von git ignoriert) |

| Datei | Aufgabe |
| --- | --- |
| [`src/code/pipeline.py`](./src/code/pipeline.py) | Python Programm zum Ertellen des Models |
| [`src/notebooks/electricity-prediction_notebook.py`](./src/notebooks/electricity-prediction_notebook.ipynb) | Jupyter Notebook des ersten Experiments für das Model |
| [`src/requirements.txt`](./src/requirements.txt) | python Paket Abhänigkeiten |
| [`src/code.Dockerfile`](./src/code.Dockerfile) | Dockerfile für den python code |
| [`src/notebooks.Dockerfile`](./src/notebooks.Dockerfile) | Dockerfile für das python Notebook |

## Grenzen und bekannte Abweichungen

- Trainingsdaten sind nur 2 Jahre (2024-10-01 - 2026-11-01), das könnte zu ungenauen Ergebnissen führen
- Es gibt noch Probleme mit der Zeitumrechnung, es könnte sein, dass auch einem PC mit nicht Deutscher-Zeit (CEST) andere Daten abgerufen werden
- die Abgerufen Daten sind nicht gleich der Einstellungen, durch Zeitumrechnungsfehler

## Team
von: Amir & Alex (Gruppe 2)
