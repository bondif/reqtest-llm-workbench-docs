# Scoring decisions and new experiments

The [offline analysis](https://github.com/bondif/reqtest-llm-workbench/blob/08a52deb5fadab526e24bc48f354bb927a4e2525/results/extensions/analysis.json) retains every suite ID, score, function count and paired contrast. The original 384 suites, their two listed mutants per intent and their planned primary score remain unchanged. The [protocol](https://github.com/bondif/reqtest-llm-workbench/blob/08a52deb5fadab526e24bc48f354bb927a4e2525/evaluation/prospective/extension.md) sets out the design assumptions for the two later experiments. The generated tests are untrusted code. Inspect them before running them and use the offline containers. Keep credentials outside the container.

## Which service changed winners?

The [joint analysis](https://github.com/bondif/reqtest-llm-workbench/blob/08a52deb5fadab526e24bc48f354bb927a4e2525/results/scoring-sensitivity/summary.json) uses the archived generations and preserves the original strict scores. Each gap is published minus basic in percentage points. Entries for the two prompts are strict / matched detections out of the same number of planned suite and mutant pairs.

| Service | Pairs per prompt | Published | Basic | Strict gap | Matched gap |
| --- | ---: | ---: | ---: | ---: | ---: |
| FastAPI | 96 | 45 / 45 | 52 / 60 | −7.29 | −15.63 |
| Flask-RESTX | 96 | 79 / 79 | 69 / 79 | +10.42 | 0.00 |
| Warehouse | 16 | 8 / 8 | 9 / 14 | −6.25 | −37.50 |
| Library | 16 | 8 / 8 | 0 / 11 | +50.00 | −18.75 |

The gap moved toward basic on every service. Only the library changed winners. Pool within each experiment separately. The original gap changed by −9.38 points and the Qwen gap changed by −50.00. The changes are exploratory. The eight original strict contrasts form the separate Holm family.

In 10,000 paired bootstrap draws with seed 34673, the published prompt led under strict scoring and trailed under matched scoring in 5,254 original draws and 9,571 Qwen draws. Ties do not count as reversals. Each draw resamples whole intents within the observed services. These counts cannot predict the outcome on an unseen project. Omitting F4 or T2 separately puts basic ahead under both rules when service weights remain equal.

## Decisions on the same artifacts

The original cohort loses one suite at compilation and 138 at reference execution. Static function and assertion filters, strict counts after exit zero and runtime assertion checks each remove zero additional suites. Of 490 executed mutant pairs, 477 exit unsuccessfully. Four fail in setup and 473 have attributable assertion failures in calls. The planned denominator remains 768. In matched replay the trace filter retains all 457 passing nodes. The two scores answer different questions about accepting the entire submission and retaining evidence from passing tests within it.

| Prompt | AST test definitions | Multiple definitions | Strict hits | Matched hits | Change |
| --- | ---: | ---: | ---: | ---: | ---: |
| Published | 95 | 0 | 124 | 124 | 0 |
| Basic | 260 | 68 | 121 | 139 | 18 |
| Traceable | 163 | 37 | 116 | 120 | 4 |
| Contract | 156 | 30 | 112 | 121 | 9 |

Each arm contains 96 planned suites and 192 pairs. Counts of functions use parseable Python and names beginning with `test_`. The syntax error was in the published arm. Strict gates accepted 171 of 248 single function suites and 74 of 135 larger suites. All 31 additional detections arise in the latter group. Prompt, behavior and size vary together. The number of functions was not randomly assigned.

The paired published minus basic difference moves from +1.56 points with interval [−9.90, 13.54] to −7.81 points with interval [−15.62, 0.00]. Its paired change is −9.38 points with a descriptive 95% interval from −16.67 to −3.13. The analysis uses 10,000 draws of whole intents within the fixed services, keeping both scoring rules together. Interval endpoints are the 250th and 9,750th sorted draws. All six paired comparisons are retained in `original.contrasts`.

## Fixture information

FastAPI contributes 82 of the original 85 additional precise wording passes. The [96 call factorial](https://github.com/bondif/reqtest-llm-workbench/blob/08a52deb5fadab526e24bc48f354bb927a4e2525/results/extensions/factorial/plan.json) changes just one line for the valid ID within each wording. On 48 listed pairs per cell, low detail scores 3 without and 38 with the ID. High detail scores 6 without and 43 with it. The marginal fixture difference is +75.00 points, the detail difference is +8.33 and the interaction is +4.17. The strict rule also excludes two skipped suites with exit zero. This is a four intent FastAPI experiment, distinct from the earlier probe that listed three possible IDs.

| Behavioral detail | Known identifier | Strict passes | Score |
| --- | --- | ---: | ---: |
| Low | Absent | 2/24 | 6.25% |
| Low | Given | 19/24 | 79.17% |
| High | Absent | 6/24 | 12.50% |
| High | Given | 24/24 | 89.58% |

Paired 95% bootstrap intervals in points are [57.29, 90.63] for fixture information, [−6.25, 22.92] for detail and [−22.92, 35.42] for the interaction. Both models use the same item key within each intent. No key appears in the requirement text itself.

## Stateful services

The [32 requirements and calibration tests](https://github.com/bondif/reqtest-llm-workbench/blob/08a52deb5fadab526e24bc48f354bb927a4e2525/results/extensions/business/business.json) describe two authored services with synthetic identities and isolated in-memory state. Each requirement has one seeded fault. The [64 call schedule](https://github.com/bondif/reqtest-llm-workbench/blob/08a52deb5fadab526e24bc48f354bb927a4e2525/results/extensions/business/plan.json) pairs the basic and published instructions with Qwen 3.8 27B. Both use the same schema and specified initial state. All 32 calibration tests pass and detect their assigned fault. No generated suite is repaired.

| Service | Published strict / matched | Basic strict / matched |
| --- | ---: | ---: |
| Warehouse | 8 / 8 | 9 / 14 |
| Library | 8 / 8 | 0 / 11 |
| Total out of 32 | 16 / 16 | 9 / 25 |

The published minus basic contrast was +21.88 points under strict scoring with a paired interval of [0.00, 43.75]. Under matched scoring the contrast was −28.12 with an interval of [−53.12, −3.12]. The reversal is descriptive. The published prompt gave 32 test functions and basic produced 325 in 31 parseable files. Each service contributes 16 paired intents. One basic file failed to compile and stayed in the denominator.

The raw matched replay records 247 passing nodes. The runtime trace excludes one node in L05 and leaves all 41 detections unchanged. L01 basic expects 200 for a loan before checkout and receives 404. Two other tests correctly detect the clock authorization fault. L13 published checks that renewal changes the due date but accepts the wrong increment. These are distinct examples of a failed suite retaining useful evidence and a passing suite missing a fault. Tests retain their original order and can share state.

## What survives a fresh start?

The [isolated replay](https://github.com/bondif/reqtest-llm-workbench/blob/08a52deb5fadab526e24bc48f354bb927a4e2525/results/scoring-sensitivity/README.md) reruns each node that earned extra credit by its pytest identity, preserving declared fixtures. Among 25 original nodes, 22 passed on a fresh reference service. These reproduced 28 of 31 additional detections. Among 25 Qwen nodes, 21 passed and reproduced 15 of 16 additional detections. This check only covers pairs that gained credit.

In L06 earlier tests created Amy’s loans. Without them, both tests of Sam’s returns received 404 instead of the expected 403. The four L06 nodes lost reference eligibility. In L05 the missing loan GET had no response assertion. PATCH and DELETE detected the fault through a shared lookup function, even in isolation. The ability to reproduce a detection leaves the relevance of the assertion open.

## Message specificity

The [additional T4 variant](https://github.com/bondif/reqtest-llm-workbench/blob/08a52deb5fadab526e24bc48f354bb927a4e2525/results/extensions/message-probe/calibration.json) returns a generic error message and places the missing identifier in an unrelated request field. Of 48 outputs, 39 originally detected both faults and passed again. Only 11 detect the new variant. The precise wording required the identifier in the message, and 5 of 22 suites detected the change. The less explicit wording left the field unspecified, and 6 of 17 detected it. Compare [the broad predicate](https://github.com/bondif/reqtest-llm-workbench/blob/08a52deb5fadab526e24bc48f354bb927a4e2525/results/extensions/message-probe/T4-precise-contract-20b-1.json) with [the field predicate](https://github.com/bondif/reqtest-llm-workbench/blob/08a52deb5fadab526e24bc48f354bb927a4e2525/results/extensions/message-probe/T4-precise-published_prompt-20b-2.json). The probe was chosen after inspecting outputs. It is outside the original metric and does not estimate semantic accuracy.

## RAITG replay

The [audit](https://github.com/bondif/reqtest-llm-workbench/blob/08a52deb5fadab526e24bc48f354bb927a4e2525/results/extensions/raitg.json) records 688 fresh generation rows, source hash verification and 80 comparisons of published Task Manager inputs. Both runs used commit aede3cd. The task subset in combined.json and the standalone file contain identical records after JSON parsing. Both manifests agree on the 54 mutant identifiers and the digest of app/main.py. The older manifest also verifies the frozen mutant file. The audit checks the SHA256 of each published seed 1 input, the earlier extracted text and later reconstructed text after normalizing line endings. Every retained later file matches its reconstruction. Rejected later files were deleted by the historical scorer, so their transformed texts are reconstructed only.

| Archived outcome | GPT-OSS 20B | GPT-OSS 120B |
| --- | ---: | ---: |
| Individual collection or interruption, exit 2 | 212 | 263 |
| No tests collected, exit 5 rejected | 47 | 77 |
| Test failures, exit 1 | 0 | 3 |
| No generated source | 5 | 0 |
| Individual acceptance | 0 | 1 |
| Earlier grouped collection errors | 37 | 0 |
| Earlier grouped exclusions before collection | 39 | 0 |
| Earlier grouped files without named errors | 4 | 0 |

The earlier Task Manager scorer used grouped collection and excluded empty or excessive sleep estimates. A group exit of 2 leaves the unflagged files without proof of passing. The later scorer removed fences and top level calls and checked individual files. The harness digests differ. The earlier recorded FastAPI and SQLAlchemy versions were 0.143.0 and 2.1.4. The later environment specification pins 0.138.2 and 2.0.51. Identical runtime environments cannot be assumed.

For the published source arm, preprocessing changes 16 of 40 inputs. Five files lose gate credit and six gain it. Named mutant sets change for 26 requirements. R-TASK-035 has a SQLAlchemy collection error in the grouped log and gains named detections in the later run. For the published requirement arm, 11 lose and three gain gate credit. Named mutant sets change for 17 requirements. Individual IDs and mutant set differences are under `published.pairs`.

The fresh pipeline joined executable fields from extracted JSON. Verifier violations led to one repair attempt on 344 of 344 earlier and 342 of 344 later calls. The later policy accepted 335 repairs when the verifier passed or its violation count did not increase. The earlier Task Manager limit was 2,500 completion tokens versus 8,000 in the later run. In each replication 333 of 344 raw files contained zero AST function definitions starting with test, including empty outputs. Module statements can execute during collection. Neither a successful parse nor a repair proves runnable pytest behavior. Multiple factors differ, so the archived comparisons remain supplementary. See [20B](https://github.com/bondif/reqtest-llm-workbench/blob/08a52deb5fadab526e24bc48f354bb927a4e2525/results/raitg-four-service-comparison/REPORT.md) and [120B](https://github.com/bondif/reqtest-llm-workbench/blob/08a52deb5fadab526e24bc48f354bb927a4e2525/results/raitg-four-service-120b/REPORT.md) for the historical scores. This audit supersedes descriptions assuming identical single file validation across every arm.


## Replay

Use the [extension guide](https://github.com/bondif/reqtest-llm-workbench/blob/08a52deb5fadab526e24bc48f354bb927a4e2525/results/extensions/README.md) for commands, the pinned RAITG checkout and the [offline verification steps](development.md).
