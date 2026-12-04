"""Pipeline für unser Team-Projekt: Stromvorhersage

Aufruf im Team-Image von Tag 4 (im Ordner mit dieser Datei):
docker run --rm --mount "type=bind,src=.,target=/work" team-dev:0.1 python pipeline.py

Ausfüllen: EINSTELLUNGEN und die vier Funktionen laden, vorbereiten, trainieren, bewerten.
Den Code dafür finden Sie in Ihrem Startnotebook. speichern und main bleiben, wie sie sind.
"""
import hashlib
import json
import os
import pickle
import platform
from datetime import datetime, timezone
import yaml
import argparse


import numpy as np
import pandas as pd
import sklearn

import requests
from sklearn.ensemble import HistGradientBoostingRegressor
from sklearn.metrics import mean_absolute_percentage_error, root_mean_squared_error

import mlflow
import mlflow.sklearn
from mlflow import MlflowClient

__version__ = "0.6.0"
THEMA = "erstesModel" 
EXPERIMENT = "team-strombedarf-"+THEMA
MODEL = "strombedarf-last"   
TEAM = "strombedarf"
# Alle Einstellungen an einer Stelle. Den Datenzeitraum fest eintragen,
# nicht „die letzten 104 Wochen“: Sonst rechnet morgen jemand mit anderen Daten.
EINSTELLUNGEN = {
    # Format YYYY-MM-DD
    "daten_von": "2024-10-01", #"2024-10-01",
    "daten_bis": "2026-11-01",
    "TEST_WOCHEN": 8,       # die letzten Wochen sind Testdaten

    #Model Einstellungen
    "seed": 42,
    "max_depth": 8,
    "learning_rate": float(os.environ.get("LEARNING_RATE", 0.1)),
    "max_iter": int(os.environ.get("MAX_ITER", 100))
}


def pruefsumme(df):
    """Prüfsumme einer Tabelle. Gleiche Daten ergeben immer dieselbe Zeichenkette."""
    werte = pd.util.hash_pandas_object(df, index=True).values
    return hashlib.sha256(werte.tobytes()).hexdigest()


def laden():
    """Lädt die Rohdaten für den Zeitraum aus EINSTELLUNGEN.

    Gibt zwei Dinge zurück: die Daten und den Datenstand, zum Beispiel
    {"quelle": "...", "von": "...", "bis": "...", "zeilen": 123, "sha256": pruefsumme(df)}.
    """

    # Netzlast von SMARD laden
    # Die Zeitpunkte berechnet werden
    # Abruf der Zeitstempel für die Wochen-Pakete
    BASIS = "https://www.smard.de/app/chart_data/410/DE"
    pakete = requests.get(f"{BASIS}/index_hour.json", timeout=30).json()["timestamps"]

    # Zeitzone tz="Europe/Berlin" mit automatischer Sommer/Winterzeit
    start_timestamp_ms = int(pd.Timestamp(EINSTELLUNGEN["daten_von"], tz="UTC").timestamp() * 1000)
    ende_timestamp_ms  = int(pd.Timestamp(EINSTELLUNGEN["daten_bis"], tz="UTC").timestamp() * 1000)
    woche_ms = 7 * 24 * 60 * 60 * 1000

    auswahl = [ts for ts in pakete if ts > start_timestamp_ms - woche_ms and ts < ende_timestamp_ms]

    teile = []
    for ts in auswahl:
        serie = requests.get(f"{BASIS}/410_DE_hour_{ts}.json", timeout=30).json()["series"]
        teile.append(pd.DataFrame(serie, columns=["zeit", "last_mwh"]))

    last = pd.concat(teile)
    last["zeit"] = pd.to_datetime(last["zeit"], unit="ms", utc=True)
    last = last.dropna().drop_duplicates("zeit").set_index("zeit").sort_index()
    print(len(last), "Stunden von", last.index.min(), "bis", last.index.max())

    # Temperatur vom Deutsch Wetterdienst  über Bright-Sky-API laden
    von = last.index.min().strftime("%Y-%m-%d")
    bis = (last.index.max() + pd.DateOffset(days=1)).strftime("%Y-%m-%d")
    grenzen = [d.strftime("%Y-%m-%d") for d in pd.date_range(von, bis, freq="180D") if d < pd.Timestamp(bis)] + [bis]

    STAEDTE = {           # Temperatur: Mittel aus fünf Städten
        "Hamburg": (53.55, 9.99),
        "Berlin": (52.52, 13.40),
        "Köln": (50.94, 6.96),
        "Frankfurt": (50.11, 8.68),
        "München": (48.14, 11.58),
    }

    temps = []
    for stadt, (lat, lon) in STAEDTE.items():
        stuecke = []
        for anfang, ende in zip(grenzen[:-1], grenzen[1:]):
            antwort = requests.get(
                "https://api.brightsky.dev/weather",
                params={"lat": lat, "lon": lon, "date": anfang, "last_date": ende},
                timeout=120,
            )
            antwort.raise_for_status()
            stuecke.append(pd.DataFrame(antwort.json()["weather"])[["timestamp", "temperature"]])
        t = pd.concat(stuecke)
        t["zeit"] = pd.to_datetime(t["timestamp"], utc=True)
        temps.append(t.drop_duplicates("zeit").set_index("zeit")["temperature"].rename(stadt))

    temperatur = pd.concat(temps, axis=1).mean(axis=1).rename("temperatur")
    print(len(temperatur), "Stunden Temperatur")

    # return muss noch gefüllt werden
    daten =     {
        "strom_last": last, # Stromdaten
        "temperatur": temperatur # Temperatur
    }
    datenstand = {
        "quelle": "SMARD & BRIGHT SKY - 0.1", 
        "von": EINSTELLUNGEN["daten_von"], 
        "bis": EINSTELLUNGEN["daten_bis"], 
        "zeilen": len(last), 
        "sha256-strom": pruefsumme(last),
        "sha256-temperatur": pruefsumme(temperatur)
    }
    return daten, datenstand



