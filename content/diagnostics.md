# Diagnostic protocol

The diagnostic path measures the same executable Python suite at structure, reference execution, observed assertion sites and mutation outcome. It also records source hashes and the exact prompt used. This complements the older structural Req2Test records, which are a distinct synthetic corpus.

![ReqTest diagnostic workflow](images/reqtest-diagnostic-workflow.png)

The editable diagram is [Mermaid source](images/reqtest-diagnostic-workflow.mmd).

## Offline diagnostic command

~~~bash
reqtest diagnose test_api.py --requirement-id F1
reqtest diagnose test_api.py --requirement-id F1 --pytest-output pytest.txt --returncode 0
~~~

The first command returns static evidence. The second also classifies a saved pytest terminal summary. Both commands operate offline. A terminal report cannot recover the lines executed during a test. The second command leaves `assertion_observed` null even when the reference gate passes. Only the instrumented runner supplies the trace needed for the strict mutation score. When the log is absent or ambiguous, the strict gate fails closed.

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

## Reference decisions

An ordinary passing test has clean setup and teardown. The strict gate g does not require a trace. A separate indicator a records whether any recognized assertion site was reached during a call. Unless stated otherwise, passing tests below reached such a site. Assume exit zero where no failure occurs.

| File contents | Strict gate | Eligible for matching |
| --- | --- | --- |
| Pass and skip | Accept | Passing test |
| Pass and expected failure | Accept | Passing test |
| Pass without any traced assertion | Accept, zero strict credit | None |
| Only skips or expected failures | Reject | None |
| Setup assertion fails on the only test | Reject | None |
| Pass and failing sibling | Reject | Passing test |
| Pass and unexpected success | Reject | Ordinary pass |

## Matching individual tests

The strict plugin checks failed call reports for `AssertionError` text and the runner also recognizes terminal assertion markers. Matched replay checks the actual exception type. Keep the frozen text rule for historical strict results. For new protocols with both signals, prefer the recorded call exception type and retain disagreements. Both use the original suite order. The strict reference trace can come from a different test than the mutant failure. Matching an identity need not match a predicate or execution path. A node qualifies if setup, call and teardown pass on the original service, no expected failure applies and its call reaches a recognized assertion site. Credit a mutant once if a qualifying node with the same pytest identity has an unexpected assertion exception during its mutant call. A fixture failure alone earns no credit. For a recovered node, rerun it separately to check state dependencies before reuse. The [scoring experiments](scoring.md) show when these rules change an evaluation.

## Executable study workflow

The prospective study directory contains the pinned two-service source code and third-party licenses, reference tests, intent-specific mutations, exact prompt conditions, frozen schedule, Docker setup, generation and execution scripts and a blinded review packet. A fresh service process is used per test execution. The test runner is isolated from external networks and no model credentials are provided to the containers.

See the [saved studies](studies.md) and the [reproduction guide](https://github.com/bondif/reqtest-llm-workbench/blob/9c6fdeb26e25124ac445dd2778135e8c16b0febc/evaluation/prospective/README.md) for inspection, replay and intentional regeneration commands.
