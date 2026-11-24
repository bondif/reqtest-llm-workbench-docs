# Browser workbench

The local UI is a thin layer over the same package and saved files used by the CLI. Start it with `reqtest-ui`. It serves static assets and local API routes through Python's standard library HTTP server; the default address is `http://127.0.0.1:8765`. The application is intended for local research use. Do not expose its server to an untrusted network.

## Requirements

The Requirements view lists local datasets accepted by the UI, allows text search, and shows the selected record without editing the source. A bundled four record synthetic dataset makes the view usable immediately. A record needs a nonempty `requirement` or `requirements` field. The loader preserves other fields and derives an ID if one is missing.

![ReqTest Requirements view](images/requirements.png)

The view is a record browser, not a test quality score. Use the original dataset and protocol when studying a public benchmark; the synthetic fixture is only a demonstration.

## Generate

The Generate view chooses a dataset, prompt strategy, target language, Groq model, and a bounded number of requirements. For RAG, it also asks for a separate retrieval corpus. The form starts a local background job and writes a JSONL output under the software repository's results area. The resulting artifact can be opened for inspection or sent to Evaluation.

![ReqTest Generate view](images/generate.jpg)

The view is shown with the synthetic fixture and a one requirement setting. No inference was started for this screenshot. Generated assertions require review and, for executable claims, execution on the unchanged service before mutation testing.

## Evaluation

The Evaluation view lists saved JSONL outputs and existing reports. **Run evaluation** scores a selected output file offline; **View report** opens a saved report with summary cards and per item rows. A comparison panel accepts two reports and computes paired differences over shared requirement IDs. The interface presents schema validity, assertion presence, identifier trace, evidence support, and reference token overlap as structural metrics.

![ReqTest Evaluation view](images/evaluation.jpg)

The image shows a previously saved Req2Test report. It is not a RESTestBench execution result. An identifier trace of 100% means the generated IDs match the input IDs; it does not prove semantic coverage of the requirement. Read [measurement](measurement.md) for metric definitions.

## Local jobs and files

Generation and evaluation jobs write output files in the software checkout. The UI reports job state, and saved results remain inspectable after the browser closes. The browser never needs a remote application account. The Python process needs filesystem access to the selected source and destination files. The server checks paths against the workspace and limits request size; those checks are not a substitute for network isolation.

## Troubleshooting

| Symptom | Check |
| --- | --- |
| No dataset appears | Put a supported file in the software checkout and refresh the list. Confirm the file contains requirement records. |
| Generation refuses to start | Confirm `GROQ_API_KEY` is set in the **server process** environment and a supported model is selected. |
| RAG run is rejected | Select a retrieval file containing only allowed training examples. |
| Evaluation report is empty or has zero scores | Inspect the saved `raw_output` and `warnings`; schema failure is different from a behavioral failure. |
| Port 8765 is occupied | Launch `reqtest-ui --port 8766` and use the address printed by the server. |
