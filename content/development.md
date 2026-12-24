# Development and maintenance

This page is for maintainers of ReqTest and the separate documentation repository. The software and docs have different release cycles. Keep claims synchronized with the software commit cited at the top of every page.

## Software checkout

Use Python 3.10 or newer. Install the software in editable mode with the development extra, then run the relevant checks:

```bash
python -m pip install -e ".[dev]"
python -m pytest -q
python -m reqtest --help
python evaluation/build_evidence_matrix.py --check
```

At the documentation baseline, the package suite completed with 110 passed and 6 skipped tests. The skips include tests requiring external benchmark checkouts. A local test count is a build check, not a claim of full benchmark reproducibility.

## Code organization and change discipline

The `reqtest/` package owns implementation; `tests/` covers core and UI behaviors; `evaluation/` stores protocols and analysis scripts; `results/` stores selected saved outcomes; `integrations/` stores benchmark wrappers. If a generated output schema changes, update the prompt schema, the offline evaluator, the JSONL guide, and tests together. If a study metric changes, retain the original report, document the correction and its denominator, and rebuild the evidence matrix. Do not overwrite a protocol after seeing outcomes without recording the amendment.

For a new adapter, test path validation, reference service execution, skip handling, timeout behavior, mutant isolation, and missing artifact detection. Include a small example where the mutant violates the requirement unambiguously. Keep model calls out of ordinary unit tests; use saved fixtures or a fake inference client.

## Documentation source

The docs source is in `content/*.md`. `build.py` renders each chapter through the pinned Python Markdown package and writes dependency free HTML to `site/`. Shared styling and search behavior live in `assets/`. The committed `site/` directory is a reviewable snapshot and the same output used by GitHub Pages.

```bash
python -m pip install -r requirements.txt
python build.py
python build.py --check
python -m http.server 8000 --directory site
```

Open `http://127.0.0.1:8000` to inspect navigation, code blocks, tables, and screenshots. The builder verifies local links and checks that generated files match the sources. Search is client side and uses a generated JSON index; it does not transmit queries to a server.

## GitHub Pages release

This documentation repository has its own Git history. Create its GitHub remote when ready, push `main`, and choose **GitHub Actions** as the Pages build source in repository settings. `.github/workflows/pages.yml` installs the pinned renderer, builds the static site, and deploys `site/`. Relative links work under a project path, so no final URL is needed in source. After deployment, verify the live Pages URL and then add it to the software README and the manuscript. Those cross repository updates are intentionally deferred until the URL exists.

## Content review checklist

Confirm every command against `reqtest --help` at the pinned software revision. Check that screenshots still represent the current UI. Verify citations and study numbers against saved artifacts, not only prose summaries. Keep the limitation that structural and executable results come from different corpora visible near any summary table. Do not include API keys, local user paths, raw private data, or the paper source in this documentation repository.

## Verify diagnostic artifacts

~~~bash
python evaluation/audit_legacy_diagnostics.py --check
python evaluation/prospective/verify_artifacts.py --out results/prospective-diagnostic --check
python evaluation/prospective/analyze.py --out results/prospective-diagnostic
python evaluation/prospective/analyze_followup.py --parent results/prospective-diagnostic
~~~

Use a fresh output directory for new generated runs. Offline analysis uses no provider key.

## Working with the archive

The [reproduction map](https://github.com/bondif/reqtest-llm-workbench/blob/9c6fdeb26e25124ac445dd2778135e8c16b0febc/REPRODUCIBILITY.md) lists the offline commands and inputs for each analysis. The saved logs use relative paths. For the original automated classification inputs, use the snapshot linked in that map. Service replay uses saved tests in an isolated container. Only generating fresh outputs requires a model endpoint.

## Supplementary evidence reconstruction

From the main source repository, verify the supplementary artifact and regenerate the numerical rows of Tables 3 through 8, Tables S1 through S4 and both figure sources:

~~~bash
python evaluation/prospective/verify_artifacts.py --out results/supplementary-evidence --check
python evaluation/prospective/extension_analysis.py --out results/extensions/analysis.json
python evaluation/prospective/verify_artifacts.py --out results/extensions --check
python evaluation/prospective/scoring_sensitivity.py --out results/scoring-sensitivity/summary.json
python evaluation/prospective/verify_artifacts.py --out results/scoring-sensitivity --check
python evaluation/prospective/candidate_limits.py --out results/candidate-analysis
python evaluation/prospective/verify_artifacts.py --out results/candidate-analysis --check
python evaluation/rebuild_paper_artifacts.py --out results/supplementary-evidence/paper-artifacts
~~~

The complete [guide](https://github.com/bondif/reqtest-llm-workbench/blob/9c6fdeb26e25124ac445dd2778135e8c16b0febc/results/supplementary-evidence/README.md) specifies the archived input for each table, the optional analysis dependencies, replay steps and exact Mermaid JS hash. Table 1 compares protocols qualitatively. Table 2 describes the reference decisions. Table 5 and the Qwen panel of Table 6 use candidate-analysis/summary.json. The third panel of Table 5 reads the thresholds by service and the 32 paired omissions from `business.threshold_sensitivity`. The third panel of Table 6 gets the service totals from `scoring-sensitivity/summary.json`. The candidate analysis also records variation across calls and the weights at which prompt scores tie. Supplementary Tables S1 through S4 cover RAITG, Req2Test and original cells by model and wording. Table 8 is derived from cluster_sensitivity.json, which cluster_sensitivity.py regenerates from the prospective archive.
