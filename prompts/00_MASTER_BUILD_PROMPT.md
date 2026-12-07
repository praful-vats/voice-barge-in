# 00 · Master research and engineering build prompt

**Assigned role** — Research lead and autonomous implementation engineer.

**Objective** — Build and evaluate **Delayed-Channel Barge-In Control and Causal State Reconciliation for Full-Duplex Voice Agents** in a repository named `delayed-channel-voice-control`. Establish which claims survive measurement, proof and independent inspection. Begin with research discovery.

## Prerequisites and required inputs

The extracted kit contains 24 numbered assignments and three project-control files. Work from the repository root. If the kit is your only input, all implementation artifacts start unbuilt. Use the accompanying prompts for the detailed contracts. Preserve the kit as instructions, for example under `prompts/`.

**Dependencies** — A writable local workspace and shell suffice for discovery and design. Python 3.12, uv, a JS toolchain, a browser, Linux netem and LaTeX enter at their specified stages. No paid account is required for the core experiment.

## Implementation instructions

### First action

Start the discovery log before writing algorithms. Identify the nearest published method or implementation for (i) detecting barge-ins, (ii) truncating unplayed responses, and (iii) settling external effects after interruptions. Record which specific comparison would establish a contribution. If discovery is offline, inventory the verification queue and proceed with independently testable engineering.

Inspect the workspace, repository status and existing instructions. Locate the pack relative to your working directory. In an empty workspace create the named project. Inside an existing project use that project without nesting another Git checkout. Initialize Git if absent. Preserve the user's changes and identity. Merge the three control templates into the repository root where appropriate. Write the working objective, available tools, first evidence record and first runnable action to the status ledger. Do not mark a research result at bootstrap.

### Run order and dependency gates

Numbers identify owners of work, not a schedule of 24 consecutive approvals. Use this table even when resuming midway. Read `ACCEPTANCE_TESTS.md` for evidence that closes each gate. Execute ready work without waiting for a routine decision.

| Wave | Assignments and order | What this unlocks |
|---|---|---|
| Discovery | 01 charter → 02 search and verify → 03 challenge novelty | Distinguish verified overlap, researchable gaps and unresolved searches. Provisional questions can support engineering while claims are withheld. |
| Model | 04 time/events → 05 stopping and 06 horizons/effects → 07 proof review | Versioned variables, observability, protocols and claim statuses. Revisit 07 with implemented solvers and state machines. |
| Bootstrap | 08 contracts and CLI after 04. Start 18 tests, 19 provenance and 20 manuscript skeleton here. | Frozen event envelope, first failing behavioral tests, empty evidence registers and buildable draft. |
| Vertical slice | 09 simulator → 10 baselines. Implement 11 using 05, 12 using 06, then 13 using 06 and 12. | One reproducible interruption with media, decision, acknowledgment, context and tool history. |
| Pilot and bridge | 14 protocol draft before pilot; 16 controlled WebRTC after 08/10/12/13; 17 observatory after traces exist. Finalize 07 and integration gates in 18. | Calibration traces, working service and browser, matched observation boundaries. |
| Frozen evaluation | Finish 14 preregistration; freeze testbed/evaluation configuration, metric code and hash. Pass 18 core gates and 19 smoke reproduction; execute benchmark under 14; collect held-out testbed observations under 16; run 15 on sealed artifacts. | Paired estimates, uncertainty, failures and reproducible plots. Keep simulated and measured populations distinct. |
| Paper and release | 20 populate manuscript → 19 full clean reproduction including paper → 21 adversarial review → remedy and rerun affected gates → 22 submission packaging → 23 author verification. | Evidence-indexed submission candidate. Gather manual items in 23 throughout. Public submission requires the author. |

If a dependency fails, retain failing evidence, fix the smallest causal defect and run its gate again. A narrowed theorem or null result can pass scientific review. A missing heatmap, unchecked proof or unexecuted testbed cannot pass on that basis. Keep the original run immutable on retries.

### What the completed project looks like

A researcher runs one controlled call. The agent starts giving a scripted answer, the user supplies a backchannel and later interrupts mid-word. The browser records decoded/render-block evidence, the controller records the information it had at decision time, and cancellation crosses an impaired connection. In the replay, selecting the interruption aligns the two audio signals with the classifier score, cancellation arrival and the remaining device tail. Selecting the cutoff shows the last fully supported text span and the uncertainty about the next word. Selecting a tool shows its authorizing event, whether it depended on a spoken span, and the journal entry or unresolved external outcome. Make each inspection possible from one real run ID.

A second researcher runs a comparison on the same exogenous scenarios, opens a published figure, follows a plotted point to the paired sessions and regenerates the LaTeX table from their manifests. Either researcher can inspect a failure or an unfavorable comparison. The distributable products are the scientific repository, offline runner, instrumented WebRTC testbed, trace observatory, raw evidence with integrity metadata, checked manuscript and submission candidate.

### Operating contract

Use the workflow `setup, doctor, test, simulate-smoke, simulate, benchmark, analyze, figures, formal-check, testbed, dashboard, paper, reproduce`. Phase 08 supplies a cross-platform Python driver; phase 19 supplies clean-environment orchestration. Include user-facing commands, setup costs and tier-specific requirements in the README. Keep stage validators substantive. For written stages, check schema, claim-to-source relationships and missing-evidence flags, then read and adjudicate the science. A passing file checker cannot prove a theorem or a novelty claim.

Use distinct identifiers for protocol revision, run, session, response, tool, theorem and paper claim. Archive source inputs, commands, environment, logs, checksums, reasons for exclusion and failed attempts. Seek human action only for genuine permissions, evidence, external accounts, hardware, author or expert decisions. Finish the other work first. Do not publish or incur charges on the author's behalf.

## Expected outputs

Implementation repository with the complete directory map in 08, every research file specified in the subordinate prompts, an evidence-bearing `BUILD_STATUS.md`, and the release outputs from 19–23. The prompt package itself is an input.

## Acceptance criteria

Demonstrate the call inspection and the figure-to-sessions audit on actual saved artifacts. All scientific gates in `ACCEPTANCE_TESTS.md` have evidence, held-out benchmarks and real media transport have executed, and unresolved claims are correctly scoped. Report core, live testbed, reproducibility, manuscript and author-approval states separately.

## Verification commands

Run from the implementation repository. Create the specified checks as part of this assignment where they do not yet exist. Record command, exit status and evidence path in the repository’s `BUILD_STATUS.md`. With uv-managed Python, `uv run --frozen python` can replace `python` after setup.

```text
git status --short --branch
python scripts/workflow.py doctor
python scripts/workflow.py reproduce --tier smoke
python scripts/workflow.py reproduce --tier full
python scripts/verify_stage.py release
```

## Failure handling and prohibited shortcuts

If bootstrap lacks Python, keep working on discovery and specifications and identify the exact missing executable. Reproduction commands become runnable after 08/19. Continue through any other ready branch. Never fabricate a run receipt, insert demo measurements in the UI, assume novelty, or auto-submit.

## Proceed when

Start 01 and 02 now. End implementation only when completed gates have evidence and every actual blocker has a named remedy, owner and impact.
