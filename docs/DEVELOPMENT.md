# Development guide

## Repository areas

- Mobile: `apps/mobile-android`
- Backend sync API: `services/api`
- Dashboard: `apps/dashboard`
- ML pipeline: `ml`
- Shared contracts: `packages/contracts`

## Development order

1. Audit ICBHI layout, annotations and subject identifiers.
2. Implement and test subject-level split generation.
3. Build audio preprocessing, quality checks and cycle segmentation.
4. Train a transparent baseline, then the compact CNN; evaluate subject-independently.
5. Freeze the inference artefact and input/output contract.
6. Integrate local inference into Android capture.
7. Add local session persistence and offline behaviour.
8. Implement optional authenticated summary sync.
9. Build dashboard review views against the shared API contract.
10. Test poor-quality inputs, no-network operation and device variability.

## ML setup

Python 3.10–3.12 is the target for the existing Python scaffold:

```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# Linux/macOS: source .venv/bin/activate
python -m pip install --upgrade pip
pip install -e ".[dev]"
pytest
```

The mobile, API and dashboard folders establish product boundaries; framework-specific setup is added as those components are implemented.

## Engineering rules

- Keep datasets, recordings, credentials and trained model binaries out of Git.
- Keep experiments reproducible and record configuration.
- Fit learned transforms on training data only.
- Keep subject IDs disjoint across partitions.
- Document dataset exclusions and label conversions.
- Do not claim clinical performance or deployment readiness from prototype tests.
