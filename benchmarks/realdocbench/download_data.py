"""Download RealDocBench (Extend) at the pinned dataset revision, plus Extend's harness at the
pinned commit. Nothing from the benchmark is committed to this repo.

Usage: python benchmarks/realdocbench/download_data.py
Writes data/realdocbench/:
  dataset/   the Hugging Face dataset snapshot (PDFs and the QA bank), as published
  harness/   extend-hq/realdoc-bench at the pinned commit
  REVISION
"""
import subprocess
from pathlib import Path

from huggingface_hub import snapshot_download

ROOT = Path(__file__).resolve().parents[2]
DATASET = "Extend-AI/RealDoc-Bench"
REVISION = "08dde9d20d844943fc328b161f9d332c7e8bdee4"
HARNESS = "https://github.com/extend-hq/realdoc-bench.git"
HARNESS_COMMIT = "9a352990ec675405c021d01eee27322e3ba726bc"


def main() -> None:
    out = ROOT / "data" / "realdocbench"
    out.mkdir(parents=True, exist_ok=True)
    snapshot_download(repo_id=DATASET, repo_type="dataset", revision=REVISION, local_dir=out / "dataset")
    harness = out / "harness"
    if not harness.exists():
        subprocess.run(["git", "clone", "--quiet", HARNESS, str(harness)], check=True)
    subprocess.run(["git", "-C", str(harness), "checkout", "--quiet", HARNESS_COMMIT], check=True)
    (out / "REVISION").write_text(f"dataset {REVISION}\nharness {HARNESS_COMMIT}\n")
    print(f"dataset and harness -> {out}")


if __name__ == "__main__":
    main()
