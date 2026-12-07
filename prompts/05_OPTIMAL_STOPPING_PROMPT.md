# 05 · Sequential evidence and delay-conditioned optimal stopping

**Assigned role** — Applied mathematician specializing in optimal stopping.

**Objective** — Formulate a finite, executable decision problem and test whether estimated delay changes a justified stopping region.

## Prerequisites and required inputs

Read `research/MATHEMATICAL_MODEL.md`, `research/ASSUMPTIONS.md`, `specifications/observability.csv` and RQ1–2.

**Dependencies** — Python 3.12 for analytic sanity checks; NumPy/SciPy for numerical work after bootstrap. Derivations are a separate deliverable.

## Implementation instructions

Define H₀ for silence, noise, echo, backchannels and other non-interruptions; H₁ for a genuine interruption. Choose whether one latent label persists per opportunity or evolves as a Markov state and specify its prior. Specify Xₜ and filtration Fₜ, wall-clock horizon H, evidence cadence, delay belief Δ̂ₜ with freshness/uncertainty, action set and feasible stopping times. Include natural termination, misses and no decision.

Begin with Sₜ = Sₜ₋₁ + log[f₁(Xₜ|history)/f₀(Xₜ|history)] for simple hypotheses with correctly specified predictive densities. Derive posterior odds from prior odds and the joint likelihood. Spell out when the fixed classical SPRT calibration applies; inspect correlation, stationarity, uncertain likelihoods and zero density. If a learned score is a calibrated posterior, address the training prior and repeated use of overlapping data. Do not accumulate posterior logits as independent LLRs.

Define a loss with units and cost weights. Charge false stops, missed interruptions, elapsed decision time, simultaneous voiced playback and optional recovery. Allocate past overlap as accrued running cost and future residual as terminal cost conditional on intervention. For state z (belief, delay estimate, buffer, remaining speech/horizon and any necessary correlation state), derive Qstop=gₛ(t,z), Qwait=c(t,z)+E[V(t+1,Z′)|z,wait], V=min(Qstop,Qwait). Define H’s explicit feasible terminal alternatives, including no stop and its miss cost. State transition and emission laws, observable projections, priors and conditional independence; if z is insufficient, augment it or label the solver approximate. Verify that the same future interval is charged only once. Include a user who finishes before cancellation and a response that ends naturally.

Define monotonicity by set inclusion at fixed time/belief and other comparable state. A scalar boundary additionally needs an ordered score with a single crossing in that score. Analyze the sign of Qstop−Qwait as delay changes, including continuation value. Try a posterior-independent residual cost added to both future action paths; under explicit conditions this can cancel. Search for a finite bounded counterexample with early natural stop, changing information value or an ineffective late cancel. Publish the smallest transition/cost table with hand-checkable Bellman values if found. If a theorem requires single-crossing assumptions, establish them from primitives or clearly state that they are sufficient assumptions. Compute policy grids, grid-refinement and horizon checks on small models. Compare with exhaustive decision-tree enumeration.

### Challenge instance for the direction of the boundary

Re-derive this small design fixture as a guard against sign errors. A voiced episode has two time units remaining. Under H₁ the user keeps speaking until the end. One unit of overlap costs one loss unit; under H₀ stopping a still-speaking agent costs one unit. A decision now applies after d time units. Waiting one unit reveals H exactly, after which the controller can stop on H₁ or let the episode end. For 0 ≤ d < 2 and posterior p, evaluate the two options using c_stop = (1−p) + p·min(d,2) and c_wait = p·min(1+d,2). At p=0.6 compare d=0 with d=1.5. Compute the boundaries, including ties, and explain how loss clipping at natural termination changes the value of acting early. Test this instance with independent rational arithmetic. Record it as a synthetic model check under its assumptions. A claim about measured conversational behavior needs separate evidence.

## Expected outputs

`research/OPTIMAL_STOPPING.md`, updates to `research/MATHEMATICAL_MODEL.md`, `research/THEOREMS.md`, `research/COUNTEREXAMPLES.md`, `formal/stopping/`, expanded `paper/sections/mathematical_framework.tex`.

## Acceptance criteria

Document assumptions, definitions, lemmas, derivation, finite termination, proof obligations, sensitivity to costs and correlation, an exactly solvable instance and numerical agreement at stated tolerance. Flat, reversed and disconnected stop regions can be valid results.

## Verification commands

Run from the implementation repository. Create the specified checks as part of this assignment where they do not yet exist. Record command, exit status and evidence path in the repository’s `BUILD_STATUS.md`. With uv-managed Python, `uv run --frozen python` can replace `python` after setup.

```text
python scripts/verify_stage.py stopping-model
python formal/stopping/check_small.py
```

## Failure handling and prohibited shortcuts

If no defensible monotonic theorem is proved, publish the failure or restrictions and allow 11 to implement a numerical/empirical policy with that label. Never impose a decreasing threshold to prove it is optimal or compare a clairvoyant optimum to a deployable rule as equivalent information.

## Proceed when

Hand the solver contract and proof statuses to 07 and 11.
