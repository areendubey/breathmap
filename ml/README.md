# BreathMap ML workbench

This directory is the product-level home for the ML lifecycle:

- dataset adapters and metadata audit (ICBHI primary; Coswara complementary; SPRSound only after ontology/protocol compatibility review)
- subject-disjoint split manifests
- audio loading, resampling, filtering and quality checks
- respiratory-cycle segmentation
- MFCC / log-Mel feature extraction
- baseline experiments and compact CNN training
- subject-independent metrics and noise/device robustness analysis
- model compression, quantisation and export for mobile inference

The existing Python research package currently lives under the repository-level `src/breathmap` and is retained during this scaffold transition. New ML modules should be placed here; do not silently duplicate or fork implementations. A follow-up migration will move the Python package and adjust packaging/CI in one tested change.
