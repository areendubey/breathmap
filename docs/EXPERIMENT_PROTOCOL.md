# Experiment protocol

- Freeze a subject-level split manifest before feature/model tuning.
- Fit scaling, feature selection and learned preprocessing on training data only.
- Use validation data for model selection; reserve test data for final evaluation.
- Primary metric: macro-F1. Also report balanced accuracy, per-class precision/recall and confusion matrix.
- Report subject counts and class support alongside metrics.
- Compare a transparent MFCC + SVM baseline before neural models.
- Record random seeds, package versions, config, dataset version and model hash.
- Do not report a metric without its split protocol and support counts.
