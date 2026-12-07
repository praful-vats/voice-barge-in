# 15 · Metric definitions, uncertainty and figures

**Assigned role** — Statistical analyst and reproducible graphics author.

**Objective** — Implement the estimands before freeze, then estimate effects and precision from immutable recorded data.

## Prerequisites and required inputs

For design read `research/RESEARCH_QUESTIONS.md`, 04’s timing model, 06’s alignment model, 10’s method register and 14’s draft. For analysis additionally require sealed manifests and status tables; testbed estimates require measured traces.

**Dependencies** — SciPy, NumPy, one dataframe library, PyArrow, Matplotlib and a seeded bootstrap. Keep metric implementation independent from simulator policy code.

## Implementation instructions

Create a machine-readable dictionary with formula, population, clock/reference, units, denominator, aggregation/quantile convention, missingness/censoring treatment and associated RQ for **every** metric. Define opportunity matching windows, attribution and at most one primary decision per opportunity. Make no-stop, end-of-response and zero-denominator outcomes visible. Score proxy overlap separately from human judgments.

| Metric family | Required estimands and units |
|---|---|
| Overlap and timing | On H₁ opportunities, integrate concurrent voiced samples over the episode, convert to ms, report p50/90/95/99 under the frozen weighting. Include misses through natural end where observable. Report onset→decision, issue→receipt and residual voiced output/tail after apply in ms with event-conditional denominators. Distinguish undetected, unmeasured and right-censored. |
| Detection and suppression | TP, FP, FN at the opportunity level; false-stop rate FP/eligible H₀, miss FN/eligible H₁, precision TP/(TP+FP), recall TP/(TP+FN). Backchannel suppression = labeled backchannels incorrectly stopping the agent / eligible backchannels; report gated user-voiced samples/offered user-voiced samples separately. State any alternate interpretation. |
| Conversation | Compare snapshot at fixed event/time with reference eligible prefix R and committed C in identical text units. Count divergent sessions/evaluable snapshots at the declared unit; per snapshot stale=max(C−R,0), excess trimming=max(R−C,0) for true prefixes; for differing texts use longest common prefix and count both suffixes. Report divergent tokens and mapped audio ms, absolute and signed error, over-truncation/stale-state incidence, finalization−cancel latency ms, ACK interval width samples/ms (and coverage versus reference). Uncertain intervals yield bounds, not exact errors. |
| External tools | Count effects with invalidated causal basis / externally observed effects for orphan rate, early release / governed release decisions for premature commitment, extra external effects / logical attempts at a unique eligible operation (define cohort). Report compensations / eligible executed actions, failed compensations / attempted compensations and authorization violations as counts and rates. Report commit-barrier delay in ms from readiness excluding the studied barrier, settled-eligible fraction, timeouts and ambiguous outcomes. Classify using independent audit events and time-of-decision semantics. |
| Resource costs | Process CPU seconds / elapsed seconds (document core normalization), peak and steady RSS MiB, bytes/session above matched baseline with byte layer identified, ACK bytes/s and bytes/session, event count/active processing seconds, controller decision compute μs (wall and/or CPU), simulated sessions/s and realtime factor. Separate initialization, IO, tracing and warm measurement. |

Distinguish difference of marginal p95s from p95 of paired differences. For a paired policy contrast resample entire exogenous session clusters jointly across methods; preserve stratum mixture weights and hierarchy (speaker/trace/call/day as applicable). Report effect size in interpretable units with confidence interval, raw N, effective tail count, failed/censored/open-bound cases and direction of benefit. Use exact/binomial or cluster-aware methods for rare safety outcomes; zero observed events needs an upper bound with a justified unit of independence. For tails use order-statistic/binomial rank intervals when justified, paired cluster bootstrap otherwise; diagnose few unique tail events and do not advertise unsupported p99 precision. Pre-specify CI level/replicates, seed, simultaneous error control for confirmatory families or explicitly label exploratory analyses. A hypothesis decision must use its registered margin and sign. Investigate sensitivity to nonrandom failures, censoring and weighting; publish worst/best-case bounds if identification fails.

Generate overlap histograms and ECDFs, feasible false-stop vs overlap Pareto points, stop boundary/regions vs estimated delay, jitter sensitivity, context error, tool safety **and availability**, ablation effects with CIs, computational overhead and simulator/testbed agreement. Show denominators, units, intervals, operating point and evidence class. For recorded realizations connect the visual data table to code/config hashes and manifest IDs, export vector PDF/SVG plus machine-readable data. No chart can read handwritten result constants.

## Expected outputs

`research/METRICS.md`, `specifications/metrics.csv`, `src/voice_control/metrics/`, `experiments/analysis/`, `experiments/figures/`, `paper/figures/`, `paper/generated/`, `tests/metrics/`.

## Acceptance criteria

Hand-calculated truth fixtures validate metrics, including mixed prefixes, zero denominators, no stops and correlated replay pairs. Tables/plots regenerate from sealed runs and equal source aggregates. Every RQ has a supported, null, inconclusive or conditional answer.

## Verification commands

Run from the implementation repository. Create the specified checks as part of this assignment where they do not yet exist. Record command, exit status and evidence path in the repository’s `BUILD_STATUS.md`. With uv-managed Python, `uv run --frozen python` can replace `python` after setup.

```text
python -m pytest tests/metrics -q
python scripts/workflow.py analyze --config experiments/configs/initial.yaml
python scripts/workflow.py figures --config experiments/configs/initial.yaml
python scripts/verify_stage.py statistics
```

## Failure handling and prohibited shortcuts

If uncertainty is too large, report its width and the sample plan for future work. Where physical playback ground truth is unavailable, report proxy-layer measurements with separate calibration uncertainty. Never bootstrap independent audio frames as independent sessions, trim unsuccessful runs without disclosure or mistake a nonsignificant result for equivalence.

## Proceed when

Send validated machine-readable estimates and claim-level provenance to 17, 20 and 21.
