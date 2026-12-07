# 18 · Correctness, failure injection and mathematical checks

**Assigned role** — Verification engineer and fault-model reviewer.

**Objective** — Produce behavioral evidence that each promised invariant holds at its claimed layer.

## Prerequisites and required inputs

Start at bootstrap with 04/08 contracts and `ACCEPTANCE_TESTS.md`. Add tests as 09–17 land. Use minimal retained failed traces and model witnesses from 07.

**Dependencies** — pytest, Hypothesis, deterministic scheduling, independent mock receiver, headless browser and bounded model checker.

## Implementation instructions

Build a requirements→test→evidence matrix. Unit-test likelihood and risk arithmetic, terminal decisions, network timings, queue accounting, ACK reducers, horizon alignment, tool transitions and metric denominators with independent hand calculations. Compare optimizers against exhaustive trees and exactly solvable cases; test boundaries, underflow, convergence, grid sensitivity and correlation. Prove properties separately where claimed.

Property-test monotonic contiguous ACK evidence per epoch, idempotent duplicate handling, stable snapshots, commitment only on eligible evidence, valid transitions, unauthorized operations never externally dispatched by the safe policy, and deterministic replay. Generate invalid interleavings and structural holes; shrink failing seeds. Test prefix causality by changing future truth/traffic while holding the observation prefix fixed. Confirm deliberate negative controls fail their targeted checks.

Integration cases: full interrupted session, backchannel without genuine interrupt, cancellation arriving before and after tail, ACK reorder/duplication, partition, client reconnect, stale media, server crash and restart, competing outbox workers, provider commits then times out, compensation fails and replays. Corrupt a raw shard and require analysis to reject it. Kill a benchmark worker and verify attempted vs finished accounting. Use a real browser test for mic-fixture duplex, output graph, source-backed ACK and replay selection. Test missing devices/permissions as a distinct outcome.

Determinism scope: same pinned implementation, architecture/runtime if necessary, seed/config and external inputs. Compare canonical event digests for detailed replay; filter wall-clock/profiling fields into separate metadata. Compare serial vs parallel worker order, detailed vs eligible optimized configs, fresh vs restored reducer, and reports regenerated from immutable data. Empirical WebRTC samples need distribution/calibration checks; exact byte equality applies to replay of recorded inputs, not a fresh live call.

## Expected outputs

`tests/` for unit, property, integration, E2E, metrics and reproduction, `research/VERIFICATION_MATRIX.csv`, `docs/testing.md`, run reports and minimal witnesses in `experiments/manifests/verification/`.

## Acceptance criteria

Every critical invariant has at least one passing positive case and a meaningful failure injection or negative control. Record skipped/xfail, flakiness, platform limitations and reason. Required skipped tests leave the corresponding tier open.

## Verification commands

Run from the implementation repository. Create the specified checks as part of this assignment where they do not yet exist. Record command, exit status and evidence path in the repository’s `BUILD_STATUS.md`. With uv-managed Python, `uv run --frozen python` can replace `python` after setup.

```text
python scripts/workflow.py test
python scripts/workflow.py formal-check
python scripts/verify_stage.py verification
```

## Failure handling and prohibited shortcuts

Retain minimized witnesses, fix product defects and rerun neighboring invariants. If the property was incorrectly specified, version the assumption before rerunning impacted work. Do not weaken assertions to pass, treat test collection as test execution, or use one implementation as its own independent oracle.

## Proceed when

Close core correctness before frozen runs; close real-media and UI gates before 21.
