# 11 · Implement the adaptive interruption controller

**Assigned role** — Sequential decision and streaming inference engineer.

**Objective** — Ship the delay-conditioned rule justified by the model and measure the cost of applying it online.

## Prerequisites and required inputs

Read `research/OPTIMAL_STOPPING.md`, `research/PROOF_VERIFICATION.md`, `research/BASELINE_REGISTER.csv`, the observation schema and simulator fixtures.

**Dependencies** — Finite-horizon solver, NumPy/SciPy, online feature adapter, deterministic calibration split and baselines A–E.

## Implementation instructions

Implement belief update and finite-horizon value iteration or backward induction. Persist axes (time, belief, delay, optional occupancy/correlation state), transition kernel hash, training split, costs, value/policy table, action tie convention and version. When dimensions require approximation, document aggregation and residual/error checks against small exact instances. Never interpolate across incompatible model versions. If the stop set is disconnected, store the action region directly. No monotonic smoothing unless justified and separately evaluated.

Build an estimator using only timestamped information available at decision: RTT estimates, recent control acknowledgments, jitter/occupancy proxies, action location and telemetry age. Use uncertainty intervals, stale-telemetry handling, horizon expiration and a precommitted fallback. Test asymmetric equal-RTT paths that cannot be distinguished by the estimator. Avoid feeding remote playout truth to the controller. Provide bounded per-frame work, explicit warmup and offline model/table construction distinct from runtime latency.

Log evidence features or reproducible references, log-likelihood increment, posterior, estimated delay/uncertainty, Qstop/Qwait, chosen action, model ID, observation timestamp and decision duration. Quantify calibration error and shift; compare to network-blind and oracle-delay variants on labeled partitions. Verify small exact cases, no-information horizon, zero/large false-alarm cost and late observations. Benchmark inference with tracing on/off and report distributions.

## Expected outputs

`src/voice_control/controllers/adaptive.py`, estimator and table builder in `controllers/`, `experiments/configs/methods/adaptive.yaml`, `tests/controllers/`, `docs/controller.md`, versioned policy asset manifest.

## Acceptance criteria

Policy and exhaustive solver agree on small instances; estimator/decision are causal and deterministic. Injecting future test labels cannot change a decision prefix. Logging is sufficient to regenerate an observed decision. Unknown operating points or stale telemetry have a tested response.

## Verification commands

Run from the implementation repository. Create the specified checks as part of this assignment where they do not yet exist. Record command, exit status and evidence path in the repository’s `BUILD_STATUS.md`. With uv-managed Python, `uv run --frozen python` can replace `python` after setup.

```text
python -m pytest tests/controllers -q
python formal/stopping/check_small.py
python scripts/verify_stage.py adaptive
```

## Failure handling and prohibited shortcuts

If theory fails to justify optimality, keep the implemented method with a precise approximate/empirical label. Report runtime budget violations and compare fallback behavior. Do not force a lower threshold at higher RTT, silently extrapolate, or give F richer acoustic evidence without a matched ablation.

## Proceed when

Release F and its model asset hashes for calibration/freeze in 14.
