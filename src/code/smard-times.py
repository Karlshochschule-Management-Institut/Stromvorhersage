import requests
import pandas as pd

BASIS = "https://www.smard.de/app/chart_data/410/DE"
pakete = requests.get(f"{BASIS}/index_hour.json", timeout=30).json()["timestamps"]

for ts in pakete[-20:]:
    print(pd.Timestamp(ts, unit="ms", tz="UTC").tz_convert("Europe/Berlin").strftime("%a %d.%m.%Y %H:%M %Z"))


# 2026-09-27 22:00:00+00:00 bis 2026-11-01 22:00:00+00:00