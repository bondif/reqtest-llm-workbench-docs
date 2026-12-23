# Failure analysis and human review

Aggregate scores hide different reasons for failure. The three examples below were selected **after** inspecting the saved outcomes to illustrate distinct mechanisms. A later systematic audit counts the observable failure categories across 330 generated saved suites. The source files and checks are indexed in the software repository's [evidence analysis](https://github.com/bondif/reqtest-llm-workbench/blob/4ac1ec70b9d7614558da91a18100301f0eb285ce/results/evidence-analysis.md).

## Case 1: no extracted test code

For FastAPI requirement 8, the adapted prompt's run four audit records `code_extracted: false`. Run six also failed the reference gate for that requirement, while run five passed. The saved empty or failed source is part of the outcome; removing it from a denominator would exaggerate apparent quality. This case is a generation or extraction failure before behavioral checking.

## Case 2: a skipped suite counted as a pass

The FastAPI contract condition generated only a `pytest.mark.skip` test for requirement 11. The benchmark records a reference gate pass but zero of two mutants killed. The traceable condition passed and killed both. If a stricter gate requires an executed test, the contract arm's count is 33/40 instead of the saved gate count 34/40. Its fault score does not change because the skipped suite killed no mutants. A researcher should report both the benchmark convention and the stricter executed test count, not silently rewrite history.

## Case 3: an ambiguous oracle

For FastAPI requirement 16, the traceable suite asserts HTTP 404 for an unknown account, passes the unchanged service, and detects one of two mutants. The human reference detects both. The surviving mutant changes response detail while retaining status 404. The written requirement specifies the status but does not quote an exact detail value. Whether this mutant is a requirement violation is therefore open to interpretation. Independent reviewers should adjudicate it before treating the missed mutant as a definite oracle error.

## Recommended review protocol

Independent review was not available for the released paper draft. A future study can use the built in blinded annotation helpers and a prespecified rubric:

1. Freeze the requirement text, generated suite, unchanged service response, and mutant behavior.
2. Blind reviewers to the generating condition and any aggregate result.
3. Ask separately whether the test executes, asserts the stated behavior, and detects a mutant that clearly violates the requirement.
4. Offer an **ambiguous or insufficient information** label instead of forcing a binary decision.
5. Record disagreements and resolve them with a third reviewer or a documented consensus rule.
6. Publish deidentified ratings, the rubric, and the analysis script when permitted.

The `annotation-template` command can prepare blinded outputs; `analyze-reviews` can summarize ratings and agreement. Neither an automated structural metric nor an LLM judge replaces independent semantic review. Do not calculate a human validation rate from these three purposively selected examples.


## Systematic failure distributions

The legacy generated archives have 257 strict reference passes, 45 assertion failures, 12 other test failures, five empty sources, four collection/setup errors, three unknown execution records, three no-executed-test outcomes and one skipped-only result. The prospective experiment adds a separate census of 384 suites: 245 strict passes, 80 assertion failures on the original service, 37 collection/setup errors, 20 other test failures, one timeout, and one syntax failure. These are reproducible operational categories; the underlying semantic cause can require inspection.

The prospective diagnostic identified 83 reference failures with HTTP 500 evidence, entirely within the less explicit FastAPI cases. The tutorial uses three seeded identifiers and provides no enumeration route. A post-hoc fixture-context probe is described in the [saved studies](studies.md).

Independent human semantic assessment remains outstanding. The prospective [unscored reviewer packet](https://github.com/bondif/reqtest-llm-workbench/blob/4ac1ec70b9d7614558da91a18100301f0eb285ce/results/prospective-diagnostic/review-packet.csv) includes 128 anonymous candidate tests. Each intent, wording, model and condition contributes one uniformly chosen repeat; keep the key away from reviewers. Independently rate mutant relevance as clear, ambiguous or unsupported for each wording. The author-written reference tests only establish calibration.


## Legacy classifier consistency analysis

A fixed seed (47219) selected 40 of 330 reference records and 40 of 519 benchmark-credited mutant records uniformly without replacement in two separate samples. Two separately prompted Groq GPT-OSS models assessed the same 80 anonymous packets without classifier labels. The rubric is operational: determine reference status and strict gate, and determine assertion-supported mutant credit. Model responses were recorded in JSON. One 20B response out of 160 total requested ratings had an invalid null credit field and was retained as invalid.

| Evidence | Classifier vs 20B | Classifier vs 120B | Between models |
| --- | ---: | ---: | ---: |
| Reference status | 39/40 | 40/40 | 39/40 |
| Strict gate | 40/40 | 40/40 | 40/40 |
| Mutant status | 38/39 | 38/40 | 39/39 |
| Mutant credit | 38/39 | 40/40 | 38/39 |

The between-model reference-status Cohen kappa was 0.926. The between-model mutant-credit kappa was zero because one model credited every valid paired record, illustrating the prevalence imbalance. One model returned an internally inconsistent mutant credit classification. The automated consistency results do not establish human annotation agreement or semantic oracle correctness. The raw evidence, all responses, disagreement analysis and empty manual-review label template are in the [supplementary evidence](https://github.com/bondif/reqtest-llm-workbench/blob/4ac1ec70b9d7614558da91a18100301f0eb285ce/results/supplementary-evidence/README.md).
