"""Synthetic, privacy-safe datasets used throughout SEN457.

Every dataset is generated from a fixed random seed, so every student gets the
same numbers. No real person, plant or company is described. Each notebook
embeds the generator it needs, so notebooks also run on Google Colab without
downloading anything. Run `python make_datasets.py` to write CSV copies for the
low-code track (Excel, Orange Data Mining).
"""
import numpy as np
import pandas as pd


def make_pump_data(n=1200, seed=457, shift=0.0):
    """Centrifugal pump condition-monitoring data (one row per pump-day).

    Target: failure_within_7d (1 = the pump failed within the next 7 days).
    `shift` > 0 simulates a newer pump model that runs hotter and smoother,
    used to show what happens when the data distribution changes.
    `site` is the plant the pump runs in (used for the fairness check in Week 13).
    """
    rng = np.random.default_rng(seed)
    temperature = rng.normal(62 + 6 * shift, 7, n)            # bearing temp, °C
    vibration = rng.gamma(4.0, 1.1 - 0.25 * shift, n)        # RMS velocity, mm/s
    pressure = rng.normal(6.0, 0.8, n)                        # discharge, bar
    rpm = rng.normal(2950, 120, n)
    hours = rng.uniform(0, 4000, n)                           # since last service
    site = rng.choice(["Izmir", "Bursa", "Kocaeli"], n, p=[0.6, 0.3, 0.1])

    # Hidden "physics": failures come from combinations, not single thresholds.
    risk = (
        -9.0
        + 0.9 * np.clip(vibration - 4.5, 0, None) ** 1.2
        + 0.15 * np.clip(temperature - 66, 0, None) * (vibration > 3.5)
        + 0.0018 * hours
        + 3.5 * ((pressure < 5.4) & (rpm > 2980))
        + rng.normal(0, 0.3, n)
    )
    p_fail = 1 / (1 + np.exp(-risk))
    failure = (rng.uniform(0, 1, n) < p_fail).astype(int)

    return pd.DataFrame({
        "temperature_C": temperature.round(1),
        "vibration_mm_s": vibration.round(2),
        "pressure_bar": pressure.round(2),
        "rpm": rpm.round(0).astype(int),
        "hours_since_service": hours.round(0).astype(int),
        "site": site,
        "failure_within_7d": failure,
    })


def make_concrete_data(n=800, seed=457):
    """Concrete mix design -> 28-day-style compressive strength (MPa).

    Inputs are kg per m3 of mix plus curing age in days. Strength follows an
    Abrams-type law (strength falls with water/binder ratio) with an age
    factor and noise, so the relation is nonlinear but physically sensible.
    """
    rng = np.random.default_rng(seed)
    cement = rng.uniform(220, 480, n)
    slag = rng.choice([0, 1], n, p=[0.5, 0.5]) * rng.uniform(0, 180, n)
    fly_ash = rng.choice([0, 1], n, p=[0.6, 0.4]) * rng.uniform(0, 150, n)
    water = rng.uniform(150, 220, n)
    superplasticizer = rng.uniform(0, 12, n)
    coarse_agg = rng.uniform(850, 1100, n)
    fine_agg = rng.uniform(600, 900, n)
    age = rng.choice([3, 7, 14, 28, 56, 90], n, p=[.1, .2, .15, .35, .1, .1])

    binder = cement + 0.8 * slag + 0.5 * fly_ash
    wb = water / binder
    age_factor = np.log1p(age) / np.log1p(28)
    strength = (105 / (14 ** wb)) * age_factor ** 0.8 + 0.6 * superplasticizer
    strength = strength + rng.normal(0, 3.0, n)
    return pd.DataFrame({
        "cement": cement.round(1), "slag": slag.round(1),
        "fly_ash": fly_ash.round(1), "water": water.round(1),
        "superplasticizer": superplasticizer.round(2),
        "coarse_agg": coarse_agg.round(1), "fine_agg": fine_agg.round(1),
        "age_days": age, "strength_MPa": strength.clip(2).round(2),
    })


def make_messy_energy_data(seed=457):
    """Hourly electricity meter readings of a faculty building, with the kinds
    of problems real engineering data has: missing values, duplicated rows,
    a meter logging Wh instead of kWh, a stuck sensor, spikes, mixed date
    formats and inconsistent category labels.
    """
    rng = np.random.default_rng(seed)
    ts = pd.date_range("2026-03-01", periods=24 * 42, freq="h")
    hour = ts.hour.values
    weekday = ts.dayofweek.values < 5
    temp = 12 + 6 * np.sin((hour - 9) / 24 * 2 * np.pi) + rng.normal(0, 1.5, len(ts))
    occupancy = np.where(weekday & (hour >= 8) & (hour <= 18),
                         rng.integers(150, 600, len(ts)), rng.integers(0, 30, len(ts)))
    energy = 40 + 0.18 * occupancy + 1.2 * np.abs(temp - 18) + rng.normal(0, 4, len(ts))
    building = rng.choice(["Engineering A", "engineering a", "ENG-A", "Engineering A "],
                          len(ts), p=[.85, .05, .05, .05])
    df = pd.DataFrame({
        "timestamp": ts.strftime("%Y-%m-%d %H:%M"),
        "building": building,
        "outdoor_temp_C": temp.round(1),
        "occupancy": occupancy,
        "energy_kWh": energy.round(2),
    })
    # --- inject problems -------------------------------------------------
    idx = rng.choice(len(df), 40, replace=False)
    df.loc[idx[:25], "outdoor_temp_C"] = np.nan                 # missing
    df.loc[idx[25:], "energy_kWh"] = np.nan
    wh_rows = (ts >= "2026-03-20") & (ts < "2026-03-22")        # wrong unit
    df.loc[wh_rows, "energy_kWh"] = (df.loc[wh_rows, "energy_kWh"] * 1000).round(0)
    stuck = (ts >= "2026-04-02") & (ts < "2026-04-03 12:00")    # stuck sensor
    df.loc[stuck, "outdoor_temp_C"] = 7.3
    spikes = rng.choice(len(df), 6, replace=False)               # spikes
    df.loc[spikes, "energy_kWh"] = df.loc[spikes, "energy_kWh"] * 8
    alt = rng.choice(len(df), 30, replace=False)                 # date format
    df.loc[alt, "timestamp"] = pd.to_datetime(df.loc[alt, "timestamp"]).dt.strftime("%d.%m.%Y %H:%M")
    dup = df.sample(15, random_state=seed)                       # duplicates
    df = pd.concat([df, dup]).sort_index(kind="stable").reset_index(drop=True)
    return df


