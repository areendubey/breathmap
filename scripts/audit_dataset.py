"""Print a basic annotation-table audit."""
import argparse
from breathmap.data.icbhi import load_annotation_table, add_project_labels

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("annotations", help="Prepared annotation CSV")
    args = parser.parse_args()
    frame = add_project_labels(load_annotation_table(args.annotations))
    print(f"rows: {len(frame)}")
    print(f"subjects: {frame.subject_id.nunique()}")
    print(frame.label.value_counts(dropna=False).to_string())

if __name__ == "__main__": main()
