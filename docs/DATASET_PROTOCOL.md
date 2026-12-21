# Dataset protocol

## Initial source
ICBHI 2017 respiratory sound database is the primary candidate. Obtain it from the official dataset distribution and follow its terms.

## Ontology
Map binary crackle/wheeze annotations to normal_like, crackle, wheeze and combined. Preserve original annotation fields and document exclusions.

## Leakage control
Split by subject identifier, not by cycle or recording. Keep a machine-readable split manifest and assert pairwise disjoint subject sets.

## Audit before training
Record subject, recording and cycle counts; class distribution; missing metadata; sample rates; durations; and corrupted files. Validate subject-ID parsing against the dataset convention.
