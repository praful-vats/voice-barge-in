# 01 · Research charter and falsifiable questions

**Assigned role** — Academic supervisor and experimental designer.

**Objective** — Turn the two candidate interventions into answerable questions and estimands before their performance is known.

## Prerequisites and required inputs

Read the project objective in 00. Start from the working title and an empty or existing research directory. Inspect any prior charter and log changes.

**Dependencies** — Markdown and CSV; official sources enter through 02. Build the dependency-free stage validator described below so discovery has a runnable entry point.

## Implementation instructions

Write a charter defining the intervention, mechanism, subject population, unit of assignment, evidence boundary and minimum useful effect. Use a session as a cluster. Separate simulated latent interruptions, scripted labels, audible overlap proxies and any ethically authorized human ratings. Specify what would make a conclusion negative, inconclusive or out of scope.

Use the following starter hypotheses. For **each** row expand independent and dependent variables, fixed controls, confounders, evaluation populations, metrics and units, null and alternative, rejection/acceptance rule, threshold rationale and required evidence. Distinguish failing to reject from establishing equivalence. Numeric margins are design decisions; justify and freeze them before held-out data.

| RQ | Contrast and candidate decision rule | Design issue to control |
|---|---|---|
| 1 | Joint test: paired overlap reduction exceeds a meaningful minimum **and** the upper CI bound on excess false interruptions stays inside a predeclared margin. Null is failure of either component. | Match acoustic evidence, opportunity definitions and action location. Report misses. |
| 2 | Determine whether stop regions are nested as effective delay changes within a specified model class. Negation requires a state witnessing failure; a restricted theorem requires a derivation. | Hold horizon, cost, information pattern and transition kernel assumptions fixed or expose how they depend on delay. |
| 3 | Test coverage and width of the acknowledged rendered interval against specified targets. Evaluate by alignment and ACK loss, with maximum widths and calibration strata. | Independent playback reference, clock calibration, gaps and unmeasured device latency. |
| 4 | Compare signed and absolute context errors after interruption to full retention and stronger truncation baselines. Bound over-truncation as well as stale retention. | Hold response content, tokenizer, opportunity and true endpoint constant. |
| 5 | Compare orphan and premature effect rates under explicit dependencies; constrain authorization violations and examine progress of admissible work. | Match provider semantics, authorization and fault schedules. A controller that never executes must fail liveness. |
| 6 | Estimate incremental decision/settlement latency, bytes, CPU, memory and unavailability against declared engineering budgets; use equivalence/non-inferiority only with justified margins. | Match hardware, tracing level, concurrency, browser and workloads. |

Create the initial claim ledger with evidence classes (literature, deduction, simulation, controlled WebRTC, human perception). Decide what evidence would change the primary arXiv category. Keep a change history of RQs following discovery. Build a small standard-library `scripts/verify_stage.py` dispatcher with a real `charter` check: parse the RQ matrix, validate unique rows/obligatory fields, flag undecided margins as open. Later phase owners add named checks. Unknown stage must exit nonzero.

## Expected outputs

`research/CHARTER.md`, `research/RESEARCH_QUESTIONS.md`, `research/rq_matrix.csv`, `research/claim_ledger.csv`, `scripts/verify_stage.py`.

## Acceptance criteria

Six distinct RQs include testable nulls or, for RQ2, a quantified conjecture and its negation. Name primary and exploratory endpoints, who supplies independent ground truth, and when thresholds must be frozen.

## Verification commands

Run from the implementation repository. Create the specified checks as part of this assignment where they do not yet exist. Record command, exit status and evidence path in the repository’s `BUILD_STATUS.md`. With uv-managed Python, `uv run --frozen python` can replace `python` after setup.

```text
python scripts/verify_stage.py charter
```

## Failure handling and prohibited shortcuts

If an effect size is unknown, plan an external rationale or pilot estimate, set its freeze deadline and mark it unresolved. Do not derive a success margin from final results.

## Proceed when

Pass the charter schema and open 02. Final numerical margins are a hard prerequisite for 14’s confirmatory freeze.
