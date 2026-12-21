"""Audio file loading utilities."""
from pathlib import Path
import numpy as np
import soundfile as sf

def load_audio(path: str | Path):
    """Load audio as mono float32 and return (samples, sample_rate)."""
    signal, sample_rate = sf.read(str(path), dtype="float32", always_2d=True)
    mono = signal.mean(axis=1)
    if mono.size == 0:
        raise ValueError("audio file is empty")
    return mono.astype(np.float32), int(sample_rate)
