# 23 · Human verification and release handoff

**Assigned role** — Author liaison and research supervisor.

**Objective** — Minimize human work while preserving independent judgment, permissions and final author control.

## Prerequisites and required inputs

Read the actual `BUILD_STATUS.md`, review findings, measured testbed capability gaps, dataset register, proof statuses and submission package if available.

**Dependencies** — Author or an appropriate independent verifier only for tasks that factually require that person. No standing approval between implementation milestones.

## Implementation instructions

Generate one row per necessary human task with ID, specific reason, exact command or action, required input/access, expected output, verification evidence/path, estimated difficulty, consequence if skipped, owner and current status. Pre-fill all machine-checkable evidence. Give platform-specific examples with actual repository paths and config names. List items only when applicable:

| Trigger | Expected human contribution and evidence |
|---|---|
| Physical playback or human-perception claim retained | Connect specified loopback/reference hardware or obtain appropriate study/participant approvals. Capture a calibrated run and verify uncertainty. If skipped, restrict the paper to the measured graph/loopback boundary. |
| Dataset, recording or external service access is restricted | Rights holder/author verifies permitted uses, supplies authorized data/credentials privately and selects a distribution policy. Cite license/receipt without exposing secrets. Core synthetic/controlled path remains available. |
| Linux impairment privileges unavailable | Owner enables the exact isolated namespace/container capability on the test target; run the named measured trial and verify path/counters. |
| A central proof needs independent expertise | Reviewer reads the exact theorem/assumptions/proof and records objections or a signed/dated assessment. Otherwise downgrade or exclude that theorem. |
| Authorship, license, AI disclosure, account, category or final submission | Author reviews the final PDF, metadata, disclosure and hashes, approves or returns corrections and submits personally when desired. |

Automate installations within authorization, checks, citations, figure generation, LaTeX data entry, archive organization, reruns and phase transitions. For each pending row say which conclusion or tier it blocks. A role-played reviewer is not an outside sign-off. Generate a final handoff giving a one-command replay, one-command full reproduction, artifact index, lessons from negative cases, named limitations and actual author/technical states.

## Expected outputs

`docs/HUMAN_VERIFICATION.md`, `dist/HANDOFF.md`, updated `BUILD_STATUS.md` and submission checklist with verified/pending states.

## Acceptance criteria

Every remaining human item has all requested fields and a real reason. No automated task is handed to the author if the agent can perform it. The handoff distinguishes completed software, scientific coverage and unresolved decisions.

## Verification commands

Run from the implementation repository. Create the specified checks as part of this assignment where they do not yet exist. Record command, exit status and evidence path in the repository’s `BUILD_STATUS.md`. With uv-managed Python, `uv run --frozen python` can replace `python` after setup.

```text
python scripts/verify_stage.py human-checklist
python scripts/verify_stage.py release
```

## Failure handling and prohibited shortcuts

If the required person or resource is unavailable, record impact, continue all independent work, and report the highest genuinely completed tier. Never infer approval from elapsed time, self-certify an independent expert review or publish externally without the author’s decision.

## Proceed when

Close the implementation handoff once verifiable technical work is complete. Final author decisions retain their true pending or approved state.
