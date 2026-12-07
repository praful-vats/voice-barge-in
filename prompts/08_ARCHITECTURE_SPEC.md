# 08 · Repository, interfaces and workflow architecture

**Assigned role** — Principal Python and infrastructure engineer.

**Objective** — Turn the scientific contracts into an offline-first repository with enforceable ownership and a cross-platform workflow.

## Prerequisites and required inputs

Inspect the existing tree and `AGENTS.md`. Require `specifications/time_and_events.md` and the available horizon/stopping contracts. Provisional interface drafts are acceptable until 05/06 stabilize.

**Dependencies** — Verify official APIs and package compatibility with Python 3.12 in a clean environment. Choose NumPy, SciPy, SimPy, one dataframe library, PyArrow, Pydantic, pytest/Hypothesis and Matplotlib; keep web and testbed dependencies optional.

## Implementation instructions

Write and implement this repository map. Document ownership, import direction, schemas, resource limits, failure behavior and how to extend a controller without modifying a trace reader.

| Path | Responsibility |
|---|---|
| README.md, AGENTS.md, LICENSE, CITATION.cff, BUILD_STATUS.md | Run instructions, project rules, author-approved license/attribution and evidence ledger. Preserve existing ownership information. |
| pyproject.toml, uv.lock, Makefile, docker-compose.yml, .github/workflows/ | Python 3.12 dependency groups, frozen resolution, portable task aliases, isolated services and CI tiers. |
| research/, specifications/, formal/ | Scientific claims and review; versioned wire contracts/ADRs; executable formal models and witnesses. |
| src/voice_control/telemetry/, audio/, network/ | Shared typed envelopes/replay serialization; PCM/alignment/observation model; transport, clocks and queues. |
| src/voice_control/controllers/, reconciliation/, causal_tools/ | Pure observation→decision rules; horizon reducer; DAG evaluator, journal and external adapter ports. |
| src/voice_control/simulator/, metrics/ | Discrete-event orchestration over the shared ports; post-run scoring on trace and privileged ground truth. |
| experiments/configs/, manifests/, results/, analysis/, figures/ | Frozen design inputs, per-run provenance, raw immutable results, derived tables and programmatic figures. |
| testbed/server/, client/, network/, traces/ | Real media/service adapter; browser recording and ACKs; scoped impairment scripts; measured traces and calibration. |
| dashboard/, datasets/, tests/ | Trace observatory (React/TypeScript/Vite/D3) and read-only FastAPI replay service; licenses/fixtures; unit, property, integration and browser tests. |
| paper/main.tex, paper/references.bib, paper/sections/, figures/, appendices/ | Manuscript source and machine-generated tables/figures with provenance. |
| scripts/, docs/ | Workflow driver, validators, data conversion and operations; installation, artifact guide, calibration and failure recovery. |

Direction: adapters and simulator import domain ports; the domain never imports FastAPI, React or SimPy. Define a pure Controller.step(observation,state) → (next_state, action, reason), reducer(state,event), alignment lookup, append journal, deliver tool effect and metric extraction ports. Separate research truth from online types and physical storage. Choose SQLite for a local transactional journal unless evidence demands more. A single-node queue can dispatch the transactional outbox. No cloud account required.

Event envelope fields: schema_version, run_id, session_id, session_epoch, response_id/track_id where applicable, event_id, event_kind, producer, local_seq, clock_domain, monotonic_tick, units/timebase, causal_parent_ids, optional source sample range, observation boundary/quality, typed payload. Ground truth time lives in a restricted sidecar. Define uniqueness and stable ordering, schema migrations, unknown optional data and incompatible major versions. Define independent scenario config, estimator config, policy config, RNG seeds, network state, worker count and trace policy. Reject invalid sample units, unknown transition IDs and negative queue sizes with structured errors. Quarantine malformed imports with diagnostics; never silently coerce.

Implement standard-library `scripts/workflow.py` with all command names in 19 and Make targets that delegate to it. Implement current commands, return explicit nonzero unsupported/pending statuses while milestones are unbuilt, then remove pending states as features land. Provide idempotent setup, doctor with capability probes, and meaningful per-stage `scripts/verify_stage.py` checks. Pin locked frontend tooling separately. Test optional dependencies absent, offline smoke after installation, and how to prefetch wheels/models including hashes. Record exact package/API sources and versions actually validated.

### Concrete starting contracts

Implement a typed ACK equivalent to the following JSON instance. IDs and values here are contract fixtures, never experimental records.

```json
{"schema_version":1,"kind":"playback_ack","session_id":"s-fixture","epoch":2,"response_id":"r1","track_id":"agent","event_id":"a7","producer_seq":7,"clock_domain":"client_monotonic_us","tick":111000,"sample_rate_hz":24000,"ranges":[[0,480],[960,1440]],"boundary":"audio_graph_output","alignment_version":"map-1","quality":"source_matched"}
```

Specify the mapping between these event-specific names and canonical envelope fields such as event_kind, local_seq and session_epoch, or adopt one spelling and generate the fixture and both language bindings from it. Validate upper-exclusive ranges; distinguish explicit gaps from no observation. A replay reader has no network side effects.

Version config keys for session_count, split, master_seed, frame_ms, sample_rate_hz, network profile version, controller/reconciliation/tool policy IDs, trace level, media/control delivery, termination and simulator mode. Emit one config resolved without defaults omitted. A config validator must reject a missing profile, invalid loss probability and negative duration before scheduling any event.

## Expected outputs

`specifications/ARCHITECTURE.md`, `specifications/events.schema.json`, `specifications/config.schema.json`, `specifications/adr/`, project skeleton with modules above, `scripts/workflow.py`, `pyproject.toml`, `uv.lock`, `Makefile`, README and CI setup.

## Acceptance criteria

Schema round-trip, rejection of malformed data, deterministic serialization and truth isolation pass. A clean install imports core without the web/provider groups. Doctor distinguishes optional gaps from core blockers.

## Verification commands

Run from the implementation repository. Create the specified checks as part of this assignment where they do not yet exist. Record command, exit status and evidence path in the repository’s `BUILD_STATUS.md`. With uv-managed Python, `uv run --frozen python` can replace `python` after setup.

```text
uv sync --frozen
uv run --frozen python scripts/workflow.py doctor
uv run --frozen python -m pytest tests/contracts -q
uv run --frozen python scripts/verify_stage.py architecture
```

## Failure handling and prohibited shortcuts

If a preferred package conflicts, check official constraints and pin a working alternative with an ADR. Supply wheelhouse instructions for offline reproduction. Do not invent successful installs, start unnecessary distributed services, or require a provider credential to import the simulator.

## Proceed when

Release the schema, CLI and package locks for 09, 16–20.
