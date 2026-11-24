# Failure analysis and human review

Aggregate scores hide different reasons for failure. The three examples below were selected **after** inspecting the saved outcomes to illustrate distinct mechanisms. They do not estimate how common those mechanisms are. The source files and checks are indexed in the software repository's [evidence analysis](https://github.com/bondif/reqtest-llm-workbench/blob/e7a060ba4cd8bc89adba85430a3bbce698d750d3/results/evidence-analysis.md).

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