def vorbereiten(daten):
    """Macht aus den Rohdaten Merkmale und Zielwert und teilt in Training und Test.

    Gibt ein Dictionary zurück: {"X_train": ..., "X_test": ..., "y_train": ..., "y_test": ...}
    """
    df = daten["strom_last"].join(daten["temperatur"], how="inner")
    lokal = df.index.tz_convert("Europe/Berlin")
    df["stunde"] = lokal.hour
    df["wochentag"] = lokal.dayofweek
    df["monat"] = lokal.month
    df["last_vor_2_tagen"] = df["last_mwh"].shift(48)
    df["last_vor_1_woche"] = df["last_mwh"].shift(168)
    df = df.dropna()

    features = ["stunde", "wochentag", "monat", "temperatur", "last_vor_2_tagen", "last_vor_1_woche"]

    grenze = df.index.max() - pd.DateOffset(weeks=EINSTELLUNGEN["TEST_WOCHEN"])
    train, test = df[df.index <= grenze], df[df.index > grenze]
    print("Training:", len(train), "Stunden | Test:", len(test), "Stunden ab", grenze)


    return {
        "X_train": train[features], 
        "X_test": test[features], 
        "y_train": train["last_mwh"],
        "y_test": test["last_mwh"]
        }


def trainieren(teile):
    """Trainiert das Model auf teile["X_train"] und teile["y_train"] und gibt es zurück."""
    # Aus dem Startnotebook: Model bauen und fit. random_state=EINSTELLUNGEN["seed"].

    model = HistGradientBoostingRegressor(
        random_state=EINSTELLUNGEN["seed"] , 
        max_depth=EINSTELLUNGEN["max_depth"],
        learning_rate=EINSTELLUNGEN["learning_rate"],
        max_iter = EINSTELLUNGEN["max_iter"],
    )
    model.fit(teile["X_train"], teile["y_train"])
    return model


def bewerten(model, teile):
    """Bewertet Model und einfache Prognose auf den Testdaten.

    Gibt ein Dictionary mit Kennzahlen zurück, zum Beispiel {"model_mape": 0.027, "naiv_mape": 0.038}.
    """
    
    pred = model.predict(teile["X_test"])

    naiv = teile["X_test"]["last_vor_1_woche"]  # naive Prognose: wie vor einer Woche zur selben Stunde

    naiv_mape=mean_absolute_percentage_error(teile["y_test"], naiv)
    model_mape=mean_absolute_percentage_error(teile["y_test"], pred)
    print(f"Naiv:   MAPE {mean_absolute_percentage_error(teile["y_test"], naiv):.2%}  RMSE {root_mean_squared_error(teile["y_test"], naiv):,.0f} MWh")

    print(f"Model: MAPE {mean_absolute_percentage_error(teile["y_test"], pred):.2%}  RMSE {root_mean_squared_error(teile["y_test"], pred):,.0f} MWh")

    return {"model_mape": model_mape, "naiv_mape": naiv_mape}


