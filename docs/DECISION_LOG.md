# Decision log

## D001 — Four acoustic annotation categories
Use normal_like, crackle, wheeze and combined, mapped from ICBHI binary crackle/wheeze annotations. This is an annotation ontology, not a disease taxonomy.

## D002 — Subject-level partitioning
All recordings/cycles from one subject remain in one partition to prevent subject leakage.

## D003 — Baseline before deep learning
Start with MFCC summary features and class-weighted SVM for a transparent, resource-light baseline. Compare neural models only after the data pipeline is verified.

## D004 — Conservative inference contract
Poor-quality or uncertain recordings suppress the displayed class and request another recording. The tool does not diagnose disease.

## Open decisions
- Validate ICBHI file/annotation parsing against the downloaded release.
- Select segmentation strategy based on annotation format and validation evidence.
- Determine target sample rate and recording protocol experimentally.
- Evaluate mobile runtime and model export only after model selection.
