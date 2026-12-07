# 12 · Implement the spoken-horizon reducer

**Assigned role** — Streaming state and event-sourcing engineer.

**Objective** — Produce a conservative, replayable conversation view from playback evidence and uncertain alignment.

## Prerequisites and required inputs

Read `specifications/horizons.md`, `research/RECONCILIATION_PROTOCOL.md`, event contracts, detailed simulator fixtures and baseline register.

**Dependencies** — Typed events, durable journal/checkpoints and alignment fixtures. No provider API is required.

## Implementation instructions

Implement a pure reducer plus durable storage for immutable generated text, tokenizer offsets, segment sequence, sample intervals, alignment range, transient playback evidence and committed snapshots. Provide APIs to append media/ACK events, cancel/fence, finalize a projection, reconnect and replay. Return confirmed prefix end, possible upper end with units/reason (unbounded or unknown allowed), uncertainty, discarded speculative range and evidence IDs. Preserve tool/authorization facts separately when rebuilding the next prompt.

For positive cumulative or ranged receipts, validate identity, declared measurement point and ranges against produced data. Deduplicate and merge intervals; advance confirmed horizon only to the first gap. Skip PLC/unknown/muted samples according to the declared evidence boundary. Reject protocol-invalid spans and quarantine conflicting payloads under an existing event ID. Convert samples to conservative, fully supported textual units; test normalization of “24” spoken as “twenty four,” split tokens and partially rendered words. A stopped audio index within a word must not certify a whole word. Expose separate generation, synthesis, sent, received, rendered, acknowledged and committed states.

Make snapshot + journal offset atomic. On restart rebuild equivalent projections. On reconnect use negotiated epoch/response IDs, re-ACK known evidence, distinguish delayed valid historical ACKs from wrong-session records, and never apply late old-epoch packets to the new turn. For a missing final ACK run a bounded protocol wait under a named threshold, retain uncertainty and return an explicitly conservative snapshot. Include ACK frequency, batching, backpressure, retransmit and alignment-granularity knobs; measure bandwidth and eventual lag.

Exercise the protocol against explicit trace fixtures: duplicate, reversed ACKs with same endpoint and different holes, two response tracks with identical seq, disconnect at cutoff, crash after journal append before ACK handling, crash after snapshot, and repeated freeze/resume projections. Keep a checkpointed factual action ledger available to the next model prompt.

## Expected outputs

`src/voice_control/reconciliation/`, `tests/reconciliation/`, `specifications/ack.schema.json`, `docs/reconciliation.md`, `tests/fixtures/horizons/`, shared reducer telemetry.

## Acceptance criteria

Confirmed prefix is monotone for a fixed projection identity and at most the eligible source-backed rendered prefix under trusted evidence. A sealed conversation snapshot stays immutable. Reordering admissible receipts yields the same eventual evidence set. Restart tests preserve the result.

## Verification commands

Run from the implementation repository. Create the specified checks as part of this assignment where they do not yet exist. Record command, exit status and evidence path in the repository’s `BUILD_STATUS.md`. With uv-managed Python, `uv run --frozen python` can replace `python` after setup.

```text
python -m pytest tests/reconciliation -q
python scripts/verify_stage.py reconciliation
```

## Failure handling and prohibited shortcuts

When alignment/visibility is insufficient retain the last supported unit and reason. A corrupt event or client with invalid identity must not advance commitment. Never assign a human-heard timestamp from packet arrival, average samples to tokens, or edit audit events to remove a tool outcome.

## Proceed when

Provide reliable projection and causal evidence IDs to 13, 16 and 17.
