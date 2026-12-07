# Research handoff

The current paper and exact TeX sources have both compiled. The technical reproduction for the manuscript with its GitHub link is full-15187f5d8066. The earlier full-clean.log records a historical Tectonic bundle failure. The successful receipts are separate.

## Inspect a finding

1. Start the observatory with `python scripts/workflow.py dashboard` and open http://127.0.0.1:8018/words. A mid-word trial exposes the sent stimulus, recorded output, per-window speech evidence and both receipt policies. A pilots-only trial tests a condition where every tag can reach the browser after speech is removed.
2. From the main observatory choose a comparison, open its sessions and select a raw world. Compare F and F-blind using `experiments/analysis/exploratory-366bde960f72/secondary.json`. S1 and S2 use disjoint seed ranges. The ablation and pre-onset counts were secondary S1 analyses.
3. Choose validation-0-20-80 to inspect a measured cancellation and post-gate audio. Choose causal-bridge-01 to inspect the separate causal effect smoke call. The local receiver supports explicit idempotency. Authentication, provider status and compensating effects elsewhere require independent contracts.
4. Run `python scripts/audit_checkpoint.py` for the current artifact-to-receipt audit. `python scripts/workflow.py reproduce --tier full` generates a new receipt. Each attempt retains its own logs.

## Publication boundary

See research/PHASE_AUDIT.md for all 24 numbered assignments and research/release_obligations.json for outstanding scope. The present working paper concerns a synthetic controller and an isolated browser audio graph. The comparison generalizes only over the tested generator. Forty-millisecond speech windows on isolated digits cannot establish intelligibility, exact source sample continuity, or what a person heard. An independent reviewer and author must still make their own decisions.
