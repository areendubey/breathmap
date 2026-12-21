# Inference contract

Input: mono audio samples and sample rate.

Processing: validate shape/rate, assess basic signal quality, apply the exact training-time preprocessing, then model inference.

Output: acoustic pattern, confidence, quality state, repeat-recording flag and non-diagnostic disclaimer.

Suppress the class label when quality fails or confidence is below the configured threshold. Thresholds must be selected on validation data, not guessed from test data.
