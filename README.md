# Delayed-channel voice control

This repository measures what happens when a user interrupts a distributed voice agent. It includes a deterministic simulator, a WebRTC browser testbed, a word-level playback experiment, a durable mock tool receiver, a trace observatory and the manuscript. Read [the working paper](paper/build/main.pdf), browse [the LaTeX source](paper/main.tex), or see [the verification status](BUILD_STATUS.md).

## Start here

From this directory in a provisioned Python 3.12 environment, run:

```
python scripts/workflow.py doctor
python scripts/workflow.py test
python scripts/workflow.py dashboard
```

Visit http://127.0.0.1:8018. Select **Word playback study** for the held-out digit recordings and both commitment decisions. Select a validation call in the main observatory for its cancellation and tool journal. No account is required.

If PowerShell lacks a `python` command, this workstation also has Python at `$env:USERPROFILE\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe`. Invoke it with PowerShell's call operator. Windows, macOS and Linux support the offline Python core. The measured testbed used Windows and Edge. Linux traffic control requires access to an isolated Linux network namespace.

## Reproduce the paper

```
python scripts/workflow.py setup
python scripts/workflow.py reproduce --tier smoke
python scripts/workflow.py reproduce --tier full
python scripts/audit_checkpoint.py
```

Setup uses the pinned analysis requirements. The full tier needs Git, a usable Tectonic executable and its cached bundle. It creates a new directory, generates both 10,000-world cohorts, compares canonical rows to the originals, rescores raw recordings, regenerates tables and figures and compiles the manuscript from a fresh source archive. See `docs/reproduce.md` for tool configuration. Browser measurements are replayed from immutable recordings; use `python testbed/words/run.py evaluation` to collect a separate new measurement with Node, Playwright and Edge.

The synthetic comparison and its replication test the same generator. The word experiment tests isolated, duration-normalized human digit recordings at the browser audio graph. Recorded stimuli, derived digit audio and their attribution are in `datasets/fsdd/` and `experiments/word-trials/`. The author retains responsibility for any publication.
