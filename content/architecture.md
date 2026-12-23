# Architecture

ReqTest is a Python package with a standard library core. It deliberately separates the model call from data loading, prompt construction, saved artifacts, and scoring. This makes it possible to evaluate old outputs without another call and to inspect which layer produced a failure.

```text
Requirement file
  → normalization and stable IDs
  → optional duplicate resistant split
  → prompt strategy and optional training retrieval
  → inference endpoint
  → saved JSONL output and provenance
  → offline structural report
  → optional benchmark execution on unchanged service
  → mutant outcomes and paired analysis
```

The browser workbench calls the same package commands in local jobs. It does not contain a separate scoring algorithm.

## Package map

| Module | Responsibility |
| --- | --- |
| `reqtest.data` | Stream JSON, JSONL, CSV, and optional Parquet; normalize requirements; derive IDs; split by normalized text. |
| `reqtest.prompts` | Define output schema and build prompts for each condition. |
| `reqtest.retrieval` | Lexical BM25 retrieval for the RAG condition. |
| `reqtest.llm` | Call an OpenAI compatible chat completions endpoint and record response metadata. |
| `reqtest.generate` | Orchestrate per requirement generation, prompt digests, retrieved IDs, and saved rows. |
| `reqtest.metrics` | Score structural properties of one generated response. |
| `reqtest.evaluation` | Aggregate offline scores, write reports, and compare paired reports. |
| `reqtest.restestbench` | Implement the external benchmark's test generator interface. |
| `reqtest.api_contract` | Retrieve and lint relevant OpenAPI operations. |
| `reqtest.fallback` | Select previously generated suites using reference service results only. |
| `reqtest.human` | Prepare blinded human review sheets and analyze ratings. |
| `reqtest.alloy` | Validate and generate Alloy instance test artifacts. |
| `reqtest.ui` and `reqtest.web` | Serve the local application and handle Requirements, Generate, and Evaluation interactions. |
| `reqtest.cli` | Parse command line options and coordinate workflows. |

## Boundaries between components

The data loader requires only a nonempty requirement string. It preserves additional source fields so that the evaluator can use a dataset reference test when available. The prompt layer receives the requirement, ID, target language, strategy, and optional retrieval examples. The inference layer returns raw text and metadata. A generation record stores these without silently replacing a failed response with a fabricated test.

The offline evaluator parses the raw response and records warnings. It can extract JSON wrapped in surrounding text, but records that fallback as a warning. This layer checks schema and lexical properties only. Behavioral claims require a separate executable benchmark runner and a defined reference service. The RESTestBench adapter is intentionally an integration boundary: its external runner owns service setup, test execution, and mutant application.

## Reliability and provenance

Saved outputs contain the prompt digest and retrieved example IDs; benchmark studies also retain input identities, model settings, generated test source, execution logs, and analysis files. The evidence matrix script hashes twelve source files and checks cross file counts. These records support an audit of the reported result, but do not make model generation bit reproducible. Even with the same nominal settings, provider output can vary.

When a strict JSON schema request is rejected by the provider, the generation path can retry once in JSON object mode and then once with an unconstrained response format for the specific validation error. Metadata records the fallback mode. The offline evaluator still validates the returned content independently. This behavior prevents a provider formatting failure from being mistaken for a successful structured result.

## Extension points

New datasets can be normalized into records with `id`, `requirement`, and optional reference fields. New prompt conditions should preserve condition labels, raw outputs, and prompt digests. New benchmark adapters should expose the unchanged service gate and per requirement fault set explicitly. Avoid changing scoring denominators without a new protocol and report schema; otherwise results from different studies can appear comparable when they are not.

## Diagnostic extension

The diagnostics module inspects Python source and classifies saved pytest reports. The prospective runner pairs it with collection and execution-line tracing, frozen service variants, and per-suite JSON records. See [Diagnostic protocol](diagnostics.md).
