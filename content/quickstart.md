# Quick start

The fastest path is an **offline evaluation** of the small synthetic fixture. It does not call an LLM or require an API key. Use Python 3.10 or newer and start from the [software repository](https://github.com/bondif/reqtest-llm-workbench), not this docs repository. The clone command below works once the software repository is publicly accessible; until then, use the existing local checkout.

## Install

```bash
git clone https://github.com/bondif/reqtest-llm-workbench.git
cd reqtest-llm-workbench
python -m pip install -e .
python -m reqtest --version
```

To run the package tests, install the optional development extra and execute pytest:

```bash
python -m pip install -e ".[dev]"
python -m pytest -q
```

The core package has no mandatory third party Python runtime dependencies. Parquet input needs the optional `data` extra. Some integration tests require external benchmark checkouts and are skipped when those checkouts are absent.

## Inspect a requirement dataset

```bash
reqtest inspect data/cache/req2test-demo.json --limit 4
```

The bundled demo has four original synthetic requirements. It is useful for the UI and command examples, but it is **not** a benchmark sample or evidence of test effectiveness.

## Evaluate a saved output

```bash
reqtest evaluate data/cache/mock_traceable.jsonl --out results/demo.evaluation.json
```

Open the JSON report to see its `summary`, per requirement `items`, and `metric_notes`. The metrics describe JSON structure, asserted fields, identifier agreement, evidence text overlap, and overlap with a dataset reference test when available. They do not execute generated source.

## Open the browser workbench

```bash
reqtest-ui
```

The local address is `http://127.0.0.1:8765`. Choose **Requirements** to inspect records, **Generate** to configure an inference run, and **Evaluation** to score or view saved outputs. Use `reqtest-ui --no-browser` when you prefer to open the address manually. The server binds to `127.0.0.1` by default.

## First real generation

Generation uses the configured Groq endpoint and reads `GROQ_API_KEY` from the environment. Set the variable in your shell without putting the key in a command argument, notebook, or checked in file. Then run a small sample:

```bash
reqtest generate data/cache/req2test-demo.json \
  --strategy traceable --language java \
  --model openai/gpt-oss-20b \
  --base-url https://api.groq.com/openai/v1 \
  --limit 1 --out results/first-run.jsonl
reqtest evaluate results/first-run.jsonl --out results/first-run.evaluation.json
```

Generation is optional for readers who only want to inspect the saved studies. Saved outputs are nondeterministic across calls even with temperature zero. Record the model, prompt digest, input version, and generated artifact when reporting a new run.

## Next steps

Read the [browser guide](interface.md) or [CLI guide](cli.md) for detailed controls. The [data guide](data.md) explains the JSONL record and output schema. The [saved study map](studies.md) points to the protocols and raw artifacts used in the paper.
