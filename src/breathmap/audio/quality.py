"""Basic signal-level recording quality checks; not clinical quality certification."""
from dataclasses import dataclass
import numpy as np

@dataclass(frozen=True)
class QualityReport:
    passed: bool
    duration_seconds: float
    peak_amplitude: float
    rms_amplitude: float
    reasons: tuple[str, ...]

def assess_quality(signal: np.ndarray, sample_rate: int, min_duration: float = 2.0,
                   max_duration: float = 60.0, min_rms: float = 1e-4,
                   clipping_threshold: float = 0.999) -> QualityReport:
    x = np.asarray(signal, dtype=np.float32)
    if x.ndim != 1 or sample_rate <= 0:
        raise ValueError("expected mono 1-D audio and a positive sample rate")
    duration = x.size / sample_rate
    peak = float(np.max(np.abs(x))) if x.size else 0.0
    rms = float(np.sqrt(np.mean(np.square(x)))) if x.size else 0.0
    reasons = []
    if duration < min_duration: reasons.append("recording_too_short")
    if duration > max_duration: reasons.append("recording_too_long")
    if rms < min_rms: reasons.append("signal_too_quiet")
    if peak >= clipping_threshold: reasons.append("possible_clipping")
    return QualityReport(not reasons, duration, peak, rms, tuple(reasons))
