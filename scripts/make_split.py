"""Create a deterministic subject-disjoint split manifest."""
import argparse, json
from pathlib import Path
from breathmap.data.icbhi import load_annotation_table
from breathmap.data.splits import subject_level_split

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("annotations")
    parser.add_argument("--output", default="data/processed/split_manifest.json")
    parser.add_argument("--test-size", type=float, default=0.2)
    args = parser.parse_args()
    frame = load_annotation_table(args.annotations).reset_index(drop=True)
    train, test = subject_level_split(frame.subject_id.astype(str).tolist(), args.test_size)
    manifest = {"train_rows": train.tolist(), "test_rows": test.tolist(), "train_subjects": sorted(frame.iloc[train].subject_id.astype(str).unique().tolist()), "test_subjects": sorted(frame.iloc[test].subject_id.astype(str).unique().tolist())}
    assert set(manifest["train_subjects"]).isdisjoint(manifest["test_subjects"])
    path = Path(args.output); path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(manifest, indent=2) + "\n")
    print(f"Wrote subject-disjoint split manifest: {path}")

if __name__ == "__main__": main()
