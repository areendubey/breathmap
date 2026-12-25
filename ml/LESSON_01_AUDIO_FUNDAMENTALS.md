# Lesson 01 — Respiratory audio fundamentals

## 1. The recording is a mixture

A phone records a discrete signal:

`x[n] = s[n] + v[n] + e[n]`

- `s[n]`: respiratory sound of interest.
- `v[n]`: environmental noise (speech, fan, traffic).
- `e[n]`: device/handling artefacts (rubbing, clipping, automatic gain control).

This additive model is useful for reasoning, but real phone processing can be nonlinear and time-varying.

## 2. Sampling

A microphone converts continuous pressure variations into samples. At sample rate `f_s`, sample `n` represents time `t=n/f_s`. The Nyquist frequency is `f_s/2`; frequencies above it must be attenuated before sampling to avoid aliasing.

Resampling changes the sample grid. It does not recover information that the microphone never captured.

## 3. Signal power and SNR

For a finite signal, mean-square power is `P = (1/N) Σ x[n]^2`. For a signal/noise decomposition:

`SNR(dB) = 10 log10(P_signal / P_noise)`

In real field recordings, signal and noise are not separately known. A naive SNR estimate can be misleading. We will use measurable proxies and labelled noise stress tests rather than claim a precise SNR from one mixed recording.

## 4. Why aggressive denoising is dangerous

Crackles can be brief transients; wheezes can be narrow-band and sustained. A denoiser may suppress either because it cannot know which weak components are clinically relevant. Therefore every filter/denoiser must be tested for event preservation, not judged by how clean the waveform sounds.

## 5. Quality gating

Quality assessment is a separate task from classification. It should detect clipping, silence, insufficient duration, severe handling noise and out-of-distribution conditions. When evidence is insufficient, abstain and request another recording rather than force a class.

## 6. First practical exercise

Inspect a waveform and spectrogram before applying any filter. Record duration, sample rate, peak, RMS and clipping fraction. Listen only when appropriate and permitted. Compare raw and processed signals and preserve the original.

## Key equations

`t_n = n/f_s`

`f_N = f_s/2`

`P_x = (1/N) Σ_{n=0}^{N-1} x[n]^2`

`SNR_{dB} = 10 log10(P_s/P_v)`

## Completion criteria

You should be able to explain sampling, Nyquist frequency, resampling, amplitude clipping, RMS, SNR, and why denoising can erase target events before we implement a preprocessing chain.
