# BreathMap

**Offline-capable smartphone-based respiratory sound screening support**  
Team BitWise · KIIT Hackathon 2027 · Track 1: Healthy & Empowered Villages

BreathMap is a smartphone-centred prototype for trained community health workers and authorised primary-healthcare personnel. It guides respiratory-audio capture at documented chest locations, checks recording quality, segments respiratory cycles, and presents cautious acoustic-pattern estimates.

## Product workflow

1. **Capture** — Android phone microphone (initial prototype); compatible contact microphone / digital-stethoscope input may be evaluated later. The app guides the operator through documented chest sites.
2. **Pre-process** — validate audio, assess noise/quality, filter and segment respiratory cycles.
3. **On-device inference** — compact CNN classifies eligible cycles into normal-like, crackle, wheeze or combined crackle+wheeze.
4. **Phone output** — show acoustic pattern, confidence and recording-quality status; request re-recording or professional review when quality/confidence is inadequate.
5. **Optional sync** — store sessions locally first; synchronise approved summaries to the web dashboard when connectivity is available.

**Core inference is designed to run locally on the phone. Internet access is optional for dashboard synchronisation.**

## Repository layout

- `apps/mobile-android/` — smartphone capture, chest-site guidance, local session storage and on-device inference integration.
- `services/api/` — FastAPI service for authenticated, permitted summary synchronisation.
- `apps/dashboard/` — React + TypeScript web dashboard for permitted session summaries and review information.
- `ml/` — dataset audit, preprocessing, cycle segmentation, feature extraction, model training, evaluation and model export.
- `packages/contracts/` — shared API schemas, class ontology and versioned payload contracts.
- `docs/` — architecture, data governance, recording protocol, API and release documentation.
- `infra/` — local development and deployment configuration.
- `tests/` — cross-component and integration test planning.

## Acoustic label ontology

| Crackle annotation | Wheeze annotation | BreathMap label |
|---:|---:|---|
| 0 | 0 | `normal_like` |
| 1 | 0 | `crackle` |
| 0 | 1 | `wheeze` |
| 1 | 1 | `combined` |

These are acoustic-pattern labels, not disease diagnoses.

## Research and validation

ICBHI 2017 is the primary planned annotated benchmark. Coswara is complementary material for respiratory-audio/recording-robustness study and must not be blindly merged into the ICBHI cycle-label task. SPRSound may be used for external evaluation only after explicit ontology and protocol compatibility checks.

All model evaluation must use subject-independent partitions. Report macro-F1, balanced accuracy, per-class precision/recall and confusion matrices. Analyse noise and recording-device variability. Fit learned preprocessing on training data only.

## Safety and privacy boundary

BreathMap does **not** diagnose pneumonia, asthma, COPD or any other disease, and does not recommend treatment. It is an experimental acoustic-pattern screening-support prototype for trained personnel, not a substitute for auscultation, clinical judgement or professional examination. Poor-quality or uncertain recordings must be flagged rather than presented as reliable results.

Respiratory audio is sensitive. The initial design keeps core processing local and stores session information locally. Only approved summaries should be synchronised; audio upload must not be enabled by default. Real-world use requires appropriate privacy safeguards, clinical oversight, approvals and validation.

## Current status

The repository contains an initial ML foundation and is being expanded into the complete product monorepo. Components marked scaffold/TODO are not production-ready. No clinical validation or model performance is claimed.

See [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) and [docs/DEVELOPMENT.md](docs/DEVELOPMENT.md).
