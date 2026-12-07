# 06 · Spoken horizons, reconciliation and causal dependencies

**Assigned role** — Distributed protocol designer.

**Objective** — Specify what evidence entitles the server to commit a text prefix or release an external effect.

## Prerequisites and required inputs

Read `specifications/time_and_events.md`, `research/MATHEMATICAL_MODEL.md`, `research/ASSUMPTIONS.md` and RQ3–5.

**Dependencies** — Interval arithmetic, explicit causal DAGs, durable transactions and a declared client trust/failure model.

## Implementation instructions

Use (session, epoch, response, track) identity and monotone sequence numbers, immutable response versions, tokenizer/normalization ID, code-point or byte offsets, sample rate and half-open ranges. Define generated tokens, synthesized samples, transmitted and received ranges, rendered source-backed ranges, acknowledged ranges and committed text spans separately. State which pairs are comparable only after a mapping. A high-water sample number cannot describe holes, PLC audio, dropped intervals, mute or a partially rendered word.

Model an alignment relation from text spans and token intervals to admissible sample endpoint intervals. Include rewritten numbers, punctuation, silence, normalization and many-to-many alignments. Specify the largest *contiguous* meaningful prefix justified by positive output-boundary evidence and all possible alignments. For a mapped unit with latest plausible endpoint u, commit only when the entire required sample coverage through u is confirmed and all preceding units qualify. Segment-level mapping can delay a whole segment. Emit an uncertainty interval and an explicit unknown upper bound where appropriate. Maintain a durable speculative suffix outside the committed dialogue view. Historical tool results and authorizations have their own causal ledger.

ACKs are cumulative positive evidence with event identity, receipt kind, ranges/gaps, alignment version and epoch; duplicates merge idempotently. Atomically close a playback epoch on cancel, preserve the certified prefix and persist final receipts when available. Define admissible late evidence for that sealed epoch and how a fixed conversational snapshot safely incorporates or defers it; differentiating live and historical projections avoids retroactive changes to a decision already taken. Fence reconnects, stale ACKs and delayed audio. Specify client/server crash loss, replay, gap recovery and multi-device assumptions.

Derive a conditional age/width bound. Name maximum ACK emission gap A, tolerated consecutive losses k, bound D on ACK delivery for successful messages, processing stall P, timing error E where clock conversion is used, max rendered sample rate v, alignment/coarsening error G and speculative cap B with units. Derive an age envelope from event order, e.g. (k+1)A+D+P under its actual delivery assumptions; convert to samples, add clock and alignment terms only when needed. Width bounds for rendered-but-unconfirmed content do not bound unplayed generated text; bounding token divergence additionally needs bounded speculation and a mapping/density assumption. Interior permanent holes can pin a prefix indefinitely. Give an indistinguishability pair with identical server observations during a partition where the client crashes versus keeps playing. Provide a useful lower bound or quarantine unknowns when a finite error bound fails.

Define DAG nodes for explicit user authorization, semantic prerequisite, playback obligation (only when genuinely required), request binding, cancellation, durable decision and external outcome. Show a pre-authorized read or write safe before speech and an operation needing fresh authorization unsafe even after audio confirmation. Draw precise safety invariants and liveness assumptions for 13.

### Prefix fixture for reducer and proof review

In a synthetic response with certified units ending at samples 400, 900 and 1300, assume exact alignments for this fixture and no silence/PLC. Receipt A certifies [0,480), receipt B certifies [960,1440). Receiving B first certifies no prefix. After A and B only the first text unit is safe. A later valid receipt for [480,960) closes the hole and permits all three units. Repeat with the last unit's possible endpoint extended to 1500: complete sample evidence through 1440 still permits only the first two. Replay the hole-closing receipt with the wrong epoch and prove it changes no current projection.

## Expected outputs

`research/RECONCILIATION_PROTOCOL.md`, `specifications/horizons.md`, `specifications/tool_protocol.md`, updates to `research/ASSUMPTIONS.md`, `research/THEOREMS.md`, `research/COUNTEREXAMPLES.md`, `paper/sections/mathematical_framework.tex`.

## Acceptance criteria

Hand traces cover mid-word cutoff, stale ACK, hole/PLC, ACK loss and reconnect. Derive a bound under stated assumptions and a counterexample when a necessary condition is removed. Apply both to bounded text commitment and conditional tool eligibility.

## Verification commands

Run from the implementation repository. Create the specified checks as part of this assignment where they do not yet exist. Record command, exit status and evidence path in the repository’s `BUILD_STATUS.md`. With uv-managed Python, `uv run --frozen python` can replace `python` after setup.

```text
python scripts/verify_stage.py horizon-model
```

## Failure handling and prohibited shortcuts

If only render-graph evidence exists, scope all guarantees to that point and expose device uncertainty. Permanently missing alignment gets an unresolved or coarse segment. Do not equate rendered audio with human perception, infer semantic authorization from playback, or roll back an external effect by deleting its transcript.

## Proceed when

Release versioned contracts to 07, 12 and 13.
