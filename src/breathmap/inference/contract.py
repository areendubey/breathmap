"""Safety-aware output contract for acoustic-pattern estimates."""
from dataclasses import asdict, dataclass

@dataclass(frozen=True)
class Prediction:
    acoustic_pattern: str | None
    confidence: float | None
    recording_quality: str
    needs_repeat: bool
    message: str
    disclaimer: str = "Research-stage acoustic pattern estimate only; not a diagnosis. Seek qualified clinical assessment for health concerns."

def make_prediction(label: str | None, confidence: float | None, quality_passed: bool, confidence_threshold: float = 0.60) -> dict:
    if confidence is not None and not 0 <= confidence <= 1:
        raise ValueError("confidence must be between 0 and 1")
    repeat = not quality_passed or confidence is None or confidence < confidence_threshold
    result = Prediction(None if repeat else label, None if repeat else float(confidence), "acceptable" if quality_passed else "poor", repeat, "Please repeat the recording in a quieter environment." if repeat else "Acoustic pattern estimate available; this is not a diagnosis.")
    return asdict(result)
