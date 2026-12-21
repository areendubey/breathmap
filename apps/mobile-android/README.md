# BreathMap Android application

**Role:** primary operator-facing smartphone application.

Planned modules:
- recording workflow and documented chest-site guidance
- microphone capture and recording metadata
- quality/noise feedback and re-record prompt
- local audio preprocessing and respiratory-cycle segmentation
- compact model runtime adapter for on-device inference
- acoustic-pattern, confidence and quality result screen
- offline local session storage
- optional approved-summary sync client

Core capture and inference must work without network connectivity. Initial prototype uses the built-in phone microphone; compatible contact-mic/stethoscope input is an optional evaluation path.

No disease diagnosis or treatment advice is displayed.
