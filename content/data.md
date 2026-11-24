# Data and artifacts

ReqTest keeps input records, model outputs, offline reports, and executable benchmark artifacts separate. This page gives minimal schemas and the provenance checks needed to interpret them. Paths below are relative to the **software repository**.

## Requirement inputs

The loader accepts `.jsonl`, `.ndjson`, `.json`, `.csv`, and optionally `.parquet` or `.pq`. JSON may be a list or an object with a `data` list. Every usable row needs a nonempty `requirement` field; `requirements` is accepted as an alias. An `id` is retained if present. Otherwise, a short SHA 256 digest of the requirement and row position supplies one. Other fields are preserved.

```json
{"id":"R-17","requirement":"Deleting an unknown task returns status 404.","reference_test":"..."}
```

For Req2Test reference overlap, the loader looks for language specific fields: `unittest_java`, `unittest_php`, `unittest_js`, or `unittest_csharp`; it falls back to `reference_test`. The target languages are Java, PHP, TypeScript, and C#. The reference test is used for a lexical proxy, not as proof that generated code is correct.

## Split behavior and leakage

The split hashes a case folded, whitespace normalized requirement together with a seed. Exact normalized duplicates stay in the same partition. This guards against one simple form of leakage, but it does not identify semantically equivalent paraphrases. Before using RAG, inspect the training corpus for repeated intents, copied reference tests, or near duplicates of the evaluation set. A saved holdout identity and corpus digest are needed to make a comparison reviewable.

## Generation JSONL

Each line in a generation file is one JSON object. The main fields are:

| Field | Meaning |
| --- | --- |
| `id`, `requirement` | Input identity and text. |
| `language`, `strategy` | Requested generation condition. |
| `raw_output` | Unedited model response string. |
| `reference_test` | Dataset reference when available. |
| `meta` | Provider response metadata, token usage, latency, and retry details when present. |
| `retrieved_ids` | IDs of retrieval examples supplied to the prompt. |
| `prompt_sha256` | Digest of the exact constructed prompt. |

The intended `raw_output` JSON has `requirement_id`, `generated_test_code`, `test_cases`, and `assumptions`. Each test case should carry its own requirement ID, name, scenario, preconditions, steps, expected result, assertion, and evidence. The schema does not guarantee that an assertion is correct or executable.

## Offline report

`reqtest evaluate` writes a JSON object with `schema_version`, `created_utc`, `metadata`, `summary`, `items`, and `metric_notes`. Every `items` entry contains the original generation row plus its `metrics`. The summary is an arithmetic mean over items, including invalid outputs as zero for the affected measures. Keep the raw JSONL file when sharing the report; a summary alone cannot explain why a case failed.

`reqtest compare` aligns reports by shared item IDs. It computes metric differences as **B minus A** and resamples paired IDs. Do not compare reports whose IDs refer to different requirements, even if the string IDs happen to match.

## Executable study artifacts

The RESTestBench studies preserve generated pytest files, unchanged service validation, mutant outcomes, and comparison summaries. RAITG studies preserve suites and per requirement metrics. Their score denominators differ, and they are not interchangeable with offline structural reports. The [study map](studies.md) links the specific protocols and results. The [failure analysis](review.md) traces three cases to saved source and outcome files.

## Provenance checklist

For a new study, retain the software commit, source dataset revision or digest, exact requirement IDs, train and evaluation split, model identifier, endpoint, temperature, prompt digest, generated source, execution environment, benchmark revision, mutant manifest, and analysis script. Report exclusions and protocol changes with dates and reasons. Avoid putting API keys or local credentials in any saved artifact.
