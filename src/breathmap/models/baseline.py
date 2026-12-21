"""Transparent MFCC-statistics + SVM baseline."""
import numpy as np
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC

def summarize_features(mfcc: np.ndarray) -> np.ndarray:
    """Summarize frame-wise MFCCs with mean and standard deviation."""
    x = np.asarray(mfcc, dtype=np.float32)
    if x.ndim != 2 or x.shape[1] == 0:
        raise ValueError("MFCC input must have shape (coefficients, frames)")
    return np.concatenate([x.mean(axis=1), x.std(axis=1)]).astype(np.float32)

def build_svm():
    return make_pipeline(StandardScaler(), SVC(class_weight="balanced", probability=True,
                                               random_state=42))
