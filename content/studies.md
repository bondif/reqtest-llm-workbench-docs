# Saved studies

The software repository retains protocols, generated artifacts, raw or derived outcomes, and analysis scripts. This page is an index and descriptive summary. Start with the [reproducibility map](https://github.com/bondif/reqtest-llm-workbench/blob/e7a060ba4cd8bc89adba85430a3bbce698d750d3/REPRODUCIBILITY.md), then read each protocol before interpreting a table row. No new inference is needed to inspect the saved files.

## Evidence matrix

Run the following from the software repository root to reproduce the cross study descriptive matrix:

```bash
python evaluation/build_evidence_matrix.py --check
```

The command checks the committed [machine readable matrix](https://github.com/bondif/reqtest-llm-workbench/blob/e7a060ba4cd8bc89adba85430a3bbce698d750d3/results/evidence-matrix.json) against twelve hashed input files. The accompanying [analysis](https://github.com/bondif/reqtest-llm-workbench/blob/e7a060ba4cd8bc89adba85430a3bbce698d750d3/results/evidence-analysis.md) names the selected failure examples and their source files. This is a reanalysis of saved outputs, not a fresh benchmark run.

| Study | ReqTest traceable | Comparator | Stronger reference where available |
| --- | --- | --- | --- |
| Repeated FastAPI prompt, 40 requirements | 37/40 reference gate, 90.0% effective score in each repeat | Adapted APITestGenie prompt: 33/40 and 80.0%; 37/40 and 90.0%; 35/40 and 85.0% | Human tests: 39/40 and 97.5% |
| FastAPI contract extension, 40 requirements, 91 listed mutants | 37/40 gate; 83/91 mutants killed | Contract: 34/40 gate; 70/91 killed | Human tests: 39/40; 88/91 killed |
| NestJS extension, 18 requirements, 39 mutants | 9/18 gate; 16/39 killed | Contract: 5/18; 12/39 killed | Not available |
| TodoApp extension, 14 requirements, 22 mutants | 11/14 gate; 16/22 killed | Contract: 12/14; 17/22 killed | Human tests: 14/14; 22/22 killed |
| RAITG four service study, 172 requirements | 37.71% equal service gate; 1.48% effective score | Fresh same model source context prompt: 0.51% gate; 0.02% score | Published source context artifacts: 42.29% gate; 3.91% score |

The FastAPI repeated prompt and RAITG rows report effective requirement scores. The three contract extension rows report raw mutant counts. The RAITG percentage weights services equally; its fault denominator differs from RESTestBench. **Do not rank all five rows as though they used one metric or one sample.**

## What the studies show

The adapted FastAPI prompt varied across three generations on the same fixed input. Its conditional mutant detection among reference gate passes was near ReqTest's, so variation mainly entered through reference gate success in that sample. The exploratory two stage interval for ReqTest minus the adapted prompt spans approximately −4.2 to +15.0 percentage points. Three generations on one service cannot establish general superiority.

The contract extension changes direction: it trails traceable on FastAPI and NestJS but slightly leads on TodoApp. All three saved paired bootstrap intervals include zero. The service protocols and sample designs differ. The four service RAITG result places ReqTest below published source context artifacts, while the newly generated same model source context prompt almost never passed the reference gate. Published artifacts and fresh runs differ in model provenance and should not be treated as a controlled method comparison.

## Structural study

The Req2Test study uses saved Java and PHP generations and offline metrics such as schema validity, ID trace, and lexical reference overlap. Its dataset and artifacts differ from the executable API studies, so no structural to executable conversion rate is available from the released data. The UI screenshot showing 200 requirements is an example of a saved structural report, not fault detection evidence.

## Repeating work responsibly

The upstream Req2Test corpus is not redistributed in full, and the external benchmark checkouts are not vendored in the software release. Follow the pinned source and protocol instructions. Model generations can differ from the saved response even at temperature zero. A reproduction claim should distinguish between rebuilding the analysis from saved artifacts, rerunning execution on frozen generated tests, and making new inference calls.
