# 03 · Novelty challenge and contribution decision

**Assigned role** — Skeptical related-work reviewer.

**Objective** — Find the closest alternative explanation for every proposed claim and decide what scientific question remains.

## Prerequisites and required inputs

Read `research/RELATED_WORK_MATRIX.csv`, `research/LITERATURE_REVIEW.md`, `paper/references.bib`, `research/RESEARCH_QUESTIONS.md` and the manual verification queue.

**Dependencies** — Verified primary sources from 02 and pinned implementations where executable.

## Implementation instructions

Create one row per candidate contribution. Compare available information, decision site, delay model, alignment assumptions, ACK meaning, authorization semantics, failure model, proof scope and evaluation domain. Rank the closest conceptual and executable competitor; attach an exact passage or pinned implementation reference. Search for synonymous terminology including duration truncation, incremental-unit revocation, grounding, playback receipts and interrupted tool calls. Trace forward and backward from a positive match.

For each overlap, choose reproduce, narrow, replace, or withdraw. If timestamp-based truncation exists, test what additional guarantee survives holes, reconnection or alignment uncertainty. If adaptive barge-in exists, isolate the marginal effect of network information under an equal acoustic classifier. If causal tools duplicate workflow practice, frame the result as a measurement of safety/availability under voice-specific interruption races. These are options requiring evidence. A careful reproduction or negative result can become the main contribution.

Choose a provisional primary category using actual contribution: cs.DC for distributed protocol/invariants, cs.SD or eess.AS for audio/turn-taking, cs.NI for network behavior. Revisit at release. Specify the closest-prior-art baseline for 10 or justify why executable comparison is unavailable and implement a clearly named documented approximation.

## Expected outputs

`research/NOVELTY_ANALYSIS.md`, updated `research/RESEARCH_QUESTIONS.md`, `research/claim_ledger.csv`, `research/RELATED_WORK_MATRIX.csv`.

## Acceptance criteria

Every retained claim has a closest comparator, falsifier and source. Separate demonstrated prior behavior, an untested gap and a supported contribution. Record withdrawn claims and selection rationale.

## Verification commands

Run from the implementation repository. Create the specified checks as part of this assignment where they do not yet exist. Record command, exit status and evidence path in the repository’s `BUILD_STATUS.md`. With uv-managed Python, `uv run --frozen python` can replace `python` after setup.

```text
python scripts/verify_stage.py novelty
```

## Failure handling and prohibited shortcuts

If overlap eliminates the proposed novelty, revise the charter and retain the audit trail. If a source is inaccessible, explicitly withhold that conclusion. Do not use an unsuccessful keyword search as evidence of a world-first result.

## Proceed when

Begin 04 and 08 with a scoped question. Require a defensible, verified scope before final evaluation and publication.
