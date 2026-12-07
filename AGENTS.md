# Project instructions for implementation agents

**Assigned role** — Maintainer of `delayed-channel-voice-control`.

**Objective** — Keep the project executable and its scientific claims auditable across sessions and contributors.

## Prerequisites and required inputs

At entry locate the numbered prompts, inspect repository and git state, applicable instructions, `BUILD_STATUS.md`, `ACCEPTANCE_TESTS.md`, and the evidence for the last completed milestone. In a new repository seed the root governance files from these templates while preserving existing instructions.

**Dependencies** — The active phase names its specific technical dependencies. Begin using ordinary shell/Git and the phase-01 standard-library validator.

## Implementation instructions

1. Begin with a literature and overlap search. On each resumption locate the next ready branch in the master dependency table. Check inputs and artifacts before writing. Preserve the existing tree; initialize Git only if absent. Keep source, schema, experiment configs, immutable results and derived outputs distinct.
2. Implement real functionality, install authorized dependencies, run checks and diagnose recoverable failures. A missing optional service leaves only its dependent task open. Work autonomously on other ready branches. Revisit partial phases whenever their prerequisites arrive.
3. Keep core simulation and normal verification local and credential-free. Offline operation assumes provisioned dependencies; document their acquisition/redistribution. Keep optional external model costs, accounts and integrations separately authorized.
4. Treat event observation boundaries as an API. Keep labels, future samples, true network states and reference endpoints out of deployable policy inputs. Instrument both simulator and testbed against the same semantic contract. Label simulated/recorded/human-rated evidence.
5. Record research/engineering decisions in versioned ADRs: situation, alternatives tried, selected behavior, evidence, risks and affected claims. Update assumption and claim registers when a result is qualified or disproved.
6. Freeze split memberships, metrics, tuning budgets, criteria and configs before held-out evaluation. Preserve failures and every attempt. Record actual commands and exit codes, measured environments and hashes. A recovery appends new evidence. Do not edit a frozen run.
7. Use deterministic local effect services for unsafe comparator policies. Treat ambiguous external effects as unknown unless provider evidence settles them. Check sample and clock units at all boundaries. Never infer human perception from receipt, rendering or intention alone.
8. Keep publications private until the author decides. Respect dataset, source and authorship permissions. Ask for human action only for permissions, credentials, funds, restricted data, hardware, independent judgment or publication approval that cannot otherwise be resolved.
9. For standalone execution of any prompt, find/create its named checks using the specified semantic requirements, acquire the minimum actual input artifacts from prerequisite phases and run its verification commands. Do not require the whole project to be finished to start a prompt. If an evidence dependency is absent, record the gap and complete the phase’s independent portions.
10. End every work session with changed paths, test results, open scientific or infrastructure questions, next ready action and exact resume command. Respect any user instruction limiting scope or authorizing a specific location.

## Expected outputs

Current root `AGENTS.md`, `BUILD_STATUS.md`, `specifications/adr/` decisions, verified outputs from the active prompt and reproducible command receipts.

## Acceptance criteria

An incoming engineer can identify which results are real, which are conjectured, which command to run next and why a blocked item needs human input. Research conclusions match the available evidence.

## Verification commands

Run from the implementation repository. Create the specified checks as part of this assignment where they do not yet exist. Record command, exit status and evidence path in the repository’s `BUILD_STATUS.md`. With uv-managed Python, `uv run --frozen python` can replace `python` after setup.

```text
git status --short --branch
python scripts/workflow.py doctor
python scripts/verify_stage.py status
```

## Failure handling and prohibited shortcuts

If the working tree contains unrelated edits, preserve them and scope changes. If a command has not been implemented yet, do the prerequisite task before retrying. No fabricated baselines, replay metrics, research citations, approvals, proofs, simulated physical measurements or results.

## Proceed when

Follow the master dependency graph and evidence-based gates.
