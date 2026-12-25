# BreathMap ML environment

## Colab target

Use the Colab 2026.10 runtime with a T4 GPU where available. The published runtime baseline is Python 3.13.18, NumPy 2.1.3 and PyTorch 2.11.0. Colab hardware allocation can vary; always inspect the actual session.

## Setup

1. In Colab select Runtime → Change runtime type → T4 GPU.
2. Run the first diagnostic cell before installing anything.
3. Install the pinned audio/science dependencies:

```bash
%pip install -r https://raw.githubusercontent.com/areendubey/breathmap/areen/ml-audio-pipeline/ml/requirements-colab.txt
```

4. Restart the runtime if pip requests it.
5. Run `python ml/environment_check.py` after cloning the repository, or run the diagnostic cell in the notebook.
6. Save the complete package report with every experiment.

Do not blindly reinstall PyTorch. Colab supplies a CUDA-enabled build; replacing it with an incompatible wheel can break GPU access. The exact installed Torch build and CUDA runtime must be recorded from the active session.

## Reproducibility

The requirements file pins direct scientific/audio dependencies. Colab's base image, NVIDIA driver and CUDA-enabled PyTorch are runtime-provided and must be recorded separately. This is a pinned Colab environment specification, not a claim that it has already been executed in the user's Colab session.