def make_process_timeseries(n=2000, seed=457):
    """Minute-level reactor temperature and pressure with three operating
    modes and injected anomalies (spike, drift, stuck value).
    Column `true_anomaly` is the ground truth, hidden from the methods.
    """
    rng = np.random.default_rng(seed)
    mode = np.repeat(rng.choice([0, 1, 2], n // 100), 100)[:n]
    base_t = np.array([150.0, 175.0, 160.0])[mode]
    base_p = np.array([2.0, 3.2, 2.6])[mode]
    t = base_t + rng.normal(0, 1.2, n)
    p = base_p + 0.01 * (t - base_t) + rng.normal(0, 0.05, n)
    anomaly = np.zeros(n, dtype=int)
    for i in rng.choice(np.arange(50, n - 50), 8, replace=False):   # spikes
        t[i] += rng.choice([-1, 1]) * rng.uniform(8, 14); anomaly[i] = 1
    d0 = 1200                                                       # drift
    t[d0:d0 + 60] += np.linspace(0, 9, 60); anomaly[d0 + 20:d0 + 60] = 1
    s0 = 1700                                                       # stuck
    p[s0:s0 + 40] = p[s0]; anomaly[s0 + 5:s0 + 40] = 1
    return pd.DataFrame({
        "minute": np.arange(n), "mode": mode,
        "temperature_C": t.round(2), "pressure_bar": p.round(3),
        "true_anomaly": anomaly,
    })


def make_vibration_signals(n_per_class=120, fs=2000, seconds=1.0, seed=457):
    """Accelerometer segments from a rotating machine (shaft 25 Hz).

    Classes: healthy, imbalance (strong 1x), misalignment (strong 2x),
    bearing_fault (high-frequency impacts at the outer-race frequency).
    Returns (X, y, fs) with X shaped (samples, time_points).
    """
    rng = np.random.default_rng(seed)
    t = np.arange(int(fs * seconds)) / fs
    classes = ["healthy", "imbalance", "misalignment", "bearing_fault"]
    X, y = [], []
    for label in classes:
        for _ in range(n_per_class):
            f0 = 25 * rng.uniform(0.97, 1.03)
            s = 0.5 * np.sin(2 * np.pi * f0 * t + rng.uniform(0, 6.3))
            s += 0.1 * np.sin(2 * np.pi * 2 * f0 * t)
            if label == "imbalance":
                s += rng.uniform(0.8, 1.4) * np.sin(2 * np.pi * f0 * t)
            if label == "misalignment":
                s += rng.uniform(0.6, 1.0) * np.sin(2 * np.pi * 2 * f0 * t + 0.5)
            if label == "bearing_fault":
                bpfo = 3.6 * f0
                impacts = (np.sin(2 * np.pi * bpfo * t) > 0.995).astype(float)
                ring = np.exp(-np.arange(40) / 6) * np.sin(2 * np.pi * 600 * np.arange(40) / fs)
                s += rng.uniform(1.5, 2.5) * np.convolve(impacts, ring, mode="same")
            s += rng.normal(0, 0.35, len(t))
            X.append(s); y.append(label)
    return np.array(X), np.array(y), fs


def make_crack_images(n=600, size=32, seed=457):
    """Small grayscale 'concrete surface' patches, half of them with a crack.
    Returns (images uint8 [n, size, size], labels 0/1).
    """
    rng = np.random.default_rng(seed)
    imgs = np.zeros((n, size, size), dtype=np.uint8)
    labels = np.zeros(n, dtype=int)
    yy, xx = np.mgrid[0:size, 0:size]
    for k in range(n):
        base = rng.normal(150, 18, (size, size))
        base += rng.normal(0, 10) * np.sin(xx / rng.uniform(3, 8))   # texture
        if k % 2 == 1:
            labels[k] = 1
            x0, angle = rng.uniform(4, size - 4), rng.uniform(-0.6, 0.6)
            wiggle = rng.normal(0, 1, size).cumsum() * 0.3
            centre = x0 + np.tan(angle) * (yy - size / 2) + wiggle[yy]
            width = rng.uniform(0.6, 1.6)
            base -= rng.uniform(60, 100) * np.exp(-((xx - centre) ** 2) / (2 * width ** 2))
        imgs[k] = np.clip(base, 0, 255).astype(np.uint8)
    return imgs, labels
