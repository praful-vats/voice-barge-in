# 07 · Theorem audit and formal counterexamples

**Assigned role** — Proof reviewer and formal-methods engineer.

**Objective** — Check every mathematical claim against assumptions and independent small models.

## Prerequisites and required inputs

Read `research/OPTIMAL_STOPPING.md`, `research/RECONCILIATION_PROTOCOL.md`, `research/THEOREMS.md`, `research/COUNTEREXAMPLES.md` and `research/ASSUMPTIONS.md`. Reopen after 11–13.

**Dependencies** — A standard-library finite enumerator is sufficient for bounded checks. Use TLA+/TLC if viable; pin any checker and model configuration.

## Implementation instructions

Create stable IDs with quantified statements, domains, boundary cases, assumptions, dependencies, proof text, status (proved under assumptions / conjecture / disproved / empirically checked only) and reviewer notes. Trace each inequality and induction step. Check whether delay is observed or estimated, whether action changes transition laws, whether posterior alone is sufficient, and whether horizon bounds depend on reliable delivery or consensus about clock epochs.

Independently enumerate small stopping trees to verify Bellman values; use exact rational arithmetic on tiny instances. Search probability/cost grids for lack of single crossing and include a reproducible witness on failure. Stress zero time remaining, zero loss costs, nearly certain beliefs, no signal, infinite delay outside bounded domains, coarse alignment and long ACK gaps. For protocol checks enumerate drop, duplicate, reorder, stale epoch, cancel/release interleaving, dispatcher crash and permanent receiver outage. State explored bounds, reachable-state count, initial states and fairness assumptions. Liveness claims must name fair recovery and delivery assumptions; withdraw unconditional liveness under permanent partition.

Implement a runnable model plus a negative control (e.g. remove fencing or the contiguous-prefix guard). The model checker must find a failing trace for the intentionally weakened version. Translate a witness into an executable test. Cross-check model transitions against implementation traces after 13. Distinguish finite exploration, numerical support and a general proof in the manuscript.

## Expected outputs

`research/PROOF_VERIFICATION.md`, updated `research/THEOREMS.md` and `research/COUNTEREXAMPLES.md`, `formal/check_models.py`, model definitions/configuration and witness traces under `formal/`, mapped paper statements.

## Acceptance criteria

Every mathematical claim has an explicit status. A checker validates the intended bounded model and rejects its negative control. Record actual states explored, solver limits, convergence evidence and unresolved proof steps.

## Verification commands

Run from the implementation repository. Create the specified checks as part of this assignment where they do not yet exist. Record command, exit status and evidence path in the repository’s `BUILD_STATUS.md`. With uv-managed Python, `uv run --frozen python` can replace `python` after setup.

```text
python formal/check_models.py --suite small
python formal/check_models.py --suite negative-control --expect-witness
python scripts/verify_stage.py proofs
```

## Failure handling and prohibited shortcuts

Save a minimal witness and downgrade any invalid claim. If TLC is unavailable, provide the executable equivalent model and record its limits; if independent expert review is needed, queue it in 23. Do not report a numerical grid or bounded verification as a proof over an unbounded state space.

## Proceed when

Use scoped results for implementation. Close the proof gate after mapping checks to the implemented protocol; open conjectures can remain explicitly excluded from proved claims.
