"""Forensic inventory of ICBHI WAV/TXT pairs; no audio is modified."""
from __future__ import annotations
import argparse
import csv
from collections import Counter, defaultdict
from pathlib import Path
import soundfile as sf

LABELS = {(0, 0): "normal_like", (1, 0): "crackle", (0, 1): "wheeze", (1, 1): "combined"}

def parse_annotations(path: Path):
    rows = []
    for line_no, line in enumerate(path.read_text().splitlines(), start=1):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        fields = line.split()
        if len(fields) != 4:
            raise ValueError(f"{path}:{line_no}: expected 4 columns, got {len(fields)}")
        start, end = float(fields[0]), float(fields[1])
        crackle, wheeze = int(fields[2]), int(fields[3])
        if start < 0 or end <= start:
            raise ValueError(f"{path}:{line_no}: invalid cycle interval {start}, {end}")
        if (crackle, wheeze) not in LABELS:
            raise ValueError(f"{path}:{line_no}: annotation flags must be 0/1")
        rows.append((start, end, crackle, wheeze, LABELS[(crackle, wheeze)]))
    return rows

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("root", help="Directory containing extracted ICBHI WAV/TXT files")
    parser.add_argument("--output", default="icbhi_audit")
    args = parser.parse_args()
    root = Path(args.root)
    wavs = sorted({*root.rglob("*.wav"), *root.rglob("*.WAV")})
    txts = sorted({*root.rglob("*.txt"), *root.rglob("*.TXT")})
    txt_by_stem = {p.stem: p for p in txts}
    wav_stems = {p.stem for p in wavs}
    missing_txt = sorted(wav_stems - set(txt_by_stem))
    orphan_txt = sorted(set(txt_by_stem) - wav_stems)
    class_counts, subject_counts, rates, channels = Counter(), Counter(), Counter(), Counter()
    durations, cycle_count, malformed = [], 0, []
    records = []
    for wav in wavs:
        parts = wav.stem.split("_")
        if len(parts) < 5 or not parts[0].isdigit():
            malformed.append(wav.name)
            continue
        subject = parts[0]
        info = sf.info(str(wav))
        duration = info.frames / info.samplerate
        annotation_path = txt_by_stem.get(wav.stem)
        cycles = parse_annotations(annotation_path) if annotation_path else []
        for start, end, c, w, label in cycles:
            if end > duration + 0.05:
                malformed.append(f"{wav.name}: annotation ends {end:.3f}s > audio {duration:.3f}s")
            class_counts[label] += 1
        cycle_count += len(cycles)
        subject_counts[subject] += 1
        rates[info.samplerate] += 1
        channels[info.channels] += 1
        durations.append(duration)
        records.append({
            "filename": wav.name, "subject_id": subject, "sample_rate": info.samplerate,
            "channels": info.channels, "frames": info.frames, "duration_seconds": round(duration, 6),
            "annotation_file": annotation_path.name if annotation_path else "",
            "cycle_count": len(cycles),
        })
    out = Path(args.output)
    out.mkdir(parents=True, exist_ok=True)
    with (out / "recordings.csv").open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(records[0]) if records else [])
        if records:
            writer.writeheader()
            writer.writerows(records)
    summary = [
        f"WAV files: {len(wavs)}", f"TXT files: {len(txts)}",
        f"WAV without TXT: {len(missing_txt)}", f"TXT without WAV: {len(orphan_txt)}",
        f"Subjects parsed: {len(subject_counts)}", f"Valid annotated cycles: {cycle_count}",
        f"Class counts: {dict(class_counts)}", f"Sample rates: {dict(rates)}",
        f"Channel counts: {dict(channels)}",
        f"Duration seconds: min={min(durations):.3f}, median={sorted(durations)[len(durations)//2]:.3f}, max={max(durations):.3f}" if durations else "Duration seconds: unavailable",
        f"Malformed names/intervals: {len(malformed)}",
    ]
    (out / "summary.txt").write_text("\n".join(summary) + "\n")
    (out / "issues.txt").write_text(
        "WAV without TXT:\n" + "\n".join(missing_txt) +
        "\n\nTXT without WAV:\n" + "\n".join(orphan_txt) +
        "\n\nMalformed:\n" + "\n".join(malformed) + "\n"
    )
    print("\n".join(summary))
    print("Audit outputs:", out.resolve())

if __name__ == "__main__":
    main()
