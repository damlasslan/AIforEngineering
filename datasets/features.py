"""Hand-crafted features for vibration signals (Week 11)."""
import numpy as np
import pandas as pd


def vibration_features(X, fs, shaft_hz=25.0):
    """Time- and frequency-domain features an engineer would compute by hand."""
    spec = np.abs(np.fft.rfft(X, axis=1)) / X.shape[1]
    freqs = np.fft.rfftfreq(X.shape[1], 1 / fs)

    def band(lo, hi):
        m = (freqs >= lo) & (freqs < hi)
        return spec[:, m].max(axis=1)

    rms = np.sqrt((X ** 2).mean(axis=1))
    return pd.DataFrame({
        "rms": rms,
        "peak": np.abs(X).max(axis=1),
        "crest_factor": np.abs(X).max(axis=1) / rms,
        "kurtosis": ((X - X.mean(1, keepdims=True)) ** 4).mean(1) / X.var(1) ** 2,
        "amp_1x": band(0.9 * shaft_hz, 1.1 * shaft_hz),
        "amp_2x": band(1.9 * shaft_hz, 2.1 * shaft_hz),
        "hf_energy": spec[:, freqs > 400].sum(axis=1),
    })
