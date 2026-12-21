# BreathMap

**Offline-first respiratory sound acoustic-pattern screening-support prototype.**

BreathMap is a research-stage tool for capturing respiratory audio, checking recording quality, and exploring four acoustic annotation categories: `normal_like`, `crackle`, `wheeze`, and `combined`.

> **Safety boundary:** BreathMap is not a medical device and does not diagnose pneumonia, asthma, COPD, or any other disease. Outputs are acoustic-pattern estimates for research and screening-support workflows only. They must not replace clinical assessment.

## Project status

This repository is an engineering scaffold. Dataset ingestion, model training, and on-device inference are not yet validated or clinically evaluated.

## Architecture

- `src/breathmap/data`: ICBHI metadata parsing, label mapping, subject-level splits.
- `src/breathmap/audio`: loading, resampling, signal checks, quality assessment.
- `src/breathmap/features`: MFCC and log-Mel feature interfaces.
- `src/breathmap/models`: baseline and neural model interfaces.
- `src/breathmap/evaluation`: subject-independent metrics and reports.
- `src/breathmap/inference`: prediction contract and safety-aware output.
- `configs`: explicit experiment configuration.
- `scripts`: reproducible command-line entry points.
- `tests`: unit tests for labels, splitting, audio and inference contracts.

## Dataset protocol

The initial dataset target is ICBHI 2017. The four-class mapping is derived from the binary crackle/wheeze annotations:

| Crackle | Wheeze | Class |
|---:|---:|---|
| 0 | 0 | `normal_like` |
| 1 | 0 | `crackle` |
| 0 | 1 | `wheeze` |
| 1 | 1 | `combined` |

All partitions must be **subject-disjoint**. Never randomly split individual cycles across train/validation/test.

## Quick start

Python 3.10–3.12 is the supported target for the initial scaffold.

```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# Linux/macOS: source .venv/bin/activate
python -m pip install --upgrade pip
pip install -e ".[dev]"
pytest
```

## Development stages

1. Audit dataset metadata and subject identifiers.
2. Build and test subject-level split generation.
3. Implement audio loading, resampling and quality checks.
4. Implement feature extraction and a transparent baseline.
5. Train/evaluate with subject-independent metrics.
6. Add neural models and mobile export only after baseline validation.
7. Integrate the offline inference interface and user experience.

See [docs/](docs/) for protocols and decisions.