def speichern(model, metadaten, ziel="models"):
    """Speichert Model und Metadaten nebeneinander im Ordner models. Gibt die Größe des Models in MB zurück"""

    os.makedirs(ziel, exist_ok=True)
    model_path = os.path.join(ziel, "model.pkl")
    with open(model_path, "wb") as f:
        pickle.dump(model, f)
    with open(os.path.join(ziel, "model.json"), "w", encoding="utf-8") as f:
        json.dump(metadaten, f, indent=2, ensure_ascii=False)

    model_size_mb = os.path.getsize(model_path) / 1_000_000
    return model_size_mb

def als_challenger(version, metadaten):
    """Beschreibt eine neue Version und gibt ihr den Alias challenger."""
    client = MlflowClient()
    e = metadaten["einstellungen"]
    daten_von = metadaten["daten"]["von"]
    daten_bis = metadaten["daten"]["bis"]
    # Die Beschreibung steht in der Oberfläche über der Version
    datenvon_bis = f"{daten_von} - {daten_bis}"
    client.update_model_version(
        MODEL, version,
        description= datenvon_bis
    )
    # Tags an der Version: Datenmonat und Code-Version
    client.set_model_version_tag(MODEL, version, "datenvon_bis", datenvon_bis)
    client.set_model_version_tag(MODEL, version, "code", metadaten["code"])
    # Ein Alias zeigt immer auf genau eine Version. Hatte eine ältere Version challenger, ist er dort weg.
    client.set_registered_model_alias(MODEL, "challenger", version)
    print(f"Version {version} von {MODEL} ist jetzt challenger")


def lauf():
    daten, datenstand = laden()
    print("Datenstand:", datenstand)

    mlflow.log_params(EINSTELLUNGEN)
    mlflow.set_tags(
        {
            "daten_strom_sha256": datenstand["sha256-strom"], "daten_temperatur_sha256": datenstand["sha256-temperatur"]
        })


    teile = vorbereiten(daten)
    model = trainieren(teile)
    kennzahlen = bewerten(model, teile)
    for name, wert in kennzahlen.items():
        print(f"{name}: {wert:.4f}")

    mlflow.log_metrics({name: float(wert) for name, wert in kennzahlen.items()})


    metadaten = {
        "erstellt": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "code": __version__,
        "daten": datenstand,
        "einstellungen": EINSTELLUNGEN,
        "kennzahlen": {name: round(float(wert), 4) for name, wert in kennzahlen.items()},
        "umgebung": {
            "python": platform.python_version(),
            "numpy": np.__version__,
            "pandas": pd.__version__,
            "scikit-learn": sklearn.__version__,
            "prozessor": platform.machine(),
        },
    }
    
    model_size_mb = speichern(model, metadaten)
    mlflow.log_metric("model_size_mb", model_size_mb)

    mlflow.log_dict(metadaten, "metadaten.json")
    info = mlflow.sklearn.log_model(model, name="model", serialization_format="cloudpickle", registered_model_name=MODEL)
    als_challenger(info.registered_model_version, metadaten)

    print("Gespeichert: models/model.pkl und models/model.json")



# NEU an Tag 9: zwei Stufen für die DVC-Pipeline
ROHDATEN_STROM_DATEI_NAME = "daten/strom_last.roh.parquet"
ROHDATEN_TEMPERATUR_DATEI_NAME = "daten/temperatur.roh.parquet"
TEILE = "daten/teile.pkl"  # Ergebnis der Stufe vorbereiten

def holen():
    """Rohdaten einmal holen und als Datei ablegen. Danach: dvc add mit dem Pfad aus ROHDATEN_STROM_DATEI_NAME / ROHDATEN_TEMPERATUR_DATEI_NAME"""
    daten, datenstand = laden()
    os.makedirs("daten", exist_ok=True)

    daten["strom_last"].to_parquet(ROHDATEN_STROM_DATEI_NAME)
    print(f"Stromdaten in {ROHDATEN_STROM_DATEI_NAME}")

    daten["temperatur"].to_frame().to_parquet(ROHDATEN_TEMPERATUR_DATEI_NAME)
    print(f"Temerpatur in {ROHDATEN_TEMPERATUR_DATEI_NAME}")
    


def stufe_vorbereiten():
    """DVC-Stufe vorbereiten. Liest die Rohdaten, schreibt die Teile für das Training."""
    strom_daten = pd.read_parquet(ROHDATEN_STROM_DATEI_NAME)
    temperatur_daten = pd.read_parquet(ROHDATEN_TEMPERATUR_DATEI_NAME)

    daten = {
        "strom_last": strom_daten,
        "temperatur": temperatur_daten
    }
    
    teile = vorbereiten(daten)
    with open(TEILE, "wb") as f:
        pickle.dump(teile, f)
    print(f"Vorbereitet: {len(teile['X_train'])} Zeilen Training, {len(teile['X_test'])} Zeilen Test")


