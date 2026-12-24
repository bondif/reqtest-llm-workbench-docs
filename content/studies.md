# Saved studies

The software repository retains protocols, generated artifacts, raw or derived outcomes, and analysis scripts. This page is an index and descriptive summary. Start with the [reproducibility map](https://github.com/bondif/reqtest-llm-workbench/blob/99e97fbe00d36091cc9aa121263f43a876aadcc5/REPRODUCIBILITY.md), then read each protocol before interpreting a table row. No new inference is needed to inspect the saved files.

## Evidence matrix

Run the following from the software repository root to reproduce the cross study descriptive matrix:

```bash
python evaluation/build_evidence_matrix.py --check
```

The command checks the committed [machine readable matrix](https://github.com/bondif/reqtest-llm-workbench/blob/99e97fbe00d36091cc9aa121263f43a876aadcc5/results/evidence-matrix.json) against twelve hashed input files. The accompanying [analysis](https://github.com/bondif/reqtest-llm-workbench/blob/99e97fbe00d36091cc9aa121263f43a876aadcc5/results/evidence-analysis.md) names the selected failure examples and their source files. This is a reanalysis of saved outputs, not a fresh benchmark run.

| Study | ReqTest traceable | Comparator | Stronger reference where available |
| --- | --- | --- | --- |
| Repeated FastAPI prompt, 40 requirements | 37/40 reference gate, 90.0% effective score in one fixed run | Adapted APITestGenie prompt: 33/40 and 80.0%; 37/40 and 90.0%; 35/40 and 85.0% | Human tests: 39/40 and 97.5% |
| FastAPI contract extension, 40 requirements, 91 listed mutants | 37/40 gate; 83/91 mutants killed | Contract: 34/40 gate; 70/91 killed | Human tests: 39/40; 88/91 killed |
| NestJS extension, 18 requirements, 39 mutants | 9/18 gate; 16/39 killed | Contract: 5/18; 12/39 killed | Not available |
| TodoApp extension, 14 requirements, 22 mutants | 11/14 gate; 16/22 killed | Contract: 12/14; 17/22 killed | Human tests: 14/14; 22/22 killed |
| RAITG four service study, 172 requirements | 37.71% equal service gate; 1.48% effective score | Fresh same model source context prompt: 0.51% gate; 0.02% score | Published source context artifacts: 42.29% gate; 3.91% score |

The FastAPI repeated prompt and RAITG rows report effective requirement scores. The three contract extension rows report raw mutant counts. The RAITG percentage weights services equally; its fault denominator differs from RESTestBench. **Do not rank all five rows as though they used one metric or one sample.**

## What the studies show

The adapted FastAPI prompt varied across three generations on the same fixed input. Its conditional mutant detection among reference gate passes was near ReqTest's, so variation mainly entered through reference gate success in that sample. The exploratory two stage interval for ReqTest minus the adapted prompt spans approximately âˆ’4.2 to +15.0 percentage points. Three generations on one service cannot establish general superiority.

The contract extension changes direction: it trails traceable on FastAPI and NestJS but slightly leads on TodoApp. All three saved paired bootstrap intervals include zero. The service protocols and sample designs differ. The four service RAITG result places ReqTest below published source context artifacts, while the newly generated same model source context prompt almost never passed the reference gate. Published artifacts and fresh runs differ in model provenance and should not be treated as a controlled method comparison.

## Structural study

The Req2Test study uses saved Java and PHP generations and offline metrics such as schema validity, ID trace, and lexical reference overlap. Its dataset and artifacts differ from the executable API studies. The new same-suite diagnostic audit and prospective experiment provide joint structural and execution evidence on separate executable samples. The UI screenshot showing 200 requirements is an example of a saved structural report, not fault detection evidence.

## Repeating work responsibly

The upstream Req2Test corpus is not redistributed in full, and the external benchmark checkouts are not vendored in the software release. Follow the pinned source and protocol instructions. Model generations can differ from the saved response even at temperature zero. A reproduction claim should distinguish between rebuilding the analysis from saved artifacts, rerunning execution on frozen generated tests, and making new inference calls.

## Systematic legacy diagnostic audit

The 330 generated RESTestBench suites were reclassified from saved source and terminal logs, excluding the golden references and derived selection replay. There were 325 syntactically valid sources, 321 with recognized assertion sites, 258 benchmark reference passes and 257 strict passes. The benchmark credited 519 mutant kills, of which 507 had observable assertion failure evidence and a strict reference pass. Runtime assertion line traces cannot be recovered from these historical logs. The complete row-level audit and hashes are in results/legacy-diagnostic-audit.json.

~~~bash
python evaluation/audit_legacy_diagnostics.py --check
~~~

## Complete structural comparisons

Each row has 200 paired IDs. Java and PHP share all 200 normalized requirements and IDs, so the language samples are paired views. Retrieval improved lexical token F1 in all four rows, with mixed evidence-support changes.

| Model and language | Token F1 traceable / RAG | Evidence support traceable / RAG |
| --- | ---: | ---: |
| 120B Java | 20.39 / 25.27% | 19.50 / 16.80% |
| 120B PHP | 20.78 / 30.01% | 18.83 / 17.27% |
| 20B Java | 21.54 / 23.59% | 16.86 / 16.69% |
| 20B PHP | 21.53 / 26.06% | 15.63 / 15.93% |

The source data are synthetic and these proxies do not establish semantic test correctness.

## Both RAITG model replications

| Model | Arm | Reference gate | Equal service effective score |
| --- | --- | ---: | ---: |
| 20B | ReqTest traceable | 34.04% | 1.94% |
| 20B | RAITG fresh requirement only | 1.25% | 0.05% |
| 20B | RAITG fresh source context | 1.25% | 0.08% |
| 20B replay | Published requirement only | 35.17% | 1.36% |
| 20B replay | Published source context | 41.67% | 3.14% |
| 120B | ReqTest traceable | 37.71% | 1.48% |
| 120B | RAITG fresh requirement only | 0.00% | 0.00% |
| 120B | RAITG fresh source context | 0.51% | 0.02% |
| 120B replay | Published requirement only | 30.17% | 2.11% |
| 120B replay | Published source context | 42.29% | 3.91% |

The archived published source scores exceed ReqTest in both runs. Grouped collection on the earlier Task Manager run stopped before individual passes could be verified. Use these historical scores only as context. See the [file comparison](scoring.md#raitg-replay). The model provenance and Task Manager replay results differ. Fresh RAITG results are dominated by failures on the unchanged service. See the original per-service records for detail.


## Prospective repeated study

Two pinned public tutorial services, eight requirement intents, two text variants, four matched prompt conditions, GPT-OSS 20B and 120B and three independent calls produce 384 suites. All eight author-written reference tests passed; each detected its two seeded mutations. All 384 outputs returned and were evaluated.

![Prospective same-suite transitions](images/reqtest-diagnostic-results.png)

[Editable Mermaid figure](images/reqtest-diagnostic-results.mmd).

The strict effective score was **61.59%**. Of 384 suites, 383 were syntactically valid with assertion sites but 245 passed on the original service, all of them with observed assertion sites. Of these, 228 killed both listed mutants and 17 killed one. Four additional mutant process failures were errors during fixture assertions and were excluded from the frozen primary score; counting them would increase the score to 62.11%.

| Prompt | Functions | Strict passes | Strict | Matched | Added detections |
| --- | ---: | ---: | ---: | ---: | ---: |
| Published RESTestBench prompt | 95 | 64/96 | 64.58% | 64.58% | 0 |
| Basic | 260 | 63/96 | 63.02% | 72.40% | 18 |
| Traceable | 163 | 61/96 | 60.42% | 62.50% | 4 |
| Contract | 156 | 57/96 | 58.33% | 63.02% | 9 |

See [scoring experiments](scoring.md) for paired intervals, the controlled fixture design, 32 additional stateful requirements with Qwen, and an extra message predicate test. The original cells below use strict scoring.

| Model and wording | Published prompt | Basic | Traceable | Contract |
| --- | ---: | ---: | ---: | ---: |
| 20b precise | 21/24; 87.50% | 20/24; 81.25% | 22/24; 91.67% | 20/24; 83.33% |
| 20b vague | 7/24; 27.08% | 12/24; 50.00% | 10/24; 35.42% | 9/24; 35.42% |
| 120b precise | 23/24; 93.75% | 18/24; 75.00% | 21/24; 83.33% | 20/24; 83.33% |
| 120b vague | 13/24; 50.00% | 13/24; 45.83% | 8/24; 31.25% | 8/24; 31.25% |

All original strict prompt contrasts and the overall model contrast have descriptive intervals spanning zero. The precise and less explicit cases scored 84.90% and 38.28%, respectively, difference 46.61 points [38.54, 54.69]. There are 34 repeat groups with variable scores out of 128. The service sample is small. Full paired contrasts and all service-level cells are in the [result summary](https://github.com/bondif/reqtest-llm-workbench/blob/99e97fbe00d36091cc9aa121263f43a876aadcc5/results/prospective-diagnostic/summary.json).

### Post-hoc fixture availability probe

The first study produced 83 HTTP 500 failure records in less explicit FastAPI cases. The source directly indexes known example items; valid fixture IDs are absent from the schema. A fresh 48-call comparison gave one arm the three existing IDs and stated the lack of enumeration or creation endpoints, with all remaining inputs matched.

| Arm | Strict passes | Strict effective score | HTTP 500 evidence |
| --- | ---: | ---: | ---: |
| Fresh basic | 4/24 | 14.58% | 20/24 |
| Basic plus fixture IDs | 9/24 | 37.50% | 14/24 |

The difference is +22.92 points with a descriptive interval [-8.33, 56.25]. Model effects differed: GPT-OSS 120B changed from 0% to 50%; GPT-OSS 20B changed from 29.17% to 25%. The probe was motivated by the preceding outcomes and remains exploratory.

Read the [prospective report](https://github.com/bondif/reqtest-llm-workbench/blob/99e97fbe00d36091cc9aa121263f43a876aadcc5/results/prospective-diagnostic/REPORT.md) and [reproduction guide](https://github.com/bondif/reqtest-llm-workbench/blob/99e97fbe00d36091cc9aa121263f43a876aadcc5/evaluation/prospective/README.md).

## Pilot planning

The completed eight-intent study is a pilot for future comparisons. For the same two fixed services, equal allocation, an illustrative two-sided 5% significance level, 80% target power, and a 10-point effect, the observed paired differences imply 32 intents for published prompt versus basic, 22 for traceable versus basic, and 12 for contract versus basic. This is post-hoc planning; the variance estimates from four intents per service are unstable, and between-project variance is absent. The planning script and derived JSON are included in the software artifact.


## Supplementary evidence

A fresh anonymous HTTPS clone verified the two original public commits, 879 original prospective checksums, and 114 tests with six optional upstream-dependent skips. The supplementary records originally released at 4ac1ec7 include a matched-node replay, exact cluster sign-flip tests and leave-one-out estimates, nested random-intercept sensitivity model, two Groq automated audit checks, exact Req2Test holdout identity verification, and a table/figure regeneration script. See the [reproduction guide](https://github.com/bondif/reqtest-llm-workbench/blob/99e97fbe00d36091cc9aa121263f43a876aadcc5/results/supplementary-evidence/README.md).

The exact Req2Test Parquet LFS hash matches the dataset at revision ba004b626d9e4e510faa4bf6d05a178b6837d84f. The archived 200 held-out requirements in both languages and both model studies were reproduced in their original order using seed 29 and the grouped reservoir procedure.

The [extended study](scoring.md) was introduced at be0f249. Revision 08a52de adds service comparisons, joint resampling and isolated replay. Revision e034f53 adds [candidate limits and assertion records](scoring.md). Revision 99e97fb adds outcomes by isolation criterion, model weights and source variation. Local verification covers 123 passing tests and six optional integration skips. The manifests cover 879 original, 577 supplementary, 444 extension, 52 sensitivity and 104 candidate analysis files.
