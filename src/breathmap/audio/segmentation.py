"""Respiratory-cycle segmentation interface (baseline placeholder)."""
import numpy as np

def segment_cycles(signal: np.ndarray, sample_rate: int):
    """Return cycle intervals (start_sample, end_sample).

    Deliberately returns no intervals until a validated segmentation algorithm is selected.
    """
    if np.asarray(signal).ndim != 1 or sample_rate <= 0:
        raise ValueError("expected mono 1-D audio and positive sample rate")
    raise NotImplementedError("cycle segmentation requires a validated algorithm and annotations")
