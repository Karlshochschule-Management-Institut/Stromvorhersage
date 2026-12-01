# Team-Pipeline: MLflow und Konvention (Gruppenarbeit Tag 7)

Sie arbeiten im Ordner `lab4/team` von Freitag. Dort liegen `Dockerfile`, `requirements.txt`, `pipeline.py` und `README.md`. MLflow läuft (Ordner `lab6/mlflow`, `docker compose up -d`). Eine Person teilt den Bildschirm, bei ihr laufen die Befehle.

Zeitplan: 13:00 Konvention, 13:15 MLflow einbauen, 14:00 Autologging und Pflicht-Tags, 14:15 zweiter Lauf und Vergleich. Die Suche in Schritt 5 ist ein Zusatz für Teams, die früher fertig sind. Ein Plenum gibt es nicht.

## 1. Konvention festlegen (15 Minuten)

Füllen Sie `KONVENTION.md` aus diesem Ordner gemeinsam aus und legen Sie die Datei neben `pipeline.py`. Entscheiden Sie mindestens:

- Name des Experiments
- Aufbau der Laufnamen
- Pflicht-Tags, die jeder Lauf hat
- Namen der Kennzahlen, mit Einheit im Namen

## 2. MLflow einbauen (45 Minuten)

Folgen Sie `lab6/team/ANLEITUNG.md` aus dem Material von Tag 6, Schritte 1 bis 3: MLflow in `requirements.txt` und `Dockerfile`, neu bauen als `team-dev:0.2`, dann `pipeline.py` ergänzen und einmal laufen lassen. Den Experimentnamen nehmen Sie gleich aus Ihrer Konvention. Am Ende steht in MLflow ein Lauf mit Einstellungen, Kennzahlen, `metadaten.json` und dem Modell.

## 3. Autologging und Konvention im Code (15 Minuten)

In `pipeline.py` in `main` direkt unter `mlflow.set_experiment(EXPERIMENT)`:

```python
    mlflow.sklearn.autolog(log_models=False)
```

Dann den Lauf nach Ihrer Konvention benennen und die Pflicht-Tags setzen, zum Beispiel:

```python
    with mlflow.start_run(run_name=f"{datetime.now():%Y-%m-%d} einzellauf"):
        mlflow.set_tags({"team": "strombedarf", "autor": os.environ.get("AUTOR", "unbekannt"), "zweck": "einzellauf"})
        lauf()
```

`__version__` auf `"0.3.0"` setzen, speichern und laufen lassen. Neu bauen ist nicht nötig: `pipeline.py` kommt über den Mount in den Container, das Image `team-dev:0.2` aus Schritt 2 bleibt. Statt `kuerzel` Ihr Kürzel:

```
docker run --rm --add-host=host.docker.internal:host-gateway -e MLFLOW_TRACKING_URI=http://host.docker.internal:5050 -e AUTOR=kuerzel --mount "type=bind,src=.,target=/work" team-dev:0.2 python pipeline.py
```

**Achtung, nur GitHub-Issues:** `bewerten` trainiert einen `DummyClassifier` mit `fit`. Autologging loggt jedes `fit` in den aktiven Lauf, die Kennzahlen mit `training_` und der Tag `estimator_class` gehören dann zum Dummy statt zu Ihrem Modell. Ersetzen Sie das Raten durch die häufigste Klasse von Hand:

```python
    haeufigste = teile["y_train"].mode()[0]
    ...
        "raten_makro_f1": f1_score(y, [haeufigste] * len(y), average="macro", zero_division=0),
```

## 4. Zweiter Lauf und Vergleich (15 Minuten)

Ändern Sie genau eine Einstellung in `EINSTELLUNGEN`, zum Beispiel die Anzahl der Bäume, und starten Sie den Befehl aus Schritt 3 noch einmal. In MLflow beide Läufe anhaken und auf **Compare** klicken. Notieren Sie zwei, drei Sätze: Was haben Sie geändert, was hat es beim Fehler und bei der Dauer bewirkt? Bei GitHub-Issue-Triage zwischen zwei Läufen eine Minute warten.

## 5. Zusatz, wenn Zeit bleibt: Hyperparameter-Suche mit Nested Runs

Vorbild ist `lab7/taxi/fahrtdauer/suche.py` vom Vormittag. Die Schritte:

1. `trainieren(teile)` bekommt zusätzlich `**parameter` und setzt sie mit `modell.set_params(**parameter)`. Sie können eine oder zwei Einstellungen durchsuchen.
2. Eine Funktion `validierung(teile, daten)` teilt die Trainingsdaten in Training und Validierung. Den Testteil fassen Sie nicht an.
3. Ein `RASTER` mit einer oder zwei Einstellungen, eine Funktion `suche()` mit einem Kindlauf pro Kombination (`nested=True`), am Ende die beste Kombination auf allen Trainingsdaten und einmal auf dem Test.
4. In `main` mit `argparse` die Option `--suche`, die statt `lauf()` die Suche startet.

Vorschläge je Projekt:

