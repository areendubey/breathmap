"""Leakage-safe subject-level data partitioning."""
from collections.abc import Sequence
from sklearn.model_selection import GroupShuffleSplit

def subject_level_split(subject_ids: Sequence[str], test_size: float = 0.2, random_state: int = 42):
    """Return row indices for train/test while keeping every subject in one partition."""
    if not 0 < test_size < 1:
        raise ValueError("test_size must be between 0 and 1")
    if len(subject_ids) < 2:
        raise ValueError("at least two recordings/rows from distinct subjects are required")
    groups = list(subject_ids)
    if len(set(groups)) < 2:
        raise ValueError("at least two distinct subjects are required")
    import numpy as np
    indices = np.arange(len(groups))
    splitter = GroupShuffleSplit(n_splits=1, test_size=test_size, random_state=random_state)
    train_idx, test_idx = next(splitter.split(indices, groups=groups))
    train_subjects = {groups[i] for i in train_idx}
    test_subjects = {groups[i] for i in test_idx}
    if train_subjects & test_subjects:
        raise RuntimeError("subject leakage detected")
    return train_idx, test_idx
