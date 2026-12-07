# 14 · Preregister, freeze and execute the experiment

**Assigned role** — Experimental design lead and benchmark operator.

**Objective** — Turn six questions into a frozen protocol, then run and preserve every attempted benchmark.

## Prerequisites and required inputs

Use `research/RESEARCH_QUESTIONS.md`, scope and proof status, `research/BASELINE_REGISTER.csv`, 09–13 configs, testbed measurement plan in 16 and metric contract in 15. Draft the design before pilot; 15’s metric definitions are a design input available independently of its analysis run.

**Dependencies** — Lockfile, simulator/runner, immutable split manifest, validated analysis code, disk/time budget, integrity check and pilot traces.

## Implementation instructions

Build a factor table: controller A–F/oracles × network profile × user-event type × stop site/flush mode × ACK cadence/alignment × tool policy/provider capability. Avoid an unpowered full Cartesian product. Block by network family, pair comparable methods within identical exogenous worlds and declare the primary contrasts, weights and interaction slices. Track both unique sessions and method replays. Reserve separate components for acoustic model calibration, network calibration, controller tuning and final inference. Split by speaker/recording/session family and trace/site as applicable; disjoint seeds alone do not prevent content leakage.

Create development, calibration, validation and held-out manifests. Version scenario generator, weighted mixture of H₀/H₁, duration distributions and fault schedules. For testbed, randomize method order within repeatable trace blocks, measure realized conditions, counterbalance machine/browser warm-up and separate pilot from validation recordings. Never calibrate the simulator on the traces used to validate its fit. Compare event distributions, errors and mismatch patterns against reserved WebRTC traces using predeclared tolerances.

Start the initial experimental matrix at approximately **10,000 unique simulated sessions overall**, with documented allocation per stratum; support 1k, 10k, 100k and configurable larger runs. Pilot separately. Estimate budgets and Monte Carlo precision; derive effective sample per reported endpoint at p95/p99, including eligible true interruptions and cluster effects. Use a precision plan or externally motivated stopping rule decided before unblinding. Do not treat 10k spread over all cells as 10k per tail. Mark underpowered strata insufficient rather than silently pooling. Declare false-stop tolerances, minimum interesting effects, CIs, familywise handling, missing data, censoring, operational failures, exclusions and resource limits. Capture confounds and negative controls for each RQ.

Run sweeps over delay/asymmetry, correlated noise and loss, evidence quality, cost weights, ACK cadence, speculation cap, stale telemetry, alignment errors, provider faults and output buffering. Include ablations removing network inputs, ACKs, causal barriers, local stopping and correlated observation modeling. Hold out profile parameters or entirely new regimes for distribution shift. Worst cases include long partitions, missing final ACK and ambiguous irreversible effect. Record which are stress scenarios outside intended distributions.

Preregister in a timestamped immutable local manifest containing split/config/code/analysis hashes and declared targets. Store final benchmark attempts in unique directories. Save run/session IDs, planned and attempted conditions, Git revision and dirty diff hash/source snapshot, RNG scheme, configs, software/hardware, OS/runtime, model assets, wall start/end, params, events, status/error and integrity hashes. Fail interrupted sessions explicitly. Resume by identity; verify completed shard hashes and create new attempt IDs for retries. Do not replace originals.

### Freeze record and estimand example

Specify a primary within-world RQ1 contrast as the difference between the two methods' marginal p95 overlaps on the same eligible H₁ worlds, with predeclared stratum weights. In a separate H₀ cohort compare false-stop risks under the same target mixture. Register the directions, confidence procedure, meaningful overlap reduction and false-stop margin together. Treat this as a candidate design and record any justified replacement before freeze. Save split IDs, denominators, protocol version, code/config/metric digests and freeze timestamp separately from any results. Make the runner refuse a held-out batch when a frozen input changed.

## Expected outputs

`research/EXPERIMENT_PROTOCOL.md`, `experiments/configs/{smoke,pilot,initial,large}.yaml`, `experiments/configs/splits/`, frozen protocol and run receipts in `experiments/manifests/`, immutable `experiments/results/`, `tests/experiment_protocol/`.

## Acceptance criteria

Before final execution demonstrate disjoint splits, paired seed matching, exact denominators, authorized runtime budget and frozen primary endpoint rules. After execution reconcile planned, attempted, valid, censored and failed counts, and verify raw hashes.

## Verification commands

Run from the implementation repository. Create the specified checks as part of this assignment where they do not yet exist. Record command, exit status and evidence path in the repository’s `BUILD_STATUS.md`. With uv-managed Python, `uv run --frozen python` can replace `python` after setup.

```text
python scripts/workflow.py simulate --config experiments/configs/pilot.yaml
python scripts/workflow.py benchmark --config experiments/configs/initial.yaml --freeze
python scripts/workflow.py benchmark --config experiments/configs/initial.yaml --run-frozen
python scripts/verify_stage.py experiment
```

## Failure handling and prohibited shortcuts

Spend a shortfall on predeclared priority contrasts; report lost precision and retain the original plan. A post-freeze correction gets a version, rationale and fresh held-out cohort or exploratory designation. Do not select favorable seeds, tune on test data or drop failures to improve success rates.

## Proceed when

Pass sealed results and a design-deviation log to 15. A partial pilot never substitutes for the executed benchmark.
