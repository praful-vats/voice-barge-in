# Build status and resume ledger

**Assigned role** — Acting research maintainer. Update this file at every milestone.

**Objective** — Keep an honest, restartable state for implementation of the voice-control research project.

## Prerequisites and required inputs

Inspect actual workspace files, commands, manifests and existing status before changing anything. This distribution supplies instructions; the initial rows below refer to the future implementation repository.

**Dependencies** — Plain Markdown initially, stage and run receipts after bootstrap. Times are recorded in UTC with timezone.

## Implementation instructions

## Initial state

**Prompt kit available. Implementation has not been evaluated by this template.** On a fresh repository use the initial entries below. On an existing repository reconcile them against current artifacts before changing status.

| Milestone | Initial state | Evidence to attach when executed |
|---|---|---|
| 01–03 discovery and contribution | not started | Charter, search log, verified nearest comparators, decision record |
| 04–07 formal model and proofs | not started | Assumption and theorem IDs, derivations, executable witnesses, proof status |
| 08 architecture and bootstrap | not started | Environment report, schema and CLI checks, dependency locks |
| 09–11 simulator and controllers | not started | Smoke trace, parity report, A–F register, decision replay |
| 12–13 conversation and tools | not started | Restart/reconnect tests, conditional invariants, independent effect journal |
| 14 experimental protocol and execution | not started | Frozen hash, session allocation, held-out manifests and immutable run counts |
| 15 estimates and figures | not started | Analysis hash, paired estimates, CIs, raw-data links |
| 16 actual WebRTC testbed | not started | Measured calls, calibration/validation traces, scope and uncertainty |
| 17 observatory | not started | Genuine recorded trace opened, correlated selection and rerun/export tests |
| 18 verification | not started | Versioned cases, negative controls, test reports and remaining gaps |
| 19 reproducibility | not started | Clean smoke/full evidence, separate capture tier status |
| 20 manuscript | not started | Draft/final build logs, claim index, generated results |
| 21 review | not started | Findings, remediation and retrace evidence |
| 22 technical packaging | not started | Official policy check date, clean source build and manifest |
| 23 human verification and author approval | not requested | Specific remaining decisions and verified approvals when supplied |

## Update protocol

Use states `not started`, `in progress`, `passed`, `failed`, `blocked`, or `superseded`. Track an explicit `partial` evidence note where some subgates pass; keep overall state in progress or blocked. Versions superseding a failed run link to it. Record one append-only attempt row per command or meaningful milestone:

| UTC start/end | Phase / revision | Actual command and cwd | Exit / status | Inputs / hashes | Evidence path / run ID | Finding / affected claim | Next action |
|---|---|---|---|---|---|---|---|

Track genuine blockers separately:

| ID | Failed prerequisite and evidence | Impacted gate/claim | Already attempted fixes | Exact remedy and owner | Independent work ready |
|---|---|---|---|---|---|

Track release dimensions separately: offline core, held-out benchmark, real WebRTC, browser observatory, reproduced manuscript, technical archive, independent expert assessment when needed, and author approval/publication. A positive or negative RQ outcome belongs in the claim ledger, not in the software pass/fail field.

**First action in an empty workspace.** Inspect repository and tool availability; initialize only if needed, set up root templates, run 01 and start 02's search log. When resuming, derive the next action from 00's dependency table and last valid evidence. Append the exact restart command here after it first exists. Implement a `status` validator that rejects a passed row without a valid receipt or attestation of the appropriate kind.

## Expected outputs

This root `BUILD_STATUS.md`, immutable per-attempt receipts under `experiments/manifests/`, current gate evidence and named next action.

## Acceptance criteria

Statuses correspond to real artifacts, times, commands, source revision and claim limits. Initial state contains no simulated test or experiment results. Release and submission states are separately observable.

## Verification commands

Run from the implementation repository. Create the specified checks as part of this assignment where they do not yet exist. Record command, exit status and evidence path in the repository’s `BUILD_STATUS.md`. With uv-managed Python, `uv run --frozen python` can replace `python` after setup.

```text
git status --short --branch
python scripts/verify_stage.py status
```

## Failure handling and prohibited shortcuts

Before 01 bootstraps the validator, record the manual repository inventory. Record genuine failures with exit/status and do not overwrite them on retry. No invented elapsed times, fabricated benchmark numbers, prechecked approvals or hypothetical command receipts.

## Proceed when

Resume the next ready gate. Completion is possible only under the acceptance matrix and final scientific quality gate.
