"""Optional CPU-only source acquisition; not part of the original executed notebooks."""
from pathlib import Path
from datetime import datetime, timezone
import argparse
import json
from huggingface_hub import hf_hub_download


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workspace", required=True, type=Path,
                        help="Parent of amazon_grocery_off data directory")
    args = parser.parse_args()
    repo = Path(__file__).resolve().parents[1]
    root = args.workspace.expanduser().resolve() / "amazon_grocery_off"
    home = Path.home() / "amazon_grocery_off"
    snapshots = json.loads((repo / "configs/source_manifest.json").read_text())
    report = json.loads((repo / "configs/setup_report.json").read_text())
    manifest_path = root / "data/raw/source_manifest.json"
    report_path = home / "configs/setup_report.json"
    # Never overwrite existing research checkpoints or archived inputs.
    for path in (manifest_path, report_path):
        if path.exists():
            raise FileExistsError(f"Existing runtime checkpoint: {path}")
    fresh = []
    for item in snapshots:
        folder = root / "data/raw" / item["name"]
        p = Path(hf_hub_download(repo_id=item["repo_id"],
                                 filename=item["filename"],
                                 revision=item["revision"],
                                 repo_type="dataset", local_dir=folder)).resolve()
        if p.stat().st_size != item["size_bytes"]:
            raise ValueError(f"Size mismatch: {p}")
        fresh.append({**item, "local_path": str(p),
                      "acquired_at": datetime.now(timezone.utc).isoformat()})
    # Carry the original population audit forward only after size checks.
    # Notebook 02 checks source sizes and OFF population before processing.
    report["sources"] = fresh
    report["reproduction_note"] = "Original audited population counts; local paths and acquisition times updated after pinned-file size verification."
    for path, obj in ((manifest_path, fresh), (report_path, report)):
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("x", encoding="utf-8") as f:
            json.dump(obj, f, indent=2)
        print(path)


if __name__ == "__main__":
    main()
