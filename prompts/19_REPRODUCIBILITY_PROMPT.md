# 19 · Reproducible CLI, artifacts and clean rerun

**Assigned role** — Scientific build and reproducibility engineer.

**Objective** — Make a fresh machine reproduce an evidence-bearing result, a plot and the manuscript using one workflow.

## Prerequisites and required inputs

At bootstrap use `specifications/ARCHITECTURE.md`; add sealed run inputs and the manuscript after 14–20. Read the acceptance matrix, lockfiles, artifact licenses and data register.

**Dependencies** — Python 3.12, uv, Make as optional alias, Node/npm for UI, Docker/Linux for impairment, LaTeX toolchain for paper. Check supported versions against official docs and record exact working versions.

## Implementation instructions

Implement one driver and expose each verb both as `make <verb>` and `python scripts/workflow.py <verb>` from a configured environment. In Windows PowerShell use `uv run --frozen python scripts/workflow.py <verb>` after initial `uv sync --frozen`; document a working setup bootstrap for a machine without Make. Verify Linux, WSL2 and macOS tiers actually available; mark untested combinations.

| Verb | Required outcome |
|---|---|
| setup, doctor | Resolve from committed locks; show core/optional capability, validated version, measured probe and remediation. Optional provider gaps must not fail core. |
| test, formal-check | Execute tests and formal positive/negative controls, persist logs and exit codes. |
| simulate-smoke, simulate, benchmark | One fully traceable session, configurable batches and paired frozen benchmark. Config and run ID carry through every step. |
| analyze, figures | Validate integrity and split eligibility first. Generate tidy tables, uncertainty and paper-ready figures from manifests. |
| testbed, dashboard | Start actual controlled/live mode or replay service with readiness check, ports and teardown; batch test commands finish without indefinite serving. |
| paper | Compile source using generated tables/figures, preserve logs, validate references and claim links. |
| reproduce | Orchestrate according to tier, verify outputs, write final report and fail a required tier if steps fail. |

Supply tiers for smoke (small offline end-to-end), full (frozen simulated evaluation, replay/validate recorded measured data, statistics, figures, paper), and testbed (recapture fresh WebRTC trials on supported equipment). A release claim of a working testbed additionally requires a real previously executed testbed receipt. Implement replay-only analysis for licensed immutable external artifacts. Full may be lengthy; document hardware, disk and runtime measured on identifiable builds. CI uses smoke for normal changes, explicitly provisioned periodic/manual runners for heavier tiers, with produced checksums and a failing control. Include Python and JS lockfiles, model/dataset hash/license inventory and dependency prefetch for offline core. Test the smoke run with networking disabled after installation.

Write run_id, attempt_id, status, reason, seed tree, code revision, dirty patch hash, execution host, software, params, parent artifact IDs, relative paths, byte lengths and SHA-256 digests. Canonicalize schema versions, keys, float precision and record order. Wall timestamps, timings and volatile metadata belong outside canonical deterministic digests. Never compare arbitrary Parquet binary encodings across unpinned engines; normalize logical tables where appropriate. Use atomic temporary writes → fsync as applicable → commit manifest, completed-shard reuse after validation, integrity failure quarantine and unique rerun identifiers. Protect artifacts from stale reuse after config change.

Build a clean-environment verifier: validate platform, install declared dependencies, run tests, execute the configured experiment, store raw results, verify completeness and hashes, calculate statistics, generate figures and LaTeX tables, compile paper and record provenance and reproducibility summary. Test offline from preinstalled/wheelhouse inputs, fresh temp output and second run with varied worker order. For each published table/figure list dataset-to-query-to-manifest relationships; preserve failed experiments and unavailable measurements.

### Required CLI behavior on a fresh machine

Check in versioned minimal configurations and a root command reference. `--help` must work without contacting a provider. `reproduce --tier smoke` should pick its own small configuration, produce an artifact location and have a bounded completion time documented from an actual run. A command requiring a specific frozen evaluation should accept a run ID or resolve a single unambiguous frozen manifest for the supplied config; refuse ambiguous matches. Supply commands to provision a local wheel/model cache, then verify offline execution with the cache and network disabled. Give corresponding PowerShell syntax where environment variables, line continuations or scripts differ. On a hardware-bound testbed return an exact capability failure without mislabeling the simulator as a substitute.

## Expected outputs

`scripts/workflow.py`, `Makefile`, `docs/reproduce.md`, `docs/platforms.md`, `experiments/manifests/` with artifact index and verification receipts, `.github/workflows/`, `dist/reproducibility_report.md`.

## Acceptance criteria

A clean smoke rerun reproduces canonical event and metric digests; full rerun regenerates paper assets and compiles from recorded evidence. Recorded WebRTC data replays identically and fresh physical trials have a separate result. Doctor outputs actual capability state.

## Verification commands

Run from the implementation repository. Create the specified checks as part of this assignment where they do not yet exist. Record command, exit status and evidence path in the repository’s `BUILD_STATUS.md`. With uv-managed Python, `uv run --frozen python` can replace `python` after setup.

```text
python scripts/workflow.py setup
python scripts/workflow.py doctor
python scripts/workflow.py reproduce --tier smoke
python scripts/workflow.py reproduce --tier full
python scripts/verify_stage.py reproduction
```

## Failure handling and prohibited shortcuts

Record failed/blocked tiers with exact command, output and remediation. If a live run is unavailable, reproduce its recorded analysis only when authentic traces exist. Never silently downgrade a requested full run to smoke, substitute a cached final PDF for a rebuild, or invent missing data.

## Proceed when

Complete smoke before frozen evaluation. Re-enter for full reproduction after 20 and before release review.
