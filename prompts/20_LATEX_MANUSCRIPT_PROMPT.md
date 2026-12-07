# 20 · Write and compile the evidence-linked manuscript

**Assigned role** — Technical author and research integrity editor.

**Objective** — Develop a LaTeX manuscript whose literature, mathematical and numerical claims can be audited independently.

## Prerequisites and required inputs

Early pass requires scoped RQs, bibliography and formal model. Results pass requires registered protocol, sealed artifacts, analysis outputs and real testbed report. Read the claim ledger.

**Dependencies** — LaTeX distribution with the chosen supported engine, BibTeX/bibliography tooling, generated figures/tables and reproducibility driver.

## Implementation instructions

Build a compilable skeleton early with restrained typography, stable labels, `paper/sections/mathematical_framework.tex`, a single bibliography and clearly marked internal evidence placeholders. Use draft watermarks/status where appropriate. A draft lacking experimental evidence may describe the questions and planned methods. Add results, comparative abstract and conclusion only after applicable experiments execute.

| Manuscript part | Evidence and writing responsibility |
|---|---|
| 1–4 Abstract; Introduction; Background and Related Work; Problem Statement | Scope the contribution, explain interruption opportunity and distinguish existing implementations from hypotheses. Each literature assertion resolves to a verified citation. |
| 5–8 Distributed System Model; Delay-Adaptive Interruption Control; Spoken-Horizon Causal Reconciliation; Tool Execution Safety | Define time domains and observation limits, stopping objective and proof status, conservative horizon and conditional effect protocol. Include invalidated conjectures and boundary cases. |
| 9–12 Simulation Methodology; Experimental Evaluation; Real-World Testbed; Ablation and Sensitivity Analysis | Report splits, baselines, held-out runs, units, operating points, CI and denominators. Show host/runtime, measured impairment and testbed boundary, provider overhead, simulator/testbed disagreement and cost of safe progress. |
| 13–15 Discussion; Limitations; Threats to Validity | Discuss alternatives, action-location effects, calibration drift, speech/language coverage, model assumptions, data selection, physical output uncertainty and user-perception limits. |
| 16–19 Reproducibility and Artifact Availability; Conclusion; References; Mathematical and Experimental Appendices | List precise revision, archive/availability status and commands. Use the final supported scope, proof derivations, metric definitions and failed or inconclusive cases. |

Create claim IDs with kind (empirical/theorem/literature/config), text location and backing reference. For empirical numbers link run/config hashes, query, table row, interval and units. For design parameters link frozen config or authoritative literature; for proofs link theorem ID, assumptions and status. Generate numeric macros, tables and figure links directly from analysis artifacts. Validate every numeric result in text, captions and abstract. Cite authentic primary records, preserve author identity, mark pending metadata, and document AI assistance consistent with verified submission policy and the human author’s actual use. Never supply invented affiliations, funding, author approval or artifact DOI.

Compile draft and final modes separately; final mode rejects pending placeholders, unresolved BibTeX keys, missing artifacts, unadjudicated critical findings, provisional novelty and claims exceeding their evidence. Inspect compiled PDF layout, labels, axes, table legibility, cross-references and appendices. Provide a short plain-language account of one observed session with its actual run ID.

## Expected outputs

`paper/main.tex`, `paper/references.bib`, `paper/sections/`, `paper/sections/mathematical_framework.tex`, `paper/appendices/`, `paper/figures/`, `paper/generated/`, `paper/claim_index.csv`, `paper/build/` logs/PDF, README build instructions.

## Acceptance criteria

Draft build succeeds early. Final build succeeds from fresh artifacts, with all 19 parts, verified claims, author disclosures and explicit limitations; numerical claims trace to frozen outputs and theorem language matches its proof status.

## Verification commands

Run from the implementation repository. Create the specified checks as part of this assignment where they do not yet exist. Record command, exit status and evidence path in the repository’s `BUILD_STATUS.md`. With uv-managed Python, `uv run --frozen python` can replace `python` after setup.

```text
python scripts/workflow.py paper --draft
python scripts/workflow.py paper --final
python scripts/verify_stage.py manuscript
```

## Failure handling and prohibited shortcuts

If evidence is absent, retain the draft status and remove or qualify the affected claim. Rebuild after any change to code, evidence or scope. No definitive abstract, conclusion, guessed reference, hand-copied performance number or false claim of public availability.

## Proceed when

Run the full reproduction gate and 21 on the candidate manuscript.