| Projekt | Raster | Validierung | Kennzahl, besser ist |
| --- | --- | --- | --- |
| Strombedarf | `learning_rate` 0.05, 0.1, 0.2 und `max_iter` 100, 300 | die letzten 8 Wochen der Trainingsdaten, zeitlich, nicht zufällig | `modell_mape`, kleiner |
| GitHub-Issues | `logisticregression__C` 0.3, 1, 3, 10 | zufällig 20 % der Trainingsdaten mit `stratify` | `modell_makro_f1`, größer |
| Predictive Maintenance | `n_estimators` 50, 100, 200 und `max_depth` None, 10, 20 | die letzten 20 Triebwerke, nicht zufällige Zeilen | `modell_rmse_zyklen`, kleiner |

Ein Gerüst zum Ausfüllen, die Stellen mit `...` passen Sie an Ihr Projekt an:

```python
import argparse
import itertools

RASTER = {"...": [..., ...], "...": [..., ...]}
ZIEL = "..."  # Name der Kennzahl aus bewerten(), nach der die Suche wählt


def validierung(teile, daten):
    """Teilt die Trainingsdaten in Training und Validierung. Der Testteil bleibt unberührt."""
    ...
    return {"X_train": ..., "y_train": ..., "X_test": X_val, "y_test": y_val}


def suche():
    daten, datenstand = laden()
    mlflow.set_tags({"code": __version__, "daten_sha256": datenstand["sha256"]})
    teile = vorbereiten(daten)
    val = validierung(teile, daten)
    ergebnisse = []
    for werte in itertools.product(*RASTER.values()):
        parameter = dict(zip(RASTER, werte))
        name = ", ".join(f"{k}={v}" for k, v in parameter.items())
        with mlflow.start_run(run_name=name, nested=True):
            mlflow.set_tags({"team": "...", "zweck": "suche"})
            modell = trainieren(val, **parameter)
            kennzahlen = bewerten(modell, val)
            mlflow.log_metrics({"val_" + k: float(v) for k, v in kennzahlen.items()})
        ergebnisse.append((kennzahlen[ZIEL], parameter))
    bester_wert, beste = min(ergebnisse, key=lambda e: e[0])  # max(...), wenn größer besser ist
    modell = trainieren(teile, **beste)
    mlflow.log_metrics({k: float(v) for k, v in bewerten(modell, teile).items()})


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--suche", action="store_true")
    args = parser.parse_args()
    zweck = "suche" if args.suche else "einzellauf"
    mlflow.set_experiment(EXPERIMENT)
    mlflow.sklearn.autolog(log_models=False)
    with mlflow.start_run(run_name=f"{datetime.now():%Y-%m-%d} {zweck}"):
        mlflow.set_tags({"team": "...", "autor": os.environ.get("AUTOR", "unbekannt"), "zweck": zweck})
        if args.suche:
            suche()
        else:
            lauf()
```

Starten mit:

```
docker run --rm --add-host=host.docker.internal:host-gateway -e MLFLOW_TRACKING_URI=http://host.docker.internal:5050 -e AUTOR=kuerzel --mount "type=bind,src=.,target=/work" team-dev:0.2 python pipeline.py --suche
```

Die Musterlösungen liegen bei Ihrer Kursleitung und kommen nach der Gruppenarbeit in die Kursmaterialien.

## 6. Abgabe

Eine Person pro Team lädt bis 23:59 in ihre Selbstlernaufgabe hoch: `KONVENTION.md`, `pipeline.py`, einen Screenshot vom Vergleich und die zwei, drei Sätze. Wer die Suche gemacht hat, legt einen Screenshot der aufgeklappten Suche dazu.

## Wenn es hakt

| Meldung | Lösung |
| --- | --- |
| `Run with UUID ... is already active` | Beim Kindlauf fehlt `nested=True` |
| `Invalid parameter ... for estimator` | Der Name im `RASTER` passt nicht. In einer Pipeline heißt es `schritt__parameter`, etwa `logisticregression__C` |
| `Changing param values is not allowed` | Ein Parameter wurde im selben Lauf zweimal mit verschiedenem Wert geloggt. Parameter der Kombination nur im Kindlauf loggen |
| Kindläufe stehen nicht unter dem Elternlauf | Den Elternlauf in der Liste aufklappen. Stehen sie lose daneben, fehlt `nested=True` oder sie wurden außerhalb des `with` gestartet |
| Die Änderung wirkt nicht | Datei nicht gespeichert (Cmd+S, unter Windows und Linux Strg+S), oder der Befehl wurde nicht im Ordner `lab4/team` gestartet |
| `Failed to resolve 'host.docker.internal'` | Im Befehl fehlt `--add-host=host.docker.internal:host-gateway`. Ohne diese Angabe kennt ein Container unter Linux den Namen nicht |
| GitHub-Issues: `403` oder `rate limit` | Die GitHub-Suche erlaubt ohne Token 10 Anfragen pro Minute, ein Lauf braucht 6. Zwischen zwei Läufen eine Minute warten |
