# RealDocBench run 2026-11-28: method

## What the benchmark measures
RealDocBench (QA track) gives each of 581 documents to a parser, then asks Gemini 3 Flash 1,356 questions about each document using only the parser's markdown. Each question asks for one or more values; every value is a field and is scored on its own against the answer key (3,742 fields). The headline metric is field-level accuracy: the share of fields answered correctly. Question-level accuracy counts a question only when all its fields are right.

## Versions
- Dataset: Hugging Face `Extend-AI/RealDoc-Bench`, revision `08dde9d20d844943fc328b161f9d332c7e8bdee4`.
- Harness: `extend-hq/realdoc-bench` at commit `9a35299` (`realdoc-bench evaluate parse`, then `realdoc-bench evaluate score`).
- System: ADE v2 Parse Jobs, model `dpt-3-pro-20261111`, standard tier, default options, production API, `landingai-ade` Python SDK 1.18.1.
- Scorer model: `gemini-3-flash-preview`, Extend's system prompt and question templates.

## Parser adapter
[`landingai_ade.py`](landingai_ade.py) registers a `landingai_ade` parser in the harness. For each PDF it creates a parse job with the dated model and the standard tier, polls until the job completes, and returns the job's markdown unchanged. It also saves the complete job response for each document. Credits are converted to dollars at the $0.01 list price. To use it, copy it to `realdoc_bench/evaluate/parsers/landingai_ade.py`, import it in `realdoc_bench/evaluate/parsers/__init__.py`, add `landingai_ade: {unit: credits, usd_per_credit: 0.010}` to `realdoc_bench/shared/pricing/catalog.yaml`, install `landingai-ade` and set `ADE_API_KEY`.

## Scoring route
We called the scorer model through LandingAI's internal model gateway instead of the public Gemini API. The request carries the same model, the harness's system prompt and question prompt, temperature 0, a limit of 8,192 output tokens and JSON output. Extend's request sets no thinking level, so Gemini 3 uses its default (high); we set high explicitly. One local difference: an answer cut off at the token limit is recorded as an error, so it can be identified. Answer matching is the harness's own code, unchanged.

The exact change to the harness's `score.py` is published as [`score_route.patch`](score_route.patch) (it applies to commit `9a35299`); only the gateway's internal URL is replaced with a placeholder. The gateway is LandingAI-internal, so this route cannot be rerun outside LandingAI.

## Reproducibility
- **Parsing** is reproducible with a LandingAI API key and the adapter. The predictions the scorer read are published in `predictions/`.
- **Scoring** through the public Gemini API (the harness unchanged, with a Gemini key) uses the same model, prompts and generation settings, but it is a different route and individual scorer answers can differ. We have not scored through the public route. Extend reports that reruns move scores by about a point. Every scorer answer from our run is in `scorer_answers.jsonl`, so each judgment can be checked against the answer key.
- **The scorer cut-off** is recorded as an error only by our patch. Through the public route a cut-off answer is usually not valid JSON and is scored as no answer.

## Counting
- **Failed pages:** for 7 single-page real-estate documents (`mortgage_34`, `mortgage_36`, `mortgage_135`, `mortgage_136`, `mortgage_165`, `mortgage_202`, `mortgage_222`) the parse job completed after about 10 minutes with the page marked as failed, no content and no credits billed. We retried these 7 once on 2026-11-29 and got the same result. Their 13 questions (49 fields) are scored like any other: the scorer receives the empty markdown, and 8 fields whose expected answer is blank are scored correct. Without these 7 documents, field-level accuracy would be 91.7%.
- **Scorer cut-off:** for `supply_chain_q227` (12 fields) the scorer's answer was cut off at the 8,192-token limit on three attempts. We count its fields as wrong. The harness's report command leaves errored questions out of its totals, which would give 91.0%.
- No other question or document was re-run, and nothing was tuned.

## Signatures
ADE marks each signature with a tag such as `[signature]` and does not transcribe the name written in it. This is the product's intended behaviour: customers use it to check whether a document is signed. Some RealDocBench questions ask for the names on signature lines; on those, ADE's markdown contains the tag and the scorer cannot give the name. These are scored as misses and counted.

## Job IDs
Each ADE markdown ends with a comment carrying the parse job id. In `predictions/` and `raw_responses.jsonl.gz` it is replaced with `parse-xxxxxxxxxxxxxxxxxxxxxxxxxx`, and the `job_id` and `org_id` fields in the raw responses with `<job_id>` and `<org_id>`. Nothing else is changed. The scorer ignores the comment.
