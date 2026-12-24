# Command line

The installed commands are `reqtest` and `reqtest-ui`. Run `reqtest --help` or `reqtest <command> --help` for the exact options of your installed revision. The examples below describe version 0.2.0. Commands are shown from the software repository root, so relative paths resolve there.

## Core workflow

```bash
reqtest inspect data/cache/req2test-demo.json --limit 4
reqtest split path/to/requirements.jsonl --seed 42 --test-fraction 0.2 --out results/split
reqtest generate results/split/test.jsonl --strategy traceable \
  --language java --model openai/gpt-oss-20b \
  --base-url https://api.groq.com/openai/v1 --limit 20 \
  --out results/traceable.jsonl
reqtest evaluate results/traceable.jsonl --out results/traceable.evaluation.json
```

`split` groups exact duplicates after case folding and whitespace normalization. Keep a retrieval corpus in the training partition and keep evaluation records out of it. `generate` writes one JSONL row per requirement. `evaluate` makes no model call.

## Paired comparison

```bash
reqtest compare results/basic.evaluation.json \
  results/traceable.evaluation.json --bootstrap 5000 \
  --out results/basic-vs-traceable.json
```

The comparator aligns rows by shared `id`. It reports **report B minus report A** for each common numeric metric, with a descriptive paired percentile bootstrap interval. Check that the two reports use the same requirement IDs and reference fields. The interval does not correct for repeated prompt selection or multiple metrics.

## Benchmark command

`reqtest benchmark` partitions a dataset, selects a holdout, runs requested strategies, and saves per arm outputs and evaluations. The `--resume` option reuses compatible completed arms. The `--retrieval-corpus-size` option limits the training examples searched by RAG; zero uses all eligible training records. `--limit 0` uses all held out requirements. Freeze the seed, sample, model, endpoint, and strategies before generation for a confirmatory comparison.

```bash
reqtest benchmark path/to/requirements.jsonl \
  --language java --strategies basic traceable rag \
  --model openai/gpt-oss-20b \
  --base-url https://api.groq.com/openai/v1 \
  --limit 40 --seed 42 --out results/study-a
```

This command requires an inference key. Do not interpret offline structural scores as executable test success.

## Human review helpers

`annotation-template` combines one or more output files into a blinded review sheet and writes a separate key. `analyze-reviews` summarizes submitted ratings and agreement. Store the key apart from the reviewers' sheet until ratings are complete. An LLM rating is not a substitute for independent human oracle review.

## Executable API helpers

| Command | Use |
| --- | --- |
| `lint-contract REQUIREMENT SOURCE` | Flag obvious mismatches between generated source and an embedded OpenAPI contract. It is a preflight check, not semantic validation. |
| `select-fallback` | Choose between saved traceable and contract suites using success on the unchanged service. |
| `select-portfolio` | Choose the first reference valid suite from ordered saved RESTestBench runs. Supply `--run` more than once. |
| `alloy-generate` | Produce requirement linked Alloy instance tests from a prepared JSON dataset. It is a separate experimental path. |

Neither selector sees mutant outcomes during selection. This avoids directly choosing a suite because it detects the evaluation mutants. The benchmark adapter and its runner are documented in [Benchmark adapters](benchmarks.md).

## Secrets and operational checks

Prefer the `GROQ_API_KEY` environment variable over the `--api-key` option, which can reveal a key in process listings or command history. The CLI offers a bounded inference guard for supported Groq models. Run `reqtest budget --help` to inspect its operational controls. Keep credentials out of saved artifacts and version control.

## Source and runtime diagnostics

Use reqtest diagnose with a source path, optional requirement ID, and a paired pytest-output log and return code. The optional strict flag on select-fallback and select-portfolio requires actual passing-test evidence. See [Diagnostic protocol](diagnostics.md).
