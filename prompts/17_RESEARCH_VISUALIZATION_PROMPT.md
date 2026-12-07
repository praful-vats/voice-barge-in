# 17 · Interactive research observatory

**Assigned role** — Scientific visualization designer and frontend systems engineer.

**Objective** — Make one recorded interruption inspectable from acoustic evidence through causal external outcome and aggregated research result.

## Prerequisites and required inputs

Use the event/ACK schemas, a real simulator smoke trace, its manifest and metric definitions. Add measured WebRTC traces when 16 succeeds and frozen comparisons when 15 succeeds.

**Dependencies** — FastAPI, read-only trace queries and resumable WebSocket stream, React/TypeScript/Vite, D3 or equivalent primitives; browser E2E testing.

## Implementation instructions

Implement a run picker and persistent selection (run, session, response, event, time range). One shared cursor, brush, zoom and keyboard step bind all views to the same logical event ID. Provide clock-domain labels and uncertainty bands; no false precision on mixed clocks. Distinguish labeled truth, online observations, estimated quantities and measured testbed signals. Add permalinkable replay at stable offsets and deterministic playback speed/step controls. An empty dataset yields a helpful empty state and a working import/run path.

| View | Interaction and evidence |
|---|---|
| A · Full-duplex signal lab | Synchronized user/agent waveforms, voiced masks, overlap, true/scripted interruption/backchannel labels where known, detection, cancel and buffer tail. Plot measured PCM or genuine simulated waveform; feature-only inputs show feature envelopes with that label. |
| B · Distributed execution | Lane view from capture/uplink/controller/inference/TTS/downlink/jitter queue to playback, ACK and tool. Select a message to show send/receive evidence and queue occupancy, clock and packet/response identifiers. |
| C · Stopping | Sₜ, posterior, fixed/adaptive threshold **or decision regions**, telemetry age, estimated delay, Qstop/Qwait, decision and uncertainty. A parameter edit launches a new recorded simulation fork with same exogenous seed and parent run; the original data stay addressable. |
| D · Conversation microscope | Render generated/synthesized/sent/received/rendered/acknowledged/committed spans and discarded tail. Expose sample endpoints, exact/coarse alignment, gaps, muted ranges and a selected partial word. |
| E · Causal tool graph | Expand authorization, prerequisites, prepare/commit/execute/cancel/compensation and unresolved outcomes. Selecting an edge opens its journal evidence and the relevant decision-time predicate. |
| F · Comparison workspace | Filter profile, method, source and split. Show distributions, paired sample/failed counts and CIs. Click an aggregate to see its cohort/query and a session, inspect resolved config and export raw permitted data/figure with manifest IDs. |

Link an event to a stable source path, symbol and source revision plus the equation/contract involved. Provide read-only whitelisted source excerpts for recorded builds; unavailable revisions display explicitly. Faithful time downsampling for long traces must preserve sync, extremes and selected events. Include accessible text/table alternatives, distinct line styles for sources, keyboard navigation, units, scale and restrained typography. Avoid decorative metrics. Design local API endpoints for run list/manifest/events (ranged and paged)/series/causal neighborhood/comparison/source and new simulation jobs; version the stream, detect missing sequence ranges, support backpressure and reconnect. Check export respects data licenses.

Ship a guided **actual trace**: select the interrupted response → last certified word → its ACK → dependent tool outcome. Add browser tests that load a generated trace, select an event across views, change a parameter to create a real rerun, export matching data and verify an empty and failed run.

## Expected outputs

`dashboard/`, trace service, `docs/observatory.md`, `tests/observatory/`, frontend lockfile, end-to-end tests and actual captured screenshots or recording indexed to run IDs.

## Acceptance criteria

All six views render from persisted artifacts with origins and units. The same event is selectable across panes. Export and rerun preserve lineage. Testbed/ground-truth-only variables are absent or marked unavailable when unsupported.

## Verification commands

Run from the implementation repository. Create the specified checks as part of this assignment where they do not yet exist. Record command, exit status and evidence path in the repository’s `BUILD_STATUS.md`. With uv-managed Python, `uv run --frozen python` can replace `python` after setup.

```text
python scripts/workflow.py dashboard --check
npm --prefix dashboard ci
npm --prefix dashboard run build
npm --prefix dashboard run test:e2e
python scripts/verify_stage.py observatory
```

## Failure handling and prohibited shortcuts

If a field is missing, label the measurement unavailable, show provenance and allow the rest of the trace to open. Continue with sim traces pending any blocked testbed gate. Do not hand-animate packet motion, embed invented waveforms/metrics or redraw a modified curve without a new experiment.

## Proceed when

Hand reproducible inspection URLs, fixtures and export evidence to 18/21; require both sources to demonstrate completed-project coverage.
