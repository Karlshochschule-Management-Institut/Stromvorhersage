# MLflow-Konvention Team 2 - Strombedarf

Stand: 1.12.2026 | Beschlossen von: JA, AM, AP

Diese Regeln gelten für jeden Lauf, den jemand aus unserem Team nach MLflow schreibt.

Wir wollen möglichst alle Bezeichnungen der Läufe auf Deutsch machen, außer die Code-Eigenschaften und Fachbegriffe. 

## Experimente

| Regel | Unser Beschluss | Beispiel |
| --- | --- | --- |
| Name des Experiments | Der Name ist unser Team-Name `team-strombedarf-<Thema>` | `team-strombedarf-erstesModel` |
| Wann ein neues Experiment? | für das selbe Thema wird ein neuer Lauf im Experiment gestartet und kein neues Experiment erstellt, neue Eigenschaften in den Daten, Qualität der Vorhersage wird schlechter und das Trainieren mit neuen Daten hilft nicht | neue Fragestellung, nicht neue Einstellung |

## Läufe

| Regel | Unser Beschluss | Beispiel |
| --- | --- | --- |
| Aufbau des Laufnamens | `{THEMA}: {zweck} - {daten_von} - {daten_bis} ({datum_lauf})` | `erstesModel: einzellauf 2025-10 - 2026-11 (01.12.2026)` |
| Name der Kindläufe bei einer Suche | betrachteteten Hyperparameter getrennt mit `,` | `learning_rate=0.1, max_iter=300` |
| Welche Pflicht-Tags tragen Kindläufe? | `team` und `zweck` | `team` und `zweck`, der Rest steht im Elternlauf |

## Pflicht-Tags

| Tag | Bedeutung | Beispiel |
| --- | --- | --- |
| `team` | Teamname | `strombedarf` |
| `autor` | Kürzel der Person, die den Lauf startet. Im Container steht in `mlflow.user` sonst nur `root` oder `kurs` | JA, AM, AP |
| `zweck` | kurzes Stichwort zum Lauf | `einzellauf`, `suche`, `test` |
| `code` | Version aus `__version__` | `0.3.0` |
| `daten_temperatur_sha256` | gesamte Prüfsumme der Temperatur Daten | 1512a953bed564ac68dcb622827424dfb4f68ad93c2a4572e50ef6ab0b09c1ad |
| `daten_strom_sha256` | gesamte Prüfsumme der Strom Daten | 1512a953bed564ac68dcb622827424dfb4f68ad93c2a4572e50ef6ab0b09c1ad |

## Kennzahlen

| Regel | Unser Beschluss | Beispiel |
| --- | --- | --- |
| Einheit im Namen | Einheitenkürel am Ende | `modell_rmse_mwh` |
| Einheit im Namen | keine Einheit bei Prozent | `modell_mape` |
| Vorsilbe für Validierung | `val_`| `val_modell_mape` |
| Woran wir den besten Lauf erkennen | an dem besten MAPE | kleinster `val_modell_mape`, der Test nur für die gewählte Kombination |

## Autologging

| Frage | Unser Beschluss |
| --- | --- |
| Autologging an oder aus? | An, ohne Model |
| Was loggen wir trotzdem selbst? | Model, Validierung, Code-Version, Strom-/Temperatur-Daten-Versionen & Prüfsumme, Daten-Zeitraum, Testwochen, Modelgröße |
| Modell durch Autologging oder selbst? | selbst |

## Aufräumen

| Frage | Unser Beschluss |
| --- | --- |
| Wer darf Läufe löschen? | Grundsätzlich keine Löschung nur nach Teamabsprache und nur der Autor des Laufes |
| Was passiert mit abgebrochenen Läufen (Failed)? | nach der Fehleranalyse und nur nach Teamabsprache und nur der Autor des Laufes |
