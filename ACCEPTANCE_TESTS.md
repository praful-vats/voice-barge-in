# Acceptance tests and scientific release gates

**Assigned role** — Independent acceptance engineer.

**Objective** — Close gates using observable behaviors, artifacts and failure controls.

## Prerequisites and required inputs

Read the working `BUILD_STATUS.md`, applicable numbered prompt, claim ledger, manifests and versioned fixtures. Bootstrap schema-level checks from 01 before implementing later phase checks.

**Dependencies** — Use the documented `scripts/workflow.py`, `scripts/verify_stage.py`, pytest/browser suites and clean environments. Commands below are implementation requirements for the future repository.

## Implementation instructions

Implement each validator name used in the prompt package. A validator must check the relevant cross-file relations, run IDs, checked assertions or receipts tied to the current revision. It must reject nonexistent/already-invalid evidence. File presence, an unchecked Markdown checkbox and a process that always returns zero are insufficient. Use a distinct diagnostic/nonzero exit for a blocked required gate. Preserve reports. The table gives minimum acceptance cases; the numbered prompts add their domain-specific requirements.

| Gate / validator | Executable positive evidence | A case the gate must reject or explicitly bound |
|---|---|---|
| G01 charter, literature, novelty | Six RQ rows; primary source supporting each literature claim; nearest competitor mapped to each retained contribution | Unverified source treated as fact; broad novelty after documented equivalent behavior |
| G02 time-model, stopping-model, horizon-model | Two traced cancellation mechanisms, small decision tree, prefix/alignment and loss bound plus assumptions | Cross-clock subtraction without calibration; monotone threshold assumed; permanent loss with finite ACK-age claim |
| G03 proofs | Independent small enumeration and a formal witness under a deliberately weakened guard | A finite grid described as a general theorem |
| G04 architecture, simulator | Fresh install, schema validation; full offline event lifecycle, 11 profiles, fast/reference parity and alternate worker orders | Oracle labels in observation; nonexistent stop packets; corrupt sample conservation |
| G05 baselines, adaptive | A–F plus distinct oracle, four context and four effect methods; equal-information comparator; stored reproducible decisions | Client-local advantage attributed entirely to a statistical policy; hidden future evidence |
| G06 reconciliation | Two ACKs separated by a hole and a mid-word cutoff across a reconnect, original projection reconstructed after crash | Stale epoch commits new text; PLC fills gap in source-backed prefix |
| G07 causal-tools | Pre-authorized operation succeeds before voice; unauthorized effect blocked; kill after provider success and retry with same key | Irreversible provider timeout silently retried without dedup/status; success via never releasing eligible calls |
| G08 experiment, statistics | Freeze and run around 10k initial sessions across matrix; paired seeds; status accounting plus CIs, units, effect sizes and tail precision | Failed sessions disappear; aggregate or figure cannot be traced to raw records |
| G09 webrtc | Real duplex tracks, isolated impairment measured, actual cancel and qualified ACK, independent reference with uncertainty, calibration/validation split | A configure-only impairment report, a WebSocket mock or an audio-graph callback labeled human perception |
| G10 observatory | Six genuine-data views share selected event; controlled parameter edit creates run; comparison export matches cohorts | Fabricated chart or manufactured waveform for feature-only data |
| G11 verification, reproduction | Run property/integration/negative controls; clean offline smoke; clean full analysis and paper rebuild; distinct actual testbed receipt | Corrupt shard accepted; failed mandatory tier automatically recast as success |
| G12 manuscript, review | Every claim linked and scoped; final PDF compiles; critical findings fixed or affected claim removed and disclosed | Fabricated effect, orphan citation or unresolved critical to retained claim |
| G13 submission, human-checklist, release | Official current checklist; clean source archive; handoff and decisions labeled; one real session and one published plot independently traceable | Pending author approval reported as submission or technical deficiencies reported as completed |
| Continuous status | Current-revision evidence, failed attempts, next ready action and blocker ownership | Green stage with missing artifact/failed required check |

**End-to-end fixture.** Script two opportunities in the same response: an observed backchannel and a genuine interruption mid-word. Arrange a late old-epoch packet, missing ACK recovered after reconnect and a receiver crash window. Use a controlled fixture where the chosen detector decisions are known from its observable inputs. Assert that physical evidence and tool facts persist independently of discarded text. Replay with two controllers under paired exogenous inputs and output one measured contrast and its cohort; this tiny fixture is an integration test, never a paper effect estimate.

**Release decision.** Require all core science/engineering gates, actual held-out benchmarks, actual measured WebRTC validation, working interactive UI, automated clean reproduction and a complete manuscript. Optional Mode B credentials do not block credential-free Mode A; the integration still needs a usable documented path. A pending physical validation blocks claims requiring physical output; a mathematically disproved conjecture closes honestly when its claim is corrected. Track human author approval separately.

## Expected outputs

`research/VERIFICATION_MATRIX.csv`, `experiments/manifests/verification/`, machine-readable stage receipts, populated root `ACCEPTANCE_TESTS.md` and `BUILD_STATUS.md`.

## Acceptance criteria

Every required gate is verifiably passed before declaring technical completion. Unavailable evidence produces incomplete status. Publication readiness additionally requires scope-appropriate external judgment, verified packaging requirements and accurate author status.

## Verification commands

Run from the implementation repository. Create the specified checks as part of this assignment where they do not yet exist. Record command, exit status and evidence path in the repository’s `BUILD_STATUS.md`. With uv-managed Python, `uv run --frozen python` can replace `python` after setup.

```text
python scripts/workflow.py test
python scripts/workflow.py reproduce --tier smoke
python scripts/verify_stage.py release
```

## Failure handling and prohibited shortcuts

Return the smallest failing trace or missing evidence ID and a remedy. Run independent checks and keep invalidated results visible. Do not use code line counts, screenshots alone, green unit tests alone or file existence as release evidence.

## Proceed when

Release only the tier supported by the named evidence; give pending human items to 23.
