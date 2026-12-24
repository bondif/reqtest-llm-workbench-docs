# Benchmark adapters

Executable API experiments need a running service, a known correct version, and a defined fault set. ReqTest's general JSON specification evaluator does not provide those. The benchmark adapters connect generated pytest suites to external execution environments. Their outputs belong to separate protocols and must not be pooled with offline Req2Test metrics.

## RESTestBench interface

The ReqTest adapter implements RESTestBench's noninteractive Python test generator interface. The upstream runner imports a shim from its `tools/` directory, supplies a requirement and service context, and expects a generated pytest file. ReqTest can use requirement text, an OpenAPI description, and an API base address. The benchmark first tests the suite against the original service, then against requirement specific mutants. The [adapter instructions](https://github.com/bondif/reqtest-llm-workbench/blob/9c6fdeb26e25124ac445dd2778135e8c16b0febc/integrations/restestbench/README.md) name the exact shim and patch files.

The integration requires an upstream RESTestBench checkout, its service dependencies, and Docker. Install ReqTest in the benchmark's Python environment and copy `integrations/restestbench/reqtest_adapter.py` to the upstream `tools/` directory. Apply the included timeout patch to the pinned upstream revision before long execution runs; it connects the runner's configured timeout to child processes and prevents orphan pytest processes from contaminating later mutants. Keep the patch and benchmark revision in the run record.

## Fail closed validation

The upstream runner can return exit code zero even when a service was skipped and no result manifest was produced. The ReqTest integration includes `integrations/restestbench/check_run.py` to require nonempty generation, execution, and evaluation artifacts for each expected service. Run this checker before analyzing the results. A missing or empty output is a failed evaluation, irrespective of the process exit code.

The reference gate as saved by the benchmark can count a skipped suite. In the FastAPI contract extension, requirement 11 has only a skipped pytest test yet is recorded as a gate pass. The [failure analysis](review.md) explains how the stricter executed test interpretation changes the count. This is a reason to retain raw test source and pytest outcomes rather than relying only on a summary.

## RAITG boundary

The earlier Task Manager scorer used grouped collection. The later scorer checked individual files after preprocessing. See [the harness comparison](scoring.md#raitg-replay) before interpreting the archived scores.

The RAITG comparison uses four services, 172 requirements, and 293 frozen mutants in its saved protocol. ReqTest and a fresh source grounded prompt used the same model for one comparison. Published RAITG artifacts used a different model, so they provide contextual evidence rather than an isolated method comparison. The score gives each service equal weight and uses that study's frozen mutant denominator. The [four service protocol](https://github.com/bondif/reqtest-llm-workbench/blob/9c6fdeb26e25124ac445dd2778135e8c16b0febc/evaluation/RAITG_120B_FOUR_SERVICE_PROTOCOL.md) records the bridge and scoring details.

## Designing a new executable comparison

1. Pin the upstream benchmark commit, service versions, requirement IDs, and mutant manifest.
2. Freeze the prompt conditions, model, endpoint, temperature, output limit, and sample rule before generation.
3. Save generated source for every requirement, including empty or failed outputs.
4. Run the unchanged service first; record which pytest tests actually executed and which were skipped.
5. Run mutants only for suites that pass the defined gate, while retaining invalid suites as zero in the final score.
6. Inspect a stratified sample of mutant oracles independently of condition labels.
7. Report per requirement outcomes, raw mutant counts, requirement weighted scores, uncertainty, exclusions, and deviations.

If a service needs a bridge or local patch, name it and test it separately. Do not describe a local prompt adaptation as a replication of the full original system unless all material components were included.

## Prospective tutorial services

The two public example revisions are bundled with their licenses and manifest. Eight author-defined intents and sixteen seeded mutants are calibrated on reference tests. The Docker runner evaluates generated Python on fresh process state. The separate [prospective guide](https://github.com/bondif/reqtest-llm-workbench/blob/9c6fdeb26e25124ac445dd2778135e8c16b0febc/evaluation/prospective/README.md) covers exact revisions, replay and the controlled context follow-up.
