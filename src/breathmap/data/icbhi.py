"""ICBHI metadata helpers. Dataset files must be obtained from their official source."""
from pathlib import Path
import pandas as pd

REQUIRED_COLUMNS = {"subject_id", "crackle", "wheeze"}

def load_annotation_table(path: str | Path) -> pd.DataFrame:
    """Load a prepared annotation CSV and validate required columns."""
    frame = pd.read_csv(path)
    missing = REQUIRED_COLUMNS - set(frame.columns)
    if missing:
        raise ValueError(f"annotation table missing columns: {sorted(missing)}")
    if frame["subject_id"].isna().any():
        raise ValueError("subject_id contains missing values")
    return frame

def add_project_labels(frame: pd.DataFrame) -> pd.DataFrame:
    """Return a copy with labels mapped from ICBHI binary annotations."""
    from breathmap.labels import map_icbhi_labels
    out = frame.copy()
    out["label"] = [map_icbhi_labels(c, w) for c, w in zip(out.crackle, out.wheeze)]
    return out
