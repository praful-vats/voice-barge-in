# 13 · Durable execution of causally eligible tools

**Assigned role** — Distributed transactions and fault-recovery engineer.

**Objective** — Implement safety and conditional progress for tool effects across interruptions, crashes and retries.

## Prerequisites and required inputs

Read `specifications/tool_protocol.md`, `research/RECONCILIATION_PROTOCOL.md`, formal witnesses, `specifications/ack.schema.json` and baseline register.

**Dependencies** — SQLite transactions or an equivalent local store, deterministic mock external service with independent durable state and fault injection, property-based tests.

## Implementation instructions

Represent dependencies as a typed DAG: user intent and explicit authorization bound to operation/arguments/scope/expiry, semantic prerequisites, playback receipts where genuinely required, prior effects and cancellation. Store stable tool ID, operation fingerprint, capability profile, consent evidence and idempotency key. Classify read-only, idempotent write, reversible write, compensatable and irreversible; properties may overlap. A read may itself require scoped authorization. Specify how expiry/revocation interacts with the linearization point.

Define and test transitions among Prepared, Authorized, Committed, Executing, Completed, Cancelled, Compensating, Compensated and Failed, with an explicit unknown-outcome/reconciliation state for ambiguous external responses. Define Committed as durable local release decision, Completed as confirmed external outcome. Do not collapse them. Journal transitions with expected predecessor version, evidence IDs, attempt numbers and immutable results. Use one transaction to verify prerequisites, linearize cancellation vs release using version checks, and write the outbox record. Atomically lease/claim pending deliveries; make retries recoverable after lease expiry. The receiver’s side effect and dedup record must be atomic for a scoped effectively-once claim.

Assign per-provider capabilities for durable key dedup/expiry, status lookup, undo/compensation and risk of irreversibility. Simulate a worker crash after provider success but before local acknowledgment. With receiver dedup, reuse the same key. Without lookup/dedup, quarantine an ambiguous irreversible operation; a timeout is not proof of failure. Model compensation as a new authorized causal operation that can fail and have observable intermediate effects. Compare four execution policies against independent receiver records and eligibility history. Keep all physical side effects in the local deterministic service.

Prove or qualify these invariants: each released governed action had valid dependencies at the specified decision point; replay never creates a second local commitment; external duplicate suppression is conditional on receiver semantics; fair delivery, valid prerequisites and provider recovery eventually settle safe eligible work under declared retry assumptions. Test successful read before playback, unauthenticated write after playback, revoked authorization, cancelled speculative operation, racing workers, failed compensator, expired keys and permanent provider unavailability.

## Expected outputs

`src/voice_control/causal_tools/`, `testbed/server/mock_tools/`, `tests/causal_tools/`, journal/outbox schema, `formal/` implementation mappings, `docs/tool_recovery.md`.

## Acceptance criteria

Independent provider audit agrees with actual effects, including unknown outcomes. A kill-and-restart race demonstrates one durable release and correctly scoped external semantics. Safety and progress are evaluated together; baseline violations remain visible.

## Verification commands

Run from the implementation repository. Create the specified checks as part of this assignment where they do not yet exist. Record command, exit status and evidence path in the repository’s `BUILD_STATUS.md`. With uv-managed Python, `uv run --frozen python` can replace `python` after setup.

```text
python -m pytest tests/causal_tools -q
python formal/check_models.py --suite small
python scripts/verify_stage.py causal-tools
```

## Failure handling and prohibited shortcuts

When an irreversible result cannot be determined, record unknown outcome, block unsafe retry and preserve supporting evidence. Run independent tasks. If progress requires operator evidence, place it on 23’s checklist. Never issue a real payment/message, assume a global exactly-once transaction, infer consent from audio playback or promise universal rollback.

## Proceed when

Integrate tool traces with 09, 14, 16 and 17; return any protocol/model mismatch to 07.
