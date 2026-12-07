# 04 · Distributed time, media and observation model

**Assigned role** — Distributed systems and real-time media researcher.

**Objective** — Define comparable time intervals, event order and measurement boundaries across simulator and WebRTC testbed.

## Prerequisites and required inputs

Use `research/RESEARCH_QUESTIONS.md`, the 03 scope decision and any documented transport constraints. Start `research/ASSUMPTIONS.md`.

**Dependencies** — Clock models, discrete-event scheduling and versioned data contracts. Schoolbook synchronized-clock subtraction is outside the admissible observation model.

## Implementation instructions

Use integer logical simulation time (e.g. μs) and half-open sample intervals [a,b). Start with 20 ms media frames; record sample rate and per-frame length. Separate true simulation time τ, client/server monotonic clocks Cᵢ(τ)=aᵢ+bᵢτ+eᵢ(τ) on each continuity epoch, estimated offset/drift with intervals, stream RTP ticks with wrap handling, wall time for provenance, and happens-before. Provide a legend of directly measured, estimated and hidden quantities for every component. Record send→receive, local monotone sequence and explicit causal parent edges. A deterministic simulator tie-break is an implementation order.

Specify distinct events for speech onset/offset, microphone capture, encode, arrival, feature extraction, evidence availability, decision, cancel issue/receive/apply, flush/drain, last effective playback, ACK emit/receive, reconciliation and tool prepare/authorize/commit/execute/settle. Tag user, agent and response segments. Model a cancellation racing queued, in-flight, subsequently arriving, decoded, OS/device-submitted and already rendered frames. Compare local mute/gate, targeted flush, drain and epoch fencing. Under a local stop the observed backend cancellation may arrive after final playback.

In simulation calculate detection delay t_dec−t_on and separate server processing from transport and frame accumulation; cancel propagation t_rx−t_issue; residual output after apply as both last-offset tail and voiced duration after apply, zero when no future audible output. Handle natural end and missing events explicitly. Define overlap proxy as the integral of simultaneous user and agent activity over the prespecified interruption window. Show a gapped example where overlap differs from last-output minus onset. Define user speech suppression as lost or gated user-voiced samples divided by offered user-voiced samples, with reason tags. Distinguish this from backchannel misclassification and from the user voluntarily yielding.

Model queue conservation in playable samples: arrivals admitted minus rendered, dropped and flushed; auxiliary concealment production, resampling, device queue and late duplicates require separate accounting. State how an estimator maps telemetry to predicted time-to-quiet; define signed and absolute forecast error against action-specific ground truth. For unchosen actions, use an explicitly counterfactual simulation branch. Never use future events in a deployable observation. Inter-clock intervals need uncertainty; compute durations on one clock where possible.

Work two hand traces: (1) high RTT with client-local gating and a short device tail, (2) equal RTT with reversed direction asymmetry and server-only control. Provide an event table with units, partial order, observable fields, ground truth and a trace in which buffer occupancy is identical while cancellation behavior differs.

### Hand-computable acceptance vector

Use this invented fixture only to check the scorer. In one simulation clock measured in ms, user voiced intervals are [100,140) and [170,220), agent voice is [60,200), decision at 135, cancel issued at 142, received at 167 and applied at 175. Without natural gaps in agent output before 200, the expected overlap is 40 + 30 = 70 ms, detection delay 35 ms, propagation 25 ms and post-apply voiced tail 25 ms. Assert these separately. Replace the user voicing with continuous speech and then with silence after 140. The transport events are unchanged while overlap changes. In the real testbed obtain comparable times only at supported reference boundaries.

## Expected outputs

`research/MATHEMATICAL_MODEL.md`, `research/ASSUMPTIONS.md`, `specifications/time_and_events.md`, `specifications/observability.csv`, `tests/fixtures/timing/`, model section in `paper/sections/mathematical_framework.tex`.

## Acceptance criteria

Hand-computed durations and conservation agree with fixture checks, each clock discontinuity starts an epoch, and every metric can be traced to a measurement boundary. Include unresolved calibration assumptions.

## Verification commands

Run from the implementation repository. Create the specified checks as part of this assignment where they do not yet exist. Record command, exit status and evidence path in the repository’s `BUILD_STATUS.md`. With uv-managed Python, `uv run --frozen python` can replace `python` after setup.

```text
python scripts/verify_stage.py time-model
```

## Failure handling and prohibited shortcuts

If one-way delay cannot be identified, expose an interval or same-clock measure. Retain incompatible device observations for 16 to characterize. Do not assume RTT/2, RTP stamp = wall time, received = rendered, or effective delay = uplink + downlink + buffer.

## Proceed when

Release the event/clock contract to 05, 06 and 08.
