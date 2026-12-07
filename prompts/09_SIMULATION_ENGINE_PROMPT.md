# 09 · Frame-level simulator and matched fast path

**Assigned role** — Discrete-event simulation and audio infrastructure engineer.

**Objective** — Build a deterministic voice session from capture through audible overlap, reconciliation and external effects.

## Prerequisites and required inputs

Use `specifications/ARCHITECTURE.md`, the event/config schemas, `research/MATHEMATICAL_MODEL.md` and the observation contract. Begin with scripted controller and tool adapters until 10–13 are ready.

**Dependencies** — Python 3.12, SimPy, NumPy, Pydantic, PyArrow. Use integer timestamps for canonical scheduled events.

## Implementation instructions

Implement a frame-level queue with deterministic tie ordering (time, documented event priority, producer sequence or insertion counter). Generate user and agent speech intervals with intentional interruptions, backchannels, echo, silence, background noise and overlap. Model observation production/feature latency and stochastic classifier evidence conditional on the acoustic scene. Document the difference between acoustic waveforms processed by a detector and synthetic feature draws. Generate deterministic responses, TTS duration/alignment, codec frames, transports, decode, playout queue, sample render callback, ACK generation, cancellation, context projection and tool events. Expose frame and sample IDs through every stage. Handle silence and end-of-stream explicitly.

Implement all profiles with versioned parameters, units, valid ranges and source/provenance:

| Profile | Behavior that must be visible in a trace |
|---|---|
| Ideal local; low-latency broadband; moderate residential Wi-Fi | Perfect transport control; a modest stable path; variable queue and jitter |
| High-latency mobile; bursty jitter; asymmetric delay | Larger propagation; correlated bad periods; independently configured up/down paths |
| Packet loss; correlated congestion | Independent and burst drops as separate settings; shared latent state coupling directions, queueing, jitter and loss |
| Temporary partition; reconnect; extreme stress | Missing data/control/ACKs with recovery; epoch fencing; queue capacity and end-of-episode limits |

Define media and control-channel delivery semantics separately (e.g. unreliable media vs reliable ordered control with delayed retransmission). A Gilbert–Elliott loss process, finite-rate FIFO or trace-driven service can generate bursts. Prohibit negative times and unbounded queues. Persist requested and realized statistics by direction. Use source-specific seeded random streams keyed by stable identifiers. Pre-generate or counter-key exogenous speech, network states and provider service times. An extra draw from one policy must not change another’s acoustic scenario. Action-dependent queue interactions may legitimately alter realized delivery.

Implement an optimized path that batches quiet spans or vectorizes exogenous generation while preserving event times and policy observations. Use exact parity on shared deterministic fixtures and event/metric agreement or prespecified tolerances on supported approximations. Declare unsupported feature combinations. Stress against a reconnect mid-word with queued old-epoch media and an in-flight tool. Record a small self-contained trace and a failure case.

## Expected outputs

`src/voice_control/simulator/`, `network/` and `audio/` within that package; `experiments/configs/profiles/`, `experiments/configs/smoke.yaml`, `tests/simulator/`, `docs/simulator.md`, trace and manifest under `experiments/results/` and `experiments/manifests/`.

## Acceptance criteria

Frame-engine trace exhibits the full causal chain. All eleven profile families run. Conservation holds including drops/flushes/PLC, duplicate event delivery has defined behavior, equal seeds yield canonical equality, and detailed versus fast parity has an executable report.

## Verification commands

Run from the implementation repository. Create the specified checks as part of this assignment where they do not yet exist. Record command, exit status and evidence path in the repository’s `BUILD_STATUS.md`. With uv-managed Python, `uv run --frozen python` can replace `python` after setup.

```text
python scripts/workflow.py simulate-smoke
python -m pytest tests/simulator -q
python scripts/verify_stage.py simulator
```

## Failure handling and prohibited shortcuts

Save seed, smallest reproducing config and first differing event for parity failures. Disable fast mode for configurations without validated agreement. Never replace the event engine with independent samples of aggregate latency or share hidden truth through a callback.

## Proceed when

Enable 10 and trace-based 17 once the canonical smoke artifact exists.
