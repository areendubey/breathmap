import numpy as np
from breathmap.audio.preprocess import resample_audio
from breathmap.audio.quality import assess_quality

def test_resample_changes_length_approximately():
    x = np.zeros(8000, dtype=np.float32)
    assert len(resample_audio(x, 8000, 4000)) == 4000

def test_quality_flags_short_audio():
    report = assess_quality(np.zeros(1000, dtype=np.float32), 1000)
    assert not report.passed and "recording_too_short" in report.reasons
