"""Deterministic audio preprocessing primitives."""
import numpy as np
from scipy.signal import resample_poly
from math import gcd

def resample_audio(signal: np.ndarray, source_rate: int, target_rate: int) -> np.ndarray:
    if source_rate <= 0 or target_rate <= 0:
        raise ValueError("sample rates must be positive")
    x = np.asarray(signal, dtype=np.float32)
    if x.ndim != 1:
        raise ValueError("signal must be mono (1-D)")
    if source_rate == target_rate:
        return x.copy()
    common = gcd(source_rate, target_rate)
    return resample_poly(x, target_rate // common, source_rate // common).astype(np.float32)

def peak_normalize(signal: np.ndarray, eps: float = 1e-8) -> np.ndarray:
    x = np.asarray(signal, dtype=np.float32)
    peak = float(np.max(np.abs(x))) if x.size else 0.0
    return x.copy() if peak < eps else x / peak
