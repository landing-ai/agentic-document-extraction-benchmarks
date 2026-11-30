# Agentic Document Extraction Benchmarks

**Reproducible results for LandingAI [Agentic Document Extraction (ADE)](https://landing.ai/agentic-document-extraction) on public document AI benchmarks published by others.**

This repository reports how ADE performs on third-party benchmarks for AI document processing (also called intelligent document processing, or IDP). These benchmarks cover document question answering, structured field extraction, long-array extraction, table extraction and document parsing. Every number here was produced by LandingAI using the code, configuration, and ADE version recorded alongside it. Each run is dated and kept, so you can see how results change over time.

> **Scope:** This is a single-vendor results repository, not an independent leaderboard. Where we show other systems' scores, they come from the benchmark authors' published leaderboard or paper, with a source link and retrieval date. We did not run those systems ourselves.

## Latest results

| Benchmark | Task | Metric | ADE score | ADE version | Run date | Details |
|---|---|---|---|---|---|---|
| [DocVQA](benchmarks/docvqa/) (validation) | Document visual question answering | Exact-match accuracy | **98.82%** (99.156% excl. 18 dataset issues; ANLS 0.991) | DPT-2 + Claude Sonnet 4.5 for QA | 2025-11-09 | [README](benchmarks/docvqa/README.md) |
| [ExtractBench](benchmarks/extractbench/) (LlamaIndex) | Schema-guided extraction | Value F1 | **94.11** (word grounding F1 66.14) | DPT-3 Pro + extract-20261111 | 2026-11-20 | [README](benchmarks/extractbench/README.md) |
| [LongArray-Extract](benchmarks/longarray-extract/) (Extend) | Long-array extraction | Mean per-document accuracy | **99.04%** (45/45 completed) | DPT-3 Pro + extract-20261111 | 2026-11-23 | [README](benchmarks/longarray-extract/README.md) |
| [PulseBench-Tab](benchmarks/pulsebench-tab/) (Pulse) | Table extraction | T-LAG, samples with a table | **78.6** (coverage 84.2%; 66.2 with missing as 0) | DPT-3 Pro (dpt-3-pro-20261111) | 2026-11-24 | [README](benchmarks/pulsebench-tab/README.md) |
| [RealDocBench](benchmarks/realdocbench/) (Extend) | Document parsing (QA over parser output) | Field-level accuracy | **90.7%** (84.1% per question) | DPT-3 Pro (dpt-3-pro-20261111) | 2026-11-28 | [README](benchmarks/realdocbench/README.md) |

The machine-readable version of this table is in [`results.csv`](results.csv). The full history of runs is in [`CHANGELOG.md`](CHANGELOG.md).

## How to read these results

- **LandingAI results** were run by us and can be reproduced with the code in this repo. Per-sample predictions are published next to every summary score.
- **Published results for reference**, in each benchmark's README, are copied from the cited source as reported there. Differences in setup, such as data split, prompting, or post-processing, may limit direct comparison.
- We publish every run, including runs where scores went down.

See [`METHODOLOGY.md`](METHODOLOGY.md) for how runs are configured, which metrics are used, and what counts as a reportable result.

## Repository layout

```
.
├── README.md            # this page: what the repo is and latest results
├── METHODOLOGY.md       # ADE version/config, metrics, how runs are done
├── results.csv          # machine-readable summary across benchmarks
├── CHANGELOG.md         # dated record of every run
├── CITATION.cff         # how to cite this repository
├── harness/             # shared runner and metric code
└── benchmarks/
    ├── docvqa/
    │   ├── README.md        # benchmark description, results, reproduction steps
    │   ├── config.yaml
    │   ├── download_data.py # pulls from the official source; no data is committed
    │   └── results/YYYY-MM/ # summary.json + predictions.jsonl per run
    ├── extractbench/
    │   └── ...
    ├── longarray-extract/
    │   └── ...
    ├── pulsebench-tab/
    │   └── ...
    └── realdocbench/
        └── ...
```

## Reproducing a result

```bash
git clone https://github.com/landing-ai/agentic-document-extraction-benchmarks.git
cd agentic-document-extraction-benchmarks
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

export ADE_API_KEY=...   # your LandingAI API key, never commit it

python benchmarks/docvqa/download_data.py
python -m harness.run --benchmark docvqa
```

Each benchmark's README lists its exact reproduction steps and the config used for the published run.

## Citing

If you reference these results, please cite this repository (see [`CITATION.cff`](CITATION.cff)) and the original benchmark papers linked in each benchmark's README.

## License

Code and results in this repository are released under the [Apache License 2.0](LICENSE). The benchmark datasets are **not** redistributed here and remain under their original licenses; the download scripts fetch them from the official sources.
