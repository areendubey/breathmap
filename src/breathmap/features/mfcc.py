"""MFCC extraction."""
import numpy as np
import librosa

def extract_mfcc(signal: np.ndarray, sample_rate: int, n_mfcc: int = 40) -> np.ndarray:
    if sample_rate <= 0 or n_mfcc <= 0:
        raise ValueError("sample_rate and n_mfcc must be positive")
    x = np.asarray(signal, dtype=np.float32)
    if x.ndim != 1 or x.size == 0:
        raise ValueError("signal must be non-empty mono audio")
    return librosa.feature.mfcc(y=x, sr=sample_rate, n_mfcc=n_mfcc).astype(np.float32)
