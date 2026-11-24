# Generation methods

ReqTest uses existing model inference. It does not fine tune a model, alter weights, or claim a new generation algorithm. The research value lies in running named conditions on the same inputs and preserving what each condition produced. The selected strategy is recorded in every output row.

## Conditions

| Strategy | Prompt information and intent | Important boundary |
| --- | --- | --- |
| `basic` | Requirement and output schema with minimal added guidance. | A useful local baseline, not an external system. |
| `traceable` | Requests explicit requirement IDs and evidence tied to the source text. | Matching IDs do not establish semantic traceability. |
| `cot` | Instructs the model to reason internally and return only the final artifact. | Internal reasoning is not saved as evidence. |
| `rag` | Retrieves training examples with BM25 and adds them to the prompt. | The corpus must exclude evaluation records and their references. |
| `contract` | Uses available API contract context for executable test generation. | A contract match does not imply a correct oracle. |
| `ghl` | Uses a separate technique planning call before final generation. | It has a different call structure from a single prompt condition. |

The output schema includes a source requirement ID, generated code, test cases, and assumptions. A test case carries a scenario, steps, expected result, assertion, and evidence text. The generator requests structured JSON when supported and records formatting fallbacks. The saved `raw_output` remains available for inspection when parsing fails.

## Retrieval design

The RAG condition uses lexical BM25 retrieval over a supplied corpus and selects three examples for a requirement. It records their IDs in `retrieved_ids`. For a controlled study, create the train and evaluation partitions first, then build the corpus only from training records. The held out requirement or its reference test must not appear in the retrieved context. The hash split groups identical normalized strings; inspect paraphrases separately.

## Inference settings

The command line accepts a model identifier, endpoint, temperature, sample limit, and maximum completion tokens. The UI exposes the two supported Groq model choices used in the project. The API key is read from `GROQ_API_KEY` when present. Keep the key in the process environment and never in version control. Use a fixed setting across arms when the goal is to isolate the prompt condition. Report every retry, partial output, and failure rather than silently replacing it.

## From specification to executable test

The general generation command produces a structured test specification with a generated code field. The RESTestBench adapter is a separate path that writes pytest source for a service requirement and optional OpenAPI description. The external benchmark then runs the file against the original service and requirement specific mutants. It is a mistake to read a high structural score from the first path as proof that a pytest file from the second path will execute or detect faults.

## Baseline adaptations

The FastAPI comparison adapts APITestGenie's public prompt to the local single generation protocol. It omits APITestGenie's full retrieval workflow, so it is a prompt comparison, not a complete system comparison. The RAITG comparison includes fresh prompt adaptations and published artifacts with different model provenance. Keep those distinctions in captions and summaries. The [saved studies](studies.md) page gives the observed outcomes and protocol links.
