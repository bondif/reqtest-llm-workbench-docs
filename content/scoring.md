# Scoring decisions and new experiments

The [offline analysis](https://github.com/bondif/reqtest-llm-workbench/blob/9c6fdeb26e25124ac445dd2778135e8c16b0febc/results/extensions/analysis.json) retains every suite ID, score, function count and paired contrast. The original 384 suites, their two listed mutants per intent and their planned primary score remain unchanged. The [protocol](https://github.com/bondif/reqtest-llm-workbench/blob/9c6fdeb26e25124ac445dd2778135e8c16b0febc/evaluation/prospective/extension.md) sets out the design assumptions for the two later experiments. The generated tests are untrusted code. Inspect them before running them and use the offline containers. Keep credentials outside the container.

## Choosing a prompt for one model

The strict rule asks whether a file clears the reference gate. The matched rule lets eligible tests in rejected files contribute detections. Both keep the planned pairs. The original matched analysis was exploratory. The [candidate analysis](https://github.com/bondif/reqtest-llm-workbench/blob/9c6fdeb26e25124ac445dd2778135e8c16b0febc/results/candidate-analysis/README.md) reconstructs the results below from saved executions.

| Experiment | Pairs per prompt | Published strict / matched | Basic strict / matched | Leading prompt |
| --- | ---: | ---: | ---: | --- |
| GPT-OSS 20B | 96 | 55 / 55 | 63 / 77 | Basic both times |
| GPT-OSS 120B | 96 | 69 / 69 | 58 / 62 | Published both times |
| GPT-OSS pooled | 192 | 124 / 124 | 121 / 139 | Published then basic |
| Qwen on new applications | 32 | 16 / 16 | 9 / 25 | Published then basic |

Neither GPT-OSS model changes its preferred prompt. The small pooled advantage for published under strict scoring combines an eleven pair lead on 120B with an eight pair deficit on 20B. The average difference between models across all prompts and wordings is only 0.26 points. It hides the opposing prompt preferences. Both pooled original gaps are below the ten point practical threshold in magnitude. The individual intervals include or touch zero, whereas the interval for the paired change excludes zero. These estimates do not establish equivalence.

## Limiting inspection of rejected files

On strict passes both runners credit exactly the same mutant identities. Of 32 original and 15 Qwen rejected published files, none supply eligible tests. Basic supplies 33 in 16 of 33 rejected files in the original study and 155 in 22 of 23 with Qwen. Only basic can gain in this comparison. The two prompts also differ in instructions beyond the number of functions requested.

| Experiment | Published at every limit | Basic at zero | One | Two | Three | All |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| GPT-OSS pooled | 124 | 121 | 133.08 | 137.50 | 138.25 | 139 |
| Qwen | 16 | 9 | 12.68 | 15.68 | 18.04 | 25 |

Accepted files retain strict detections. For a rejected file with n eligible tests and d detecting a given mutant, sample b = min(k,n) uniformly without replacement before looking at mutant outcomes. The expected credit is 1 − C(n−d,b) / C(n,b). An impossible draw counts as zero. Sum the probabilities across rejected files and mutants. At two inspections Qwen basic remains below 16 expected detections. At three it exceeds 16. This calculation measures access to detections in the original order. A subset run could change service state. A practitioner may also select tests differently.

## Sensitivity to the evidence required

The published prompt stays at 16 Qwen detections. For basic, keep the nine strict detections and every eligible test in the original pool. Change only the number of qualifying detectors per mutant. The last detection row requires the selected detector to reproduce alone and the **original pair** to have been screened as direct. That classification need not apply to each test in a pair.

| Basic outcome | k = 1 | k = 2 | k = 3 | k = 4 | All |
| --- | ---: | ---: | ---: | ---: | ---: |
| Recorded order | 12.68 | 15.68 | 18.04 | 19.77 | 25 |
| Also reproduced alone | 12.23 | 14.91 | 17.05 | 18.64 | 24 |
| Also reproduced alone and screened direct | 11.63 | 13.81 | 15.55 | 16.84 | 22 |
| Eligible tests inspected | 22 | 43 | 64 | 84 | 155 |

Each inspection count sums min(k,n) across rejected files, counting each test once. The original and isolated totals first exceed 16 at three. Requiring a direct classification as well moves this to four. Counts describe uniform sampling of recorded outcomes. They exclude the effort of handling accepted files and do not measure time or performance at equal effort.

### How the inspection threshold depends on the service

For Qwen, the threshold is the smallest limit per rejected file at which basic has a higher expected detection rate than the published prompt. A zero means basic already leads before inspection. A tie never counts as a lead. The two prompts use the same set of intents. The following exploratory analysis uses the saved test outcomes.

| Criteria for additional credit | Pooled | Warehouse | Library | Thresholds after omitting one intent |
| --- | ---: | ---: | ---: | --- |
| Recorded order | 3 | 0 | 4 | 2 in 8 omissions, 3 in 24 |
| Also reproduced alone | 3 | 0 | 6 | 2 in 2, 3 in 29, 4 in 1 |
| Also reproduced alone and screened direct | 4 | 0 | No lead | 3 in 8, 4 in 22, 5 in 2 |

On Warehouse, basic led by 9 to 8 under strict scoring. On Library, it began at 0 against 8. With both extra checks it could only tie at 8 after exhaustive inspection. The pooled threshold of four therefore cannot serve as an inspection rule for a new application.

Each of the 32 omissions removes the same intent from both prompts. We average the remaining rates within each service and give each service half the weight. The counts describe sensitivity to this sample. They are not probabilities for a future application.

In `business.threshold_sensitivity` in [summary.json](https://github.com/bondif/reqtest-llm-workbench/blob/9c6fdeb26e25124ac445dd2778135e8c16b0febc/results/candidate-analysis/summary.json), `first_lead` is null when basic never leads. The arrays `gap_by_limit` start at zero inspections and give the published rate minus the basic rate as a fraction of planned pairs. A negative gap indicates a basic lead. The script tests the sign using exact fractions. The `omit_one` entries give the threshold for each omitted intent.

### From tests to detections

Across 32 calls per prompt, published produced 32 recognized test definitions, no file with multiple definitions, 17 strict passes and 16 strict detections. Basic produced 325 definitions, 31 files with multiple definitions, nine strict passes and nine strict detections. Only basic had eligible tests in rejected files. All 16 gains therefore come from the pool of 155 eligible tests.

Across both experiments 50 distinct tests in rejected files detected at least one mutant. These tests made 60 test and mutant combinations in 47 credited file and mutant pairs. Of the 60 combinations, 52 reproduced, seven failed the isolated reference check and one missed the mutant. At least one original detecting test reproduced in 43 pairs and reached the same failing line in 42. A line can execute with different values. In W05 the duplicate order assertion expecting 409 reproduced. The other user's order assertion expecting 201 only exposed the fault in the full file. W05 therefore has one qualifying detector in isolation and two in the recorded order.

## Model weights and repeated calls

With weight w on GPT-OSS 20B and the rest on 120B, the published minus basic differences per 96 pairs are 11 − 19w under strict scoring and 7 − 29w under matching. The leading prompt changes only for 7/29 < w < 11/19. One rule ties at each boundary. Across the 128 original groups of three calls, 86 produced three distinct source digests, 30 produced two and 12 produced one. Strict scores varied in 34 groups. All calls stay in the estimates and whole intents remain the resampling unit.

## Which service changed leaders?

The [joint analysis](https://github.com/bondif/reqtest-llm-workbench/blob/9c6fdeb26e25124ac445dd2778135e8c16b0febc/results/scoring-sensitivity/summary.json) uses the archived generations and preserves the original strict scores. Each gap is published minus basic in percentage points. Entries for the two prompts are strict / matched detections out of the same number of planned suite and mutant pairs.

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

Each arm contains 96 planned suites and 192 pairs. Counts of functions use parseable Python and names beginning with `test_`. The syntax error was in the published arm. Strict gates accepted 171 of 248 single function suites and 74 of 135 larger suites. All 31 additional detections arise in the latter group. Across both models, wordings and all repetitions, each prompt already detected all 16 distinct faults under strict scoring. The extra credit counts repeated opportunities. Prompt, behavior and size vary together. The number of functions was not randomly assigned.

The paired published minus basic difference moves from +1.56 points with interval [−9.90, 13.54] to −7.81 points with interval [−15.62, 0.00]. Its paired change is −9.38 points with a descriptive 95% interval from −16.67 to −3.13. The analysis uses 10,000 draws of whole intents within the fixed services, keeping both scoring rules together. Interval endpoints are the 250th and 9,750th sorted draws. All six paired comparisons are retained in `original.contrasts`.

## Fixture information

FastAPI contributes 82 of the original 85 additional precise wording passes. The [96 call factorial](https://github.com/bondif/reqtest-llm-workbench/blob/9c6fdeb26e25124ac445dd2778135e8c16b0febc/results/extensions/factorial/plan.json) changes just one line for the valid ID within each wording. On 48 listed pairs per cell, low detail scores 3 without and 38 with the ID. High detail scores 6 without and 43 with it. The marginal fixture difference is +75.00 points, the detail difference is +8.33 and the interaction is +4.17. The strict rule also excludes two skipped suites with exit zero. This is a four intent FastAPI experiment, distinct from the earlier probe that listed three possible IDs.

| Behavioral detail | Known identifier | Strict passes | Score |
| --- | --- | ---: | ---: |
| Low | Absent | 2/24 | 6.25% |
| Low | Given | 19/24 | 79.17% |
| High | Absent | 6/24 | 12.50% |
| High | Given | 24/24 | 89.58% |

Paired 95% bootstrap intervals in points are [57.29, 90.63] for fixture information, [−6.25, 22.92] for detail and [−22.92, 35.42] for the interaction. Both models use the same item key within each intent. No key appears in the requirement text itself.

| Marginal change in points | F1 | F2 | F3 | F4 |
| --- | ---: | ---: | ---: | ---: |
| Valid identifier | +50.00 | +95.83 | +79.17 | +75.00 |
| Greater detail | −8.33 | −4.17 | +20.83 | +25.00 |

Providing a key raised reference passes from 8/48 to 43/48 and strict detections from 9/96 to 81/96. The 16 sign assignments and four omissions apply to the earlier 48 suite probe with three possible keys. The 96 suite factorial uses the paired contrasts and intervals above.

## Stateful services

The [32 requirements and calibration tests](https://github.com/bondif/reqtest-llm-workbench/blob/9c6fdeb26e25124ac445dd2778135e8c16b0febc/results/extensions/business/business.json) describe two authored services with synthetic identities and isolated in-memory state. Each requirement has one seeded fault. The [64 call schedule](https://github.com/bondif/reqtest-llm-workbench/blob/9c6fdeb26e25124ac445dd2778135e8c16b0febc/results/extensions/business/plan.json) pairs the basic and published instructions with Qwen 3.8 27B. Both use the same schema and specified initial state. All 32 calibration tests pass and detect their assigned fault. No generated suite is repaired.

| Service | Published strict / matched | Basic strict / matched |
| --- | ---: | ---: |
| Warehouse | 8 / 8 | 9 / 14 |
| Library | 8 / 8 | 0 / 11 |
| Total out of 32 | 16 / 16 | 9 / 25 |

The published minus basic contrast was +21.88 points under strict scoring with a paired interval of [0.00, 43.75]. Under matched scoring the contrast was −28.12 with an interval of [−53.12, −3.12]. The reversal is descriptive. Each service contributes 16 paired intents. One basic file failed to compile and stayed in the denominator.

Strict scoring detected five faults with both prompts, eleven with published alone, four with basic alone and twelve with neither. The sample standard deviation of paired differences was 0.66 against 0.40 assumed in planning.

The raw matched replay records 247 passing nodes. The runtime trace excludes one node in L05 and leaves all 41 detections unchanged. L01 basic expects 200 for a loan before checkout and receives 404. Two other tests correctly detect the clock authorization fault. L13 published checks that renewal changes the due date but accepts the wrong increment. These are distinct examples of a failed suite retaining useful evidence and a passing suite missing a fault. Tests retain their original order and can share state.

## What survives a fresh start?

The [isolated replay](https://github.com/bondif/reqtest-llm-workbench/blob/9c6fdeb26e25124ac445dd2778135e8c16b0febc/results/scoring-sensitivity/README.md) reruns each node that earned extra credit by its pytest identity, preserving declared fixtures. Among 25 original nodes, 22 passed on a fresh reference service. These reproduced 28 of 31 additional detections. Among 25 Qwen nodes, 21 passed and reproduced 15 of 16 additional detections. This check only covers pairs that gained credit.

In L06 earlier tests created Amy’s loans. Without them, both tests of Sam’s returns received 404 instead of the expected 403. The four L06 nodes lost reference eligibility. In L05 the missing loan GET had no response assertion. PATCH and DELETE detected the fault through a shared lookup function, even in isolation. The ability to reproduce a detection leaves the relevance of the assertion open.

All 18 additional original basic detections recurred. The three T2 losses were traceable. Keeping strict detections fixed, removing L06 leaves Qwen basic with 24 of 32 against 16 published. Removing the indirect L05 result gives 23.

## What failed in the original order?

The [assertion records](https://github.com/bondif/reqtest-llm-workbench/blob/9c6fdeb26e25124ac445dd2778135e8c16b0febc/results/candidate-analysis/pairs.csv) include the operation, assertion, target, line number and isolated outcome for every additional pair. Both automated Groq classifiers called all 47 direct. This fails to distinguish cases like L05. A separate exploratory script applied rules specific to these sources. It checks selected predicates for named faults and does not estimate semantic accuracy on unseen tests. It found 27 direct candidates, one indirect detection and three ambiguous cases among the original 31. F2 checked omitted tags instead of replacing them. Three T4 predicates searched the whole response. Among 16 Qwen gains the screen identified 14 direct candidates and two indirect detections.

In L14 the same test failed on Amy's initial checkout at line 68 in the full file and on Sam's later checkout at line 76 in isolation. Only the latter checked the intended step. Excluding the original L14 assertion as well as L05 and L06 gives 22 basic detections. Only additional pairs were screened. These records cannot establish comparative semantic accuracy.

## Message specificity

P005 is T4-precise-contract-20b-1. P113 is T4-precise-published_prompt-20b-2. The links below lead to their archived runs.

The [additional T4 variant](https://github.com/bondif/reqtest-llm-workbench/blob/9c6fdeb26e25124ac445dd2778135e8c16b0febc/results/extensions/message-probe/calibration.json) returns a generic error message and places the missing identifier in an unrelated request field. Of 48 outputs, 39 originally detected both faults and passed again. Only 11 detect the new variant. The precise wording required the identifier in the message, and 5 of 22 suites detected the change. The less explicit wording left the field unspecified, and 6 of 17 detected it. Compare [the broad predicate](https://github.com/bondif/reqtest-llm-workbench/blob/9c6fdeb26e25124ac445dd2778135e8c16b0febc/results/extensions/message-probe/T4-precise-contract-20b-1.json) with [the field predicate](https://github.com/bondif/reqtest-llm-workbench/blob/9c6fdeb26e25124ac445dd2778135e8c16b0febc/results/extensions/message-probe/T4-precise-published_prompt-20b-2.json). Separately, all three recovered tests from rejected T4 files passed in isolation and missed the message fault. These three are outside the 39. Missing the variant need not violate the less explicit wording. The probe was chosen after inspecting outputs. It is outside the original metric and does not estimate semantic accuracy.

## RAITG replay

The [audit](https://github.com/bondif/reqtest-llm-workbench/blob/9c6fdeb26e25124ac445dd2778135e8c16b0febc/results/extensions/raitg.json) records 688 fresh generation rows, source hash verification and 80 comparisons of published Task Manager inputs. Both runs used commit aede3cd. The task subset in combined.json and the standalone file contain identical records after JSON parsing. Both manifests agree on the 54 mutant identifiers and the digest of app/main.py. The older manifest also verifies the frozen mutant file. The audit checks the SHA256 of each published seed 1 input, the earlier extracted text and later reconstructed text after normalizing line endings. Every retained later file matches its reconstruction. Rejected later files were deleted by the historical scorer, so their transformed texts are reconstructed only.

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

The fresh pipeline joined executable fields from extracted JSON. Verifier violations led to one repair attempt on 344 of 344 earlier and 342 of 344 later calls. The later policy accepted 335 repairs when the verifier passed or its violation count did not increase. The earlier Task Manager limit was 2,500 completion tokens versus 8,000 in the later run. In each replication 333 of 344 raw files contained zero AST function definitions starting with test, including empty outputs. Module statements can execute during collection. Neither a successful parse nor a repair proves runnable pytest behavior. Multiple factors differ, so the archived comparisons remain supplementary. See [20B](https://github.com/bondif/reqtest-llm-workbench/blob/9c6fdeb26e25124ac445dd2778135e8c16b0febc/results/raitg-four-service-comparison/REPORT.md) and [120B](https://github.com/bondif/reqtest-llm-workbench/blob/9c6fdeb26e25124ac445dd2778135e8c16b0febc/results/raitg-four-service-120b/REPORT.md) for the historical scores. This audit supersedes descriptions assuming identical single file validation across every arm.


## Replay

Use the [extension guide](https://github.com/bondif/reqtest-llm-workbench/blob/9c6fdeb26e25124ac445dd2778135e8c16b0febc/results/extensions/README.md) for commands, the pinned RAITG checkout and the [offline verification steps](development.md).
