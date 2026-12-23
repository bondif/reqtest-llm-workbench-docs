# ReqTest documentation

ReqTest is an inference-only Python workbench for experiments that turn natural language software requirements into structured test specifications and executable REST API tests. It keeps generation inputs, prompt conditions, outputs, and evaluation records together so that a result can be inspected at the requirement level. The software includes a local browser interface, a command line interface, offline structural evaluation, and adapters for executable benchmarks.

This guide documents **software version 0.1.0** and the saved evidence package at [software commit `be0f249`](https://github.com/bondif/reqtest-llm-workbench/tree/be0f249902b9a9a18e35a63413f0f1e501e4386a). The [public documentation](https://bondif.github.io/reqtest-llm-workbench-docs/) is linked from the software repository and manuscript.

## What the workbench does

1. Loads requirement records from JSON, JSON Lines, CSV, or optionally Parquet.
2. Assigns a stable identifier when one is absent and can partition records by normalized requirement text.
3. Applies a selected prompt strategy to each requirement through an inference endpoint. Model weights are never trained or modified.
4. Saves raw model responses, metadata, prompt digests, and retrieved example identities.
5. Scores structural properties offline and supports paired comparisons of reports.
6. Runs executable API tests through benchmark adapters against an unchanged service and defined mutants.

The three evidence levels answer different questions. A structurally valid specification can still assert the wrong behavior. A suite accepted by a benchmark reference gate may not run a meaningful assertion. A mutant kill can be ambiguous when the mutant does not clearly contradict the written requirement. The [measurement guide](measurement.md) defines each level and explains the limits.

## Choose a route

| You want to… | Read |
| --- | --- |
| Install and inspect a saved run without model access | [Quick start](quickstart.md) |
| Use the local application | [Browser workbench](interface.md) |
| Script generation or evaluation | [Command line](cli.md) |
| Understand files and modules | [Architecture](architecture.md) and [data formats](data.md) |
| Compare the published study artifacts | [Saved studies](studies.md) and [failure analysis](review.md) |
| Extend the package or docs | [Development](development.md) |

## Scope of the research claims

The [scoring experiments](scoring.md) compare complete suites with passing tests and show why changing this decision reversed two prompt comparisons. On one fixed FastAPI set, a traceability prompt scored 90.0% on a requirement weighted mutant measure in a single fixed run, while an adapted prior prompt scored 80.0%, 90.0%, and 85.0%. Other service samples changed the direction of the comparison, and published RAITG artifacts outscored ReqTest on a separate four service study. These findings demonstrate a reproducible measurement workflow; they do not establish a generally superior generation method. The adapted APITestGenie prompt is not its complete retrieval system, and the published RAITG artifacts used a different model. See [saved studies](studies.md) before comparing any numbers.

## Repository boundaries

This docs repository contains the guide source and static site. The [software repository](https://github.com/bondif/reqtest-llm-workbench) contains the package, tests, protocols, and selected raw results. The manuscript is maintained separately. Full upstream datasets and third party source checkouts are not redistributed here.

## New same-suite diagnostic study

Read [Diagnostic protocol](diagnostics.md) and [Saved studies](studies.md) for the complete 384-suite prospective study, the 48-suite fixture probe, and the systematic audit of 330 saved suites. The released scripts support offline analysis and container replay.
