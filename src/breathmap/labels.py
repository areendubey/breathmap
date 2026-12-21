"""Canonical acoustic annotation labels and ICBHI binary-label mapping."""
from enum import StrEnum

class AcousticClass(StrEnum):
    NORMAL_LIKE = "normal_like"
    CRACKLE = "crackle"
    WHEEZE = "wheeze"
    COMBINED = "combined"

LABEL_ORDER = tuple(item.value for item in AcousticClass)

def map_icbhi_labels(crackle: int | bool, wheeze: int | bool) -> str:
    """Map ICBHI binary crackle/wheeze annotations to the project ontology."""
    if crackle not in (0, 1, False, True) or wheeze not in (0, 1, False, True):
        raise ValueError("crackle and wheeze must each be binary (0 or 1)")
    return {
        (0, 0): AcousticClass.NORMAL_LIKE.value,
        (1, 0): AcousticClass.CRACKLE.value,
        (0, 1): AcousticClass.WHEEZE.value,
        (1, 1): AcousticClass.COMBINED.value,
    }[(int(crackle), int(wheeze))]
