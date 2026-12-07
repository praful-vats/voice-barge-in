# 10 · Interruption, reconciliation and tool baselines

**Assigned role** — Benchmark engineer and competing-methods advocate.

**Objective** — Create strong, fairly tuned reference policies for each mechanism.

## Prerequisites and required inputs

Read the simulator/observation specs, `research/NOVELTY_ANALYSIS.md` and `research/OPTIMAL_STOPPING.md`. Use versioned development and calibration fixtures only.

**Dependencies** — Controller and reducer interfaces from 08, deterministic simulator from 09 and a tuning-budget registry.

## Implementation instructions

Register a stable method ID, algorithm family, action location, information available, model/training source, observation latency, parameter search space, cost and tuning budget for every method. Return timestamped actions and reason codes on the same interface. Use the same evidence encoder across acoustic-information ablations when possible.

| ID | Implementation and fairness check |
|---|---|
| A | Fixed VAD threshold with minimum consecutive speech duration. Define reset, hysteresis and frame cadence. |
| B | Fixed observation window using allowed acoustic/conversational evidence. Fit/calibrate backchannel-vs-interruption discrimination on designated splits. Include inference cost. |
| C | Classical fixed-boundary SPRT with explicit likelihood model, lower accept-H₀ and upper stop boundaries, terminal rule and empirical calibration under dependent frames. |
| D | Simple bounded function of observable delay or occupancy adjusting A/C. Tune slope, cap and missing-telemetry fallback within budget. |
| E | Client-local early mute/stop plus server notification. Match detector and decision site in a factorial where feasible; charge local compute and false-stop recovery. |
| F | Proposed finite-horizon rule provided by 11. Keep a network-blind version with identical evidence as an ablation. |
| Oracle | Mark all truth inputs privileged. A clairvoyant reference must share feasible action sites or report the physical advantage separately. |

For context implement retain-all, server-estimated playout, fixed-duration trim and ACK-confirmed prefix (12 owns the full implementation). Compare against played-duration truncation modeled from verified software if distinct. For tools implement eager dispatch, cancellation-only, conservative barriers and causal dependency tracking (13). Define cancellation-only semantics for dispatched work. Use safe deterministic mock destinations for deliberately unsafe baselines.

Include at least one closest-prior-art challenger from 03, or document exact access/licensing/telemetry limitations and the fidelity of the implemented alternative. Label paper reproduction, documented-behavior emulation and inspired baseline distinctly. Match training data, compute/tuning opportunities, action deadlines and false-stop constraints; report unmatched features separately. Test trivial no-stop and always-stop sanity limits.

## Expected outputs

`src/voice_control/controllers/`, baseline modules in `reconciliation/` and `causal_tools/`, `experiments/configs/methods/`, `research/BASELINE_REGISTER.csv`, `tests/baselines/`, `docs/baselines.md`.

## Acceptance criteria

A–E, context comparators and tool comparators are executable; record explicit pending integration with F/12/13 in an early pass. Final baseline matrix runs through the same driver and charges all methods’ observation/action delays. No held-out tuning.

## Verification commands

Run from the implementation repository. Create the specified checks as part of this assignment where they do not yet exist. Record command, exit status and evidence path in the repository’s `BUILD_STATUS.md`. With uv-managed Python, `uv run --frozen python` can replace `python` after setup.

```text
python -m pytest tests/baselines -q
python scripts/verify_stage.py baselines
```

## Failure handling and prohibited shortcuts

If a competitor cannot run, retain the reason and strongest defensible controlled substitute. Do not certify the complete register until all admissible required methods run. Never label a weaker approximation as the original system or use privileged labels to trigger a deployable baseline.

## Proceed when

Open 11–13 after interfaces stabilize. Final comparative evaluation waits for the complete register.
