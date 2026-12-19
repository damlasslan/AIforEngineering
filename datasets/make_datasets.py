"""Write CSV copies of the course datasets (for Excel / Orange / low-code track).

Usage:  python make_datasets.py   -> files appear in ./csv/
"""
from pathlib import Path

import pandas as pd

from generators import (make_concrete_data, make_messy_energy_data,
                        make_process_timeseries, make_pump_data,
                        make_vibration_signals)
from features import vibration_features

out = Path(__file__).parent / "csv"
out.mkdir(exist_ok=True)
make_pump_data().to_csv(out / "pump_sensor_data.csv", index=False)
make_pump_data(n=400, seed=2027, shift=1.0).to_csv(out / "pump_sensor_data_new_model.csv", index=False)
make_concrete_data().to_csv(out / "concrete_strength.csv", index=False)
make_messy_energy_data().to_csv(out / "building_energy_messy.csv", index=False)
make_process_timeseries().to_csv(out / "reactor_process_timeseries.csv", index=False)
X, y, fs = make_vibration_signals()
feats = vibration_features(X, fs)
feats["label"] = y
feats.to_csv(out / "vibration_features.csv", index=False)
print("Wrote", sorted(p.name for p in out.glob("*.csv")))
