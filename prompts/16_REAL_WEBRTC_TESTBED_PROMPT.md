# 16 · Real WebRTC transport and independent playback calibration

**Assigned role** — WebRTC protocol, browser audio and testbed engineer.

**Objective** — Measure a real bidirectional media session and quantify where the simulator agrees with actual playout and cancellation.

## Prerequisites and required inputs

Use `specifications/time_and_events.md`, `specifications/ack.schema.json`, the controller registry, reconciliation and tools, and the development/calibration portion of `research/EXPERIMENT_PROTOCOL.md`. Held-out measurements require its freeze.

**Dependencies** — Choose a documented and pinned LiveKit and/or Pipecat WebRTC stack, actual browser, Web Audio, FFmpeg, Docker Compose and Linux tc/netem. Verify supported browser stats and Silero VAD model licensing/runtime; support an offline provisioned Mode A.

## Implementation instructions

Mode A: browser microphone or deterministic capture of an authorized audio fixture into a genuine local WebRTC media track, simultaneous downlink agent audio from a deterministic script, prerecorded or local TTS, optional offline Silero classifier, and the same mock tool service as simulation. Provide both click-to-call microphone mode and a repeatable browser integration trial with microphone fixtures. Publish supported browser versions, permissions, localhost/secure-origin setup, ICE path and how to confirm media bytes on both tracks. Local signaling/server keys may be generated for localhost; commercial credentials may not gate this mode.

Mode B: adapters for streaming ASR → response generator → streaming TTS with an actual documented locally executable **or** authorized external provider path. Expose turn cancellation and epoch fencing across adapters. Report provider queue, first-token and first-audio latencies separately from media/control latency. Test the adapter boundary offline; report any optional live-provider runs only if executed.

One playback path only: route decoded remote track through an instrumented Web Audio graph and an epoch-aware local gate, disable duplicate element playback. Log decoded block/sample counts, response identity mapping, callback position, output timestamps when supported and mute/suspend/device resets. Distinguish app queue, browser jitter buffer, audio graph and unflushable device tail. Do not promise JS control over the browser's internal jitter queue. Supply an actual alignment method for RTP media and side metadata, e.g. deterministic reference waveform plus periodic pseudorandom pilots and correlation against captured PCM, with error/rejection bounds through codec, resampling and PLC. A side-channel segment number alone cannot identify a decoded block or certify its content. Never certify real speech from a fabricated counter, a scheduled playback time or a render callback that wrote silence.

Create independent calibration trials with known landmarks and tagged cancellation points. Use a separately captured output stream/virtual loopback with shared reference to measure graph/output mismatch; where physical DAC/speaker timing is claimed, require calibrated hardware loopback or an external reference capture. Use dual-channel/user+agent reference, disclose detector error and audibility limits, avoid claims about perception without human evidence. Clock probes provide RTT and intervals for mapping time domains; log drift and resets, clock fit errors, asymmetry uncertainty and browser feature availability. Validate control/payload ordering, actual flush vs drain, ACK drops, stale media across reconnect and independently persisted tool outcomes.

Run directional impairments on **isolated** namespaces/veth or testbed containers only, with scoped NET_ADMIN if authorized. Add fixed/variable delay, loss/burst loss, reordering when supported, asymmetric paths, rate limits and partitions with timed recovery. Pin interface selector and teardown ownership; restore only qdiscs created by this test. Verify impairment is on the actual selected media path. Export tc configuration/counters, same-clock probes, selected ICE pair and RTP statistics deltas, loss/jitter, byte counts, audio callbacks, cancels/ACKs, waveform evidence and server traces. Realized conditions must be computed independently of requested config. Report separate OS support: Linux native, WSL2 routing/audio/browser validation and macOS Linux VM/container scope. Unsupported or unobserved routes stay labeled.

Inventory dialogue datasets including license/source/version, redistribution/derivative rights, consent restrictions, languages, speaker/split groups and data hashes. Ship authorized fixtures with attribution or reproducible local synthetic speech/cues. For volunteering or storing human speech document required permissions, retention, de-identification and allowed release. Store no incidental microphone audio by default. Use separate groups for pilot/fitting and held-out transport validation; quantify signed error and coverage by regime and measurement boundary.

### First real trial an implementer can reproduce

Start the local signaling/media server, scripted agent and independently persisted mock tool service. Launch a browser with a deterministic user-audio fixture; publish the uplink and subscribe to the remote agent track. Generate a response with two pre-aligned phrases and identifiable calibration landmarks. Schedule one benign backchannel then one interruption as the second phrase plays. Capture downlink reference at the declared independent output boundary; do not have the ACK collector also judge its own coverage. Stop and seal the run, export stats deltas, application events, reference observations and causal journal. Replay the same scripted inputs under asymmetric impairment. Verify what changed in measured transport, graph tail, ACK coverage and committed state. This sequence defines a validation procedure with no expected superiority result.

For Mode B, offer a local reference configuration (for example an openly distributable ASR model with a local inference server and locally licensed TTS) or a genuinely implemented provider adapter. Document model downloads and versions, permissions, initialization time and sample-rate conversion. Demonstrate a spoken input changing the generated answer when the mode can execute. A registered stub is insufficient.

## Expected outputs

`testbed/{server,client,network,traces}/`, `testbed/docker-compose.yml` or a documented root compose profile, `datasets/DATA_REGISTER.csv`, `docs/testbed.md`, `docs/playback_calibration.md`, `experiments/analysis/testbed_validation/`, `tests/testbed/`.

## Acceptance criteria

A genuine duplex WebRTC trial produces two media directions, measured impairment, a cancellable agent stream, a qualified playback ACK, recovered context and a tool journal. Save at least a clean reference and impaired trial, replay both, compare withheld measurements to simulation, and distinguish instrument capability from conclusions.

## Verification commands

Run from the implementation repository. Create the specified checks as part of this assignment where they do not yet exist. Record command, exit status and evidence path in the repository’s `BUILD_STATUS.md`. With uv-managed Python, `uv run --frozen python` can replace `python` after setup.

```text
python scripts/workflow.py doctor --tier testbed
python scripts/workflow.py testbed --mode controlled --trial clean
python scripts/workflow.py testbed --mode controlled --trial asymmetric
python -m pytest tests/testbed -q
python scripts/verify_stage.py webrtc
```

## Failure handling and prohibited shortcuts

If Linux privileges or hardware are missing, run all feasible actual browser trials, preserve observable-layer traces and leave the relevant impairment/physical validation open with exact remedy. Check provider failures separately. A WebSocket audio mock, fake browser counters, offline loopback file processing alone, or configured tc delay cannot pass the WebRTC gate.

## Proceed when

Release labeled measured traces for 15/17. Physical/audibility claims require evidence at that measurement boundary.
