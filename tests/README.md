# Test strategy

- **ML unit tests:** label mapping, audio preprocessing, quality checks, split leakage, feature shape and metrics.
- **Mobile tests:** capture permissions, recording state, quality prompts, local inference adapter and offline persistence.
- **API tests:** authentication/authorisation, schema validation, sync idempotency and rejection of disallowed payloads.
- **Dashboard tests:** access control, summary rendering and uncertainty/quality presentation.
- **Integration tests:** offline capture/inference, reconnect-and-sync, schema compatibility and poor-quality/low-confidence abstention.

Never use cycle-random splits for model evaluation. Test subject-disjointness explicitly.
