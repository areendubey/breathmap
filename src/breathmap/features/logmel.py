"""Log-Mel spectrogram extraction."""
import numpy as np
import librosa

def extract_logmel(signal: np.ndarray, sample_rate: int, n_mels: int = 64) -> np.ndarray:
    if sample_rate <= 0 or n_mels <= 0:
        raise ValueError("sample_rate and n_mels must be positive")
    x = np.asarray(signal, dtype=np.float32)
    if x.ndim != 1 or x.size == 0:
        raise ValueError("signal must be non-empty mono audio")
    mel = librosa.feature.melspectrogram(y=x, sr=sample_rate, n_mels=n_mels)
    return librosa.power_to_db(mel, ref=np.max).astype(np.float32)
