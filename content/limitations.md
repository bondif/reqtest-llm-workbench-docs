# Limitations and interpretation

ReqTest is a working research tool, but its current evidence has clear boundaries. This page collects them in one place so readers can decide which conclusions are supported and which require a new experiment.

## Structural proxies are limited

The offline evaluator checks whether a response follows a schema, includes an assertion field, copies requirement IDs, and shares tokens with a reference. These signals are useful for locating format and trace record failures. They do not establish that generated code compiles, that a test runs, or that its oracle reflects the requirement. The Req2Test structural sample and executable API samples are different, so the released artifacts cannot estimate a joint path from format compliance to fault detection.

## Executable gates need interpretation

Passing on the unchanged service is necessary before attributing a mutant failure to a generated test. It is not sufficient to guarantee useful execution: a skipped pytest suite can be recorded as a pass by the benchmark. The saved FastAPI requirement 11 case demonstrates this. A future protocol should count actual executed tests and assertions in addition to the benchmark's reference gate.

## Mutants are proxies for faults

Mutation scores depend on the selected mutant operators, the requirement to mutant mapping, and the interpretation of the natural language requirement. Some mutants may preserve required behavior or change details that the written requirement does not constrain. The FastAPI requirement 16 case needs independent adjudication. Raw mutant counts and mean requirement scores answer different questions, especially when requirements have different mutant counts.

## Comparators are not all complete systems

The adapted APITestGenie prompt omits the complete retrieval workflow. Fresh RAITG prompt adaptations and published RAITG artifacts differ in model provenance and generation conditions. The service extensions have different sampling and protocol revisions. These comparisons reveal where local methods succeed or fail, but they do not isolate an algorithmic effect across all prior systems. No conclusion of universal superiority is supported.

## Uncertainty is exploratory

Three independent generations on one FastAPI service offer a small look at run variability. Their exploratory two stage interval includes zero. The contract comparison intervals across three services also include zero and use different samples. Reusing requirement intents in revised wording can make a sample less independent than its row count suggests. Prospective sampling and frozen protocols are needed for stronger inference.

## External validation remains open

The project has saved artifacts, a runnable package, and automated checks. It has not yet established independent adoption or a blinded human oracle assessment for the selected cases. A stronger future study would compare complete runnable systems on new services with matched inference conditions, require executed assertions, and publish independent adjudication of ambiguous mutants. The current documentation reports limitations alongside findings rather than converting missing evidence into a positive claim.

## Prospective scope

The new comparison uses eight convenience-sampled intents and two small tutorial services. Author-written reference tests passed all seeded mutants, but independent semantic assessment and real defects are still missing. The services and public tutorial material may have appeared in model training. The observed assertion sites are a proxy; the main strict gate accepted the same count as a zero exit in this sample. The fixture probe is post hoc with four intents and is sensitive to the model. A zero-containing interval does not establish equivalence.


## Scope of the additional experiments

The factorial reuses four FastAPI intents. Providing a suitable key isolates one particular fixture intervention. The 32 new stateful requirements share two authored services and one fault per intent. Their sample size calculation targets a twenty point difference under an assumed paired deviation. The one call per prompt design cannot estimate generation variability within these cells. The Qwen comparison changes both model and applications relative to the original design. No estimate concerns historical defect detection. See [scoring experiments](scoring.md).
