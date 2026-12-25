"""Print and validate the runtime used for BreathMap experiments."""
from __future__ import annotations
import importlib.metadata as md
import platform
import sys

PACKAGES = ("numpy", "scipy", "pandas", "scikit-learn", "librosa",
            "soundfile", "soxr", "PyYAML", "joblib", "matplotlib")

def main() -> None:
    print("Python:", sys.version.replace("\\n", " "))
    print("Platform:", platform.platform())
    for name in PACKAGES:
        try:
            print(f"{name}: {md.version(name)}")
        except md.PackageNotFoundError:
            print(f"{name}: NOT INSTALLED")
    try:
        import torch
        print("torch:", torch.__version__)
        print("torch CUDA build:", torch.version.cuda)
        print("CUDA available:", torch.cuda.is_available())
        if torch.cuda.is_available():
            print("GPU:", torch.cuda.get_device_name(0))
            print("Compute capability:", torch.cuda.get_device_capability(0))
    except ImportError:
        print("torch: NOT INSTALLED")

if __name__ == "__main__":
    main()
