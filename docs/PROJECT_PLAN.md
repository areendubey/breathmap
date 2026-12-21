# Project plan

## Goal
Build an offline-capable research prototype that captures respiratory audio and reports cautious acoustic-pattern estimates with recording-quality feedback.

## Workstreams
1. Dataset audit and annotation ontology.
2. Subject-disjoint data partitioning.
3. Audio I/O, preprocessing and quality checks.
4. Respiratory-cycle segmentation research and validation.
5. MFCC/SVM baseline, then log-Mel CNN comparison.
6. Subject-independent evaluation and error analysis.
7. Local inference integration and usability testing.

## Acceptance gates
- No subject overlap between partitions.
- Every learned transform is fitted on training data only.
- Report macro-F1, balanced accuracy, per-class precision/recall and confusion matrix.
- Poor-quality and uncertain inputs must not yield confident user-facing labels.
- No disease diagnosis or clinical claims.
