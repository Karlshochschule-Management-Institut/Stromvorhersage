# Architekturentwurf: Gruppe2 

Stand: 25.11.2026, Version 0.1 (wird jede Woche aktualisiert)

## Überblick

Die vier Schichten von Tag 3: Daten, Training, Serving, Monitoring. Passen Sie das Diagramm an Ihren Use Case an. Es rendert in GitHub, GitLab und VS Code
(Erweiterung "Markdown Preview Mermaid Support"). Alternativ zeichnen Sie in draw.io oder Excalidraw
und legen das Bild hier ab.


- Daten Quelle: 
  - Stromdaten: Bundesnetzagentur (SMARD)
  - Wetterdaten: Deutscher Wetterdienst/Wetter von Bright
Sky
  - alle 24 Stunden abruf

Training: Monatliches Training
Monitoring: Werte sind am Ende des nächsten Tages vorhanden, Alarm ab einer Schwelle (noch zu bestimmen), mit Daten von Vorgestern


![Flowchart-Stromvorhersage](./Flowchart-Stromvorhersage.svg)

## Bausteine

| Baustein | Unser Werkzeug | Link | Kommt an Tag | Offene Fragen |
| --- | --- | --- | --- | --- |
| Code | python 3.14 | | |
| Datenquelle | python Skript + DVC | https://dvc.org/ | 21-24 |  |
| Aufnahme und Validierung | pandera | https://pandera.readthedocs.io/en/latest/ | 23, 24 |  |
| Feature Store | feast | feast.dev| 21, 22 |  |
| Trainingspipeline | Airflow, Kubeflow | | 15-20 |  |
| Experiment Tracking | MAPE ~~MLflow~~ | | 6-8 |  |
| Model Registry | champion ~~MLflow Model Registry~~ | | 7, 8 |  |
| CI/CD | GitHub Actions | | 13, 14 |  |
| Laufzeitumgebung | Docker, Kubernetes | | 4, 27-29 |  |
| Serving | Batch-Job | | 26 |  |
| Monitoring | Prometheus,Grafana , Evidently| | 33, 34 |  |
| Cloud-Platform | Azure | | | |

## Querschnittsthemen

| Thema | Unser Ansatz | Offene Fragen |
| --- | --- | --- |
| Versionierung von Code und Daten | 1 git Repo für Code und DVC | |
| Container und Infrastructure as Code | Docker, Kubernetes | |
| Security und Audit | | |

## Wichtige Entscheidungen

Jede wichtige Entscheidung bekommt einen ADR im Ordner `docs/adr/`. Liste:

- ADR-0001: [Vorhersage der Stromdaten für den aktuellen Tag als Batch](./adr/adr-0001-batch-job-6am.md)
- ADR-0002: [Monitoring der Vorhersage](./adr/adr-0002-monitoring.md)
- ADR-0003: [Monitoring Alarm bei Data Drift](./adr/adr-0003-monitoring-alarm-mensch.md)
- ADR-0004: [Monitoring Vorhersage Dauer](./adr/adr-0004-monitoring-vorhersage-dauer.md)
- ADR-0005: [Wetter und Strom Daten Abruf und Speicherung](./adr/adr-0005-wetter-strom-daten.md)
- ADR-0006: [Monatliches Training](./adr/adr-0006-Monatliches-Training.md)
