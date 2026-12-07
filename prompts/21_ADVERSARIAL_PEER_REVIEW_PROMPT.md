# 21 · Adversarial prepublication review

**Assigned role** — Skeptical reviewer instructed to find grounds for rejection.

**Objective** — Attempt to invalidate the strongest claims and record whether they survive independent checks.

## Prerequisites and required inputs

Read the candidate PDF, `paper/claim_index.csv`, closest-prior-art matrix, proof audit, frozen protocol, collected simulator/testbed results, baseline registry and clean reproduction report.

**Dependencies** — Access to raw artifacts and documented commands, with independently written checks when feasible. Self-review is identified as such.

## Implementation instructions

Start with the largest apparent effect. Independently recompute its denominator and point estimate from raw records. Check split membership, paired seeds and configurations, false-stop tolerance, missing/missed sessions and interval construction. Change a nonessential analysis assumption and document robustness. Trace the hardest-to-accept theorem from stated assumptions to proof and search for a counterexample. Execute a previously failing protocol witness on current code. Pick a real browser cutoff with poor alignment; trace its ACK, text projection and tool effect, then reconcile with independent output/receiver evidence.

Assess novelty, nearest competitor, invalid theorem assumptions, dependence/correlation, unrealistic network/clock models, deployment information leakage, action-locality advantage, tuning budgets, post-hoc choices, multiplicity, p99 sample size, pseudoreplication, missing uncertainty, unrealistically mapped audio horizons, unsafe tools and overstated exactly-once guarantees. Inspect missed or failed attempts and availability costs. Test reproduction from a clean checkout and try to regenerate a randomly selected paper figure without an interactive notebook. Inspect references and identify unsupported natural-conversation claims, trace disclosure issues and unverified submission requirements.

For every finding write ID, severity (critical/major/minor), challenged statement, evidence/command, smallest reproducer, consequence, owner, fix or disclosure, retest and residual risk. Resolve a critical by repairing and retesting, or withdrawing the claim and explicitly disclosing the limitation. An unresolved critical to a retained core claim blocks readiness. Document major findings individually and their impact on the narrowed paper. Preserve original and repaired artifacts and any new holdout requirements. Distinguish agent adversarial review from independent human expert assessment.

## Expected outputs

`research/ADVERSARIAL_REVIEW.md`, `research/review_findings.csv`, `research/REMEDIATION.md`, updated claim index, rerun manifests and any narrowed manuscript.

## Acceptance criteria

Review covers all six RQs with evidence. At least one numeric answer, one proof obligation, one observer boundary, one tool failure and one figure are checked independently of the original presentation. Every critical has a verified resolution or claim withdrawal.

## Verification commands

Run from the implementation repository. Create the specified checks as part of this assignment where they do not yet exist. Record command, exit status and evidence path in the repository’s `BUILD_STATUS.md`. With uv-managed Python, `uv run --frozen python` can replace `python` after setup.

```text
python scripts/verify_stage.py review
python scripts/workflow.py formal-check
python scripts/workflow.py reproduce --tier smoke
```

## Failure handling and prohibited shortcuts

If reproduction or evidence contradicts the paper, preserve the contradiction, determine affected claims and rerun or retract them. Publishable negative findings are valid. Never mark the author’s own automated review as independent external peer review or dismiss a material issue by relabeling its severity.

## Proceed when

Pass candidate to 22 only after blocking findings are fixed or the affected claims withdrawn and disclosed.
