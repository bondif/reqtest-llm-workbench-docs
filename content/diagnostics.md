# Diagnostic protocol

The diagnostic path measures the same executable Python suite at structure, reference execution, observed assertion sites and mutation outcome. It also records source hashes and the exact prompt used. This complements the older structural Req2Test records, which are a distinct synthetic corpus.

![ReqTest diagnostic workflow](images/reqtest-diagnostic-workflow.png)

The editable diagram is [Mermaid source](images/reqtest-diagnostic-workflow.mmd).

## Offline diagnostic command

~~~bash
reqtest diagnose test_api.py --requirement-id F1
reqtest diagnose test_api.py --requirement-id F1 --pytest-output pytest.txt --returncode 0
~~~

The first command returns static evidence. The second also classifies a saved pytest terminal summary. Neither executes the test nor calls a model. When the log is absent or ambiguous, the strict gate fails closed.

### Structural fields

| Field | Interpretation |
| --- | --- |
| nonempty | Source contains non-whitespace characters |
| syntax_valid | Python parses and compiles |
| test_functions | Number of functions named with the pytest test prefix |
| assertion_sites | Unique line numbers for explicit asserts and recognized assertion calls |
| skip_sites | Static markers and recognized calls associated with skip or expected failure |
| trace_id_present | Exact source comment containing the requested identity; null when not requested |

An exact identifier signals metadata compliance. A static assertion site may be unreachable or irrelevant.

### Runtime fields

The prospective runner records pytest collection, test phase report outcomes, and lines reached in the generated file during the test call. The assertion_observed field is true if any recognized site was reached. It is null when tracking was unavailable, as in a historical log. The strict gate requires compilation, an exit code of zero, at least one passing test, and no failures, errors, or unexpected successes. It rejects skipped-only runs and unknown terminal summaries.

Named statuses include empty_source, syntax_error, timeout, collection_or_setup_error, skipped_only, no_executed_tests, reference_pass, assertion_failure, test_failure_other, unknown_execution, service_error, and other_failure.

## Optional strict candidate selection

The existing selection commands accept --strict, requiring recorded actual passing-test evidence before choosing a candidate. Old benchmark flag behavior remains the default for reproducing historical results.

~~~bash
reqtest select-portfolio --run results/first --run results/second --service fastapi --out results/strict-selection --strict
~~~

The selector uses the original-service result only. Mutant outcomes do not influence selection.

## Executable study workflow

The prospective study directory contains the pinned two-service source code and third-party licenses, reference tests, intent-specific mutations, exact prompt conditions, frozen schedule, Docker setup, generation and execution scripts and a blinded review packet. A fresh service process is used per test execution. The test runner is isolated from external networks and no model credentials are provided to the containers.

See the [saved studies](studies.md) and the [reproduction guide](https://github.com/bondif/reqtest-llm-workbench/blob/2b45e24adce0d9b00756ae10431a35a9336d2fcf/evaluation/prospective/README.md) for inspection, replay and intentional regeneration commands.
