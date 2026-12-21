from breathmap.inference.contract import make_prediction

def test_low_quality_suppresses_label():
    result = make_prediction("wheeze", 0.99, quality_passed=False)
    assert result["acoustic_pattern"] is None and result["needs_repeat"] is True

def test_uncertain_prediction_suppressed():
    result = make_prediction("crackle", 0.42, quality_passed=True)
    assert result["acoustic_pattern"] is None
