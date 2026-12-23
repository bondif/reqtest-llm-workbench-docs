# Measurement

ReqTest separates **structure**, **reference service execution**, and **fault detection**. A number from one level should not be silently described as another. The historical Req2Test structural runs and executable benchmarks use different corpora. The prospective study and saved RESTestBench audit now measure multiple evidence levels on the same Python test suites. See the [diagnostic protocol](diagnostics.md).

## Structural measures

The offline evaluator records whether the model response is parseable JSON, whether the expected top level fields exist and generated code is nonempty, the fraction of test cases with all required fields, whether IDs match, the fraction of nonempty assertion fields, and lexical evidence support. `reference_token_f1` measures token overlap between generated source and a dataset reference test. These are transparent proxies: a copied ID, nonempty assertion, or shared token may coexist with an incorrect test oracle. A zero can also reflect formatting failure rather than behavioral failure.

Evidence support averages the multiset token F1 of the generated evidence field against its requirement over case objects, then averages those scores across requirements. Matching ignores case and counts repetitions. Empty inputs and missing case lists receive zero. This measures lexical overlap. It cannot establish logical support.

## Reference gate and mutants

For requirement `i` and condition `c`, let `v(i,c)` be one if the benchmark records success on the unchanged service, and zero otherwise. Let `M(i)` be the study's mutant set and `k(i,m,c)` be one if the generated suite detects mutant `m` after subtracting failures already present on the unchanged service. The effective requirement score is:

```text
s(i,c) = v(i,c) Ã— [sum over m in M(i) of k(i,m,c)] / |M(i)|
```

An invalid suite therefore scores zero rather than disappearing from the denominator. The reference gate is a necessary screening step, but it is not sufficient evidence of meaningful execution: one saved FastAPI suite was marked `pytest.skip` and the benchmark still recorded a pass. The prospective protocol requires a strict reference gate plus observable assertion-site execution for effective mutation credit. The historical classifier can recover the strict gate from logs but cannot recover runtime assertion traces.

## Service aggregation

For service `a`, let `R(a)` be its requirements and let `A` be the service set. A study that gives every service equal weight reports:

```text
S(c) = (1 / |A|) Ã— sum over a in A [ (1 / |R(a)|) Ã— sum over i in R(a) s(i,c) ]
```

This can be factored into `p(a,c) Ã— q(a,c)` within each service, where `p` is the reference gate rate and `q` is the mean mutant kill fraction among gate passes. The decomposition helps locate whether the observed loss is mainly before or after the gate. For the repeated FastAPI comparison, ReqTest had a 92.5% gate rate and a 97.3% conditional mean, yielding a 90.0% effective score.

RESTestBench requirement mutants and the RAITG frozen service mutant sets use different denominators. Raw mutants killed, requirement weighted kill fractions, and equal service scores must be labeled separately. A percentage from one study is not an effect estimate for another.

## Uncertainty and comparison

The saved analyses resample requirement IDs as pairs so that both conditions for an ID stay together. A service level aggregate can resample within each service before giving services equal weight. The repeated FastAPI prompt analysis additionally resamples three generation runs; with only three runs on one service, its interval is exploratory. An interval containing zero does not prove equivalence. Post hoc selection, protocol differences, and multiple outcomes limit causal interpretation.

## Oracle validity

A killed mutant is useful evidence only when the mutant violates the requirement as written. An unchanged service pass is useful only when the suite actually executes a meaningful assertion. Independent human review should inspect the requirement, generated assertion, unchanged service behavior, and mutant behavior while blind to the condition label. The [failure analysis](review.md) gives three selected cases that motivate this review.

## Strict effective assertion mutation score

For a planned generated suite, let g be strict reference success and a indicate an explicit assertion site observed during execution. Let h(m) indicate a mutant run with an identified assertion failure.

~~~text
s_strict = g × a × (sum h(m)) / number of listed mutants
~~~

All planned suites remain in the denominator. A mutant process crash, timeout or collection error is recorded and receives no assertion kill credit. An explicit assertion still requires independent semantic review to establish that it checks the requirement. In the prospective study, bootstrap intervals retain all repeats, both wording variants, and both models while resampling intents within the two fixed services. There are eight intents, so intervals are descriptive.


## Sensitivity analysis of suite-level gating

On the original 384-suite archive, the strict score credited 473/768 suite-mutant pairs (61.59%). All four mutant setup errors enter the denominator and receive zero credit. Counting those errors as detections instead gives 477/768 (62.11%).

The additional matched-node replay retained the same generated suites and environment. Reference setup, call and teardown must pass with an observed assertion site in the same test's call. A mutant is credited only if a matching eligible test node raises an actual assertion exception. Suites execute in their original order, preserving possible state interactions. Eligible tests were found for 277 suites; 245 original strict-pass suites retained 473 detections, and 22 rejected suites added 31 detections. The sensitivity score is 504/768 (65.63%). The primary score remains unchanged.

## Small-cluster uncertainty

Exact paired sign-flip tests enumerate all 256 assignments for each contrast, conditioning on sign exchangeability. Leave-one-intent-out estimates give equal weight to the remaining intent means within each fixed service. The wording contrast is +46.61 points (unadjusted exact p = 0.03125, Holm p = 0.250 across eight contrasts); the leave-one-out range is +43.32 to +50.26 points. The four-intent fixture follow-up has exact p = 0.500. A descriptive REML model uses service and nested intent random intercepts and confirms the balanced marginal contrast estimates. Two services and eight intents are insufficient for population-level inference, and the wording contrast confounds fixture information and behavioral specification.
