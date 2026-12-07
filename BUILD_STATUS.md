# Build status, 7 December 2026

**Working-paper checkpoint passes technical reproduction. Publication remains open.** The copy of the original 24 instructions is in prompts/. See research/PHASE_AUDIT.md for the deliverable and scope of every numbered assignment.

| Work | Actual evidence | Outcome |
|---|---|---|
| Exploratory simulation S1 | exploratory-366bde960f72 | 10,000 paired worlds. F minus A was +52 ms in p95 overlap and +14.4 percentage points in false stops. |
| Prospective simulation S2 | replication-plan-bf6f11644407; replication-3e4c1ebbbd30 | Fresh 10,000-world seed block. Effects were +40 ms [39, 56] and +15.1 points [13.8, 16.4]. Brackets denote paired bootstrap 95% intervals. |
| Secondary analysis | experiments/analysis/exploratory-366bde960f72/secondary.json | F and F-blind differed on 39/10,000 decisions. The median and p95 alone cannot establish equivalence. |
| Controlled transport | testbed/traces/validation-*.json and WAVs | Nine bidirectional validation calls. Application and independent PCM marker sets agreed in all nine. |
| Independent word reference | pilot-34437863a750, evaluation-44ab300da8b8 | Six pilot and 24 held-out digit calls. Of 24 reference decisions, 4 were complete, 12 incomplete and 8 indeterminate. Early/guarded rules committed 8/4 of the 12 incomplete and withheld 0/1 of the four complete words. |
| External effects | tests/test_dependencies.py, testbed/traces/causal-bridge-01.json, experiments/analysis/tool-factorial.csv | 640 scoped scheduling cases, durable mock dependency, compensation, unknown-outcome and retry tests plus a live browser-to-journal call. |
| Software and model checks | full-15187f5d8066/00.log and 01.log under experiments/manifests/verification | 13 passing tests, 168 enumerated receipt cases and an exact two-step witness. |
| Observatory | dashboard/check.cjs | Passed browser navigation, original cohort and canonical session drill-down, received PCM, tool history and the independent digit trial view. |
| Overhead | experiments/results/costs-word-v1.csv | 400 observations from 200 paired timed replays. Measured host cost and reconstructed ACK payload are reported separately. |
| Paper and sources | paper/build/main.pdf; verification/full-15187f5d8066/manuscript-source.zip | Seven-page PDF, generated bibliography, and successful isolated rebuild of the exact source ZIP. |
| Clean reproduction | experiments/manifests/verification/full-15187f5d8066/receipt.json | 16 steps passed, 160,000 canonical policy rows matched, both word scores and detailed reference windows matched. |

The original full-clean.log contains a failed bundle download. The subsequent one-cohort clean build (full-7e0a745b99c0) and current two-cohort build have independent receipts. Original trial data and failed attempts are retained.

Run `python scripts/audit_checkpoint.py` to verify the current paper, archives and evidence. Run `python scripts/verify_stage.py release` for the broader publication gate. A blocked release exits 2. See research/release_obligations.json and docs/manual_verification.md for remaining responsibilities.
