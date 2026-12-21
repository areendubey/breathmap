# System architecture

## Proposal-aligned architecture

```text
Android phone
  ├── Operator workflow and documented chest-site guidance
  ├── Built-in microphone capture (initial prototype)
  ├── Audio quality / noise checks
  ├── Filtering and respiratory-cycle segmentation
  ├── Compact CNN inference (local runtime)
  ├── Cycle/session summary, confidence and review prompts
  └── Local session database (offline-first)
          |
          | optional network; approved summaries only
          v
FastAPI sync service → permitted session-summary store → React + TypeScript dashboard
```

## Component responsibilities

- **Android app:** capture, chest-site guidance, local quality feedback, on-device inference, local records and offline operation.
- **ML workbench:** dataset ingestion, subject-disjoint splits, preprocessing, cycle segmentation, feature extraction, training, evaluation, compression and export.
- **FastAPI service:** authenticated synchronisation of permitted summaries. It is not in the inference path.
- **Web dashboard:** permitted session summaries and basic review information for authorised users.
- **Shared contracts:** versioned labels and request/response schemas shared across app, API and dashboard.

## Data-flow rules

- Raw audio is processed locally by default.
- Save sessions locally before attempting sync.
- Network failure must not block capture or inference.
- Sync only approved summary fields; raw audio upload is not enabled by default.
- Apply authentication and permissions to sync and dashboard access.
- Represent uncertainty and poor quality explicitly.
- Never translate acoustic labels into disease diagnoses.

## Model lifecycle

Dataset audit → subject-level split → preprocessing → segmentation → features → compact CNN training → subject-independent evaluation → noise/device robustness analysis → compression/export → on-device profiling.