def stufe_trainieren():
    """DVC-Stufe trainieren. Einstellungen aus params.yaml, Kennzahlen nach metriken.json."""
    with open("params.yaml", encoding="utf-8") as f:
        parameter = yaml.safe_load(f)["trainieren"] or {}
    with open(TEILE, "rb") as f:
        teile = pickle.load(f)
    EINSTELLUNGEN.update(parameter)  # die Werte aus params.yaml gelten für diesen Lauf
    modell = trainieren(teile)
    kennzahlen = {k: round(float(v), 4) for k, v in bewerten(modell, teile).items()}
    os.makedirs("models", exist_ok=True)
    with open("models/dvc-modell.pkl", "wb") as f:
        pickle.dump(modell, f)
    with open("metriken.json", "w", encoding="utf-8") as f:
        json.dump(kennzahlen, f, indent=2)
    print(parameter, kennzahlen)

def protokoll(autor):
    """NEU an Tag 10: den committeten und gepushten Stand als Lauf in MLflow festhalten."""
    import subprocess
    if subprocess.run(["git", "status", "--porcelain"], capture_output=True, text=True).stdout.strip():
        print("Es gibt Änderungen ohne Commit. Erst git add und git commit, dann protokollieren.")
        return
    if subprocess.run(["dvc", "status", "--cloud", "--quiet"]).returncode != 0:
        print("Im Remote fehlen Daten. Erst dvc push, dann protokollieren.")
        return
    commit = subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    with open(ROHDATEN_STROM_DATEI_NAME + ".dvc", encoding="utf-8") as f:
        daten_strom_md5 = yaml.safe_load(f)["outs"][0]["md5"]
    with open(ROHDATEN_TEMPERATUR_DATEI_NAME + ".dvc", encoding="utf-8") as f:
        daten_temp_md5 = yaml.safe_load(f)["outs"][0]["md5"]
    with open("params.yaml", encoding="utf-8") as f:
        parameter = yaml.safe_load(f)["trainieren"] or {}
    with open("metriken.json", encoding="utf-8") as f:
        kennzahlen = json.load(f)
    mlflow.set_experiment(EXPERIMENT)
    with mlflow.start_run(run_name=f"{datetime.now():%Y-%m-%d} dvc {commit[:7]}"):
        mlflow.set_tags({"team": TEAM, "autor": autor, "zweck": "dvc", "code": __version__, "git_commit": commit})
        mlflow.set_tags({"daten_strom_md5": daten_strom_md5, "daten_temperatur_md5": daten_temp_md5})
        mlflow.log_params(parameter)
        mlflow.log_metrics(kennzahlen)
        mlflow.log_artifact("dvc.lock")
    print(f"Lauf protokolliert: Commit {commit[:7]}, daten_strom_md5={daten_strom_md5[:8]}, daten_temperatur_md5={daten_temp_md5[:8]}, Kennzahlen {kennzahlen}")
    
def main():
    parser = argparse.ArgumentParser(description="Stromvorhersage CLI Tool")
    parser.add_argument("--holen", action="store_true", help="NEU an Tag 9: nur die Rohdaten holen")
    parser.add_argument("--stufe", choices=["vorbereiten", "trainieren"], help="NEU an Tag 9: eine Stufe der DVC-Pipeline")
    parser.add_argument("--protokoll", action="store_true", help="NEU an Tag 10: den committeten Stand in MLflow festhalten")
    parser.add_argument("--autor", type=str, default=os.environ.get("AUTOR", "unbekannt"), help="Autor für das Protokoll")

    args = parser.parse_args()

    if args.holen:
        holen()
        return
    if args.stufe == "vorbereiten":
        stufe_vorbereiten()
        return
    if args.stufe == "trainieren":
        stufe_trainieren()
        return
    if args.protokoll:
        protokoll(args.autor)
        return
    
    mlflow.set_experiment(EXPERIMENT)
    mlflow.sklearn.autolog(log_models=False)

    zweck = os.environ.get("ZWECK", "einzellauf")
    laufname=f'{THEMA}: {zweck} - {EINSTELLUNGEN["daten_von"]} - {EINSTELLUNGEN["daten_bis"]} ({datetime.now():%Y-%m-%d})'
    
    with mlflow.start_run(run_name=laufname):
        
        mlflow.set_tags(
            {
                "team": TEAM,
                "autor": args.autor, 
                "zweck": zweck, 
                "code": __version__,
            })
        lauf()

if __name__ == "__main__":
    main()
