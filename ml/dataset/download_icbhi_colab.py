"""Download and extract the official ICBHI archive in Colab/local runtime.

The archive contains research respiratory recordings and annotations. Keep it outside Git.
"""
from __future__ import annotations
import argparse
import hashlib
import shutil
import urllib.request
import zipfile
from pathlib import Path

URL = "https://bhichallenge.med.auth.gr/sites/default/files/ICBHI_final_database/ICBHI_final_database.zip"

def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", default="/content/breathmap_data/ICBHI")
    parser.add_argument("--keep-zip", action="store_true")
    args = parser.parse_args()
    root = Path(args.root).resolve()
    root.mkdir(parents=True, exist_ok=True)
    archive = root / "ICBHI_final_database.zip"
    extracted = root / "raw"
    if not archive.exists():
        print(f"Downloading official ICBHI archive to {archive}")
        request = urllib.request.Request(URL, headers={"User-Agent": "BreathMap-research-prototype"})
        with urllib.request.urlopen(request, timeout=120) as response, archive.open("wb") as out:
            shutil.copyfileobj(response, out)
    print("Archive bytes:", archive.stat().st_size)
    print("Archive SHA256:", sha256(archive))
    if not zipfile.is_zipfile(archive):
        raise RuntimeError("Downloaded file is not a valid ZIP. Check official download access.")
    with zipfile.ZipFile(archive) as zf:
        bad = zf.testzip()
        if bad:
            raise RuntimeError(f"Corrupt ZIP member: {bad}")
        # Reject path traversal entries before extraction.
        base = extracted.resolve()
        for member in zf.infolist():
            target = (base / member.filename).resolve()
            if target != base and base not in target.parents:
                raise RuntimeError(f"Unsafe archive path: {member.filename}")
        zf.extractall(extracted)
    wavs = list(extracted.rglob("*.wav")) + list(extracted.rglob("*.WAV"))
    annotations = list(extracted.rglob("*.txt")) + list(extracted.rglob("*.TXT"))
    print(f"Extracted WAV files: {len(wavs)}")
    print(f"Extracted TXT files: {len(annotations)}")
    if not wavs:
        raise RuntimeError("No WAV files found after extraction; inspect archive layout.")
    if not args.keep_zip:
        archive.unlink()
        print("Removed ZIP after successful extraction (raw WAV/TXT files retained).")
    print("Dataset location:", extracted)

if __name__ == "__main__":
    main()
