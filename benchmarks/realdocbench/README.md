# RealDocBench: LandingAI ADE results

[RealDocBench](https://github.com/extend-hq/realdoc-bench) is a document-parsing benchmark published by Extend: 581 real-world documents from financial services, healthcare, real estate and logistics, with 1,356 questions that each have one verifiable answer. A parser turns each document into markdown; Gemini 3 Flash answers every question using only that markdown; each expected value (field) is scored against the answer key. The headline metric is field-level accuracy over 3,742 fields. Extend keeps a leaderboard at https://www.extend.ai/resources/realdocbench.

## Results (run 2026-11-28)

LandingAI Agentic Document Extraction (ADE) Parse, model `dpt-3-pro-20261111`, Parse Jobs API, standard tier, default options. All 581 documents, one pass, scored with Extend's harness, answer key and scorer prompt.

| | Score |
|---|---:|
| **Field-level accuracy (the leaderboard metric)** | **90.7%** (3,395 of 3,742) |
| Question-level accuracy (every field right) | 84.1% (1,141 of 1,356) |

| Industry (dataset domain) | Questions | Fields | Field-level accuracy | Question-level accuracy |
|---|---:|---:|---:|---:|
| Financial services (`finance`) | 378 | 703 | 88.2% | 81.7% |
| Healthcare (`medical_healthcare`) | 181 | 322 | 86.3% | 81.8% |
| Real estate (`mortgage`) | 478 | 1,502 | 91.1% | 86.2% |
| Logistics (`supply_chain`) | 319 | 1,215 | 92.8% | 85.3% |

- **Failed pages:** for 7 single-page real-estate documents, ADE returned the page as failed with no content (no credits billed). A retry on 2026-11-29 gave the same result. Their 13 questions (49 fields) are counted; without them field-level accuracy would be 91.7%.
- **Scorer cut-off:** one question's scorer answer (`supply_chain_q227`, 12 fields) was cut off at the harness's 8,192-token limit; it is counted as wrong. Extend's report command leaves it out, which gives 91.0%.
- **Signatures:** ADE tags signatures (`[signature]`) and does not transcribe the names in them, by design. Questions that ask for the names on signature lines are scored as misses and counted.
- **Scoring route:** we called Gemini 3 Flash through LandingAI's internal model gateway with the harness's model, prompts and settings. Details in [`METHOD.md`](results/2026-11/code/METHOD.md).
- **Run:** parsing 32 minutes, 0 API errors, 882.4 credits ($8.82 at list price, $0.0152 per page), median 17.2 s per document.

## Method

The full method is in [`results/2026-11/code/METHOD.md`](results/2026-11/code/METHOD.md). In short:
- **Dataset:** Hugging Face `Extend-AI/RealDoc-Bench`, revision `08dde9d20d844943fc328b161f9d332c7e8bdee4`.
- **Harness:** [extend-hq/realdoc-bench](https://github.com/extend-hq/realdoc-bench) at commit `9a35299`, with our parser adapter [`landingai_ade.py`](results/2026-11/code/landingai_ade.py).
- **Prediction:** the parse job's markdown, unchanged. No cleaning, no tuning, one pass.

## Files

Everything from the run is in [`results/2026-11/`](results/2026-11/). Internal job and organization IDs are replaced with placeholders; nothing else is changed.

| Path | Contents |
|---|---|
| `summary.json` | Headline scores, per-industry results and counting notes |
| `per_question.csv` | Fields, fields correct and question result for each of the 1,356 questions |
| `scorer_answers.jsonl` | The scorer's answer and per-field match for each question |
| `logs.jsonl` | One line per document: model version reported by the API, tier, pages, credits, failed pages, latency, markdown size |
| `manifest.json` | Run record: dataset revision, harness commit, local changes, model, API, tier, procedure, environment, times, outcome, code checksum |
| `predictions/<doc>.md` | ADE's markdown for each of the 581 documents (what the scorer reads) |
| `raw_responses.jsonl.gz` | The complete ADE response for all 581 documents: markdown, metadata (model version, credits, failed pages) and the `structure` tree with block and word bounding boxes |
| `retry_responses.jsonl.gz` | The complete responses from the 2026-11-29 retry of the 7 documents with a failed page (same result; not used in scoring) |
| `code/` | `landingai_ade.py` (harness adapter) and `METHOD.md` |

## Reproduce

```bash
pip install -r requirements.txt huggingface_hub
python benchmarks/realdocbench/download_data.py     # pinned dataset + harness -> data/realdocbench/
```

Then, in `data/realdocbench/harness`, add the adapter as described in `METHOD.md`, set `ADE_API_KEY` to your LandingAI API key (never commit it) and a Gemini key as the harness's README describes, and run `realdoc-bench evaluate download`, `realdoc-bench evaluate parse -p landingai_ade` and `realdoc-bench evaluate score -p landingai_ade`. To re-score the published predictions without calling ADE, copy `predictions/*.md` to `<run-dir>/parses/landingai_ade/` before running `evaluate score` (the scorer reads the markdown files).

## Dataset and license

The dataset is not redistributed here; `download_data.py` fetches it from Hugging Face at the pinned revision. Extend publishes the QA bank and answer key under CC BY 4.0; the PDFs are not covered by that license. The prediction files and raw responses contain text that ADE read from the benchmark's documents.
