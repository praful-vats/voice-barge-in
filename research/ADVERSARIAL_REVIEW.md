# Adversarial review of the exploratory checkpoint

Evidence examined: the frozen cohort summary for exploratory-366bde960f72, the nine trial rows in experiments/analysis/webrtc-validation.csv, the simulation and controller implementations, the bounded model checker and receiver failure tests. This is an internal review. An independent external assessment has not occurred.

| Severity | Finding | Consequence and disposition |
|---|---|---|
| Critical for a superiority claim | The joint RQ1 criterion failed in both dimensions. F increased p95 overlap by 52 ms and false stops by 14.4 percentage points relative to A. | Withdraw the superiority claim for this generator. Preserve the adverse result and confidence intervals. |
| Major | F and F-blind both had a marginal p95 of 412 ms. F versus A changes both the statistical decision rule and the use of network data. | Attribute the primary contrast to the whole controller. A separate paired F versus F-blind comparison is necessary to isolate the implemented RTT input. Equal marginal quantiles alone cannot establish equivalence. |
| Major | A false stop before the labeled onset can remove subsequent agent speech and improve measured overlap. A policy that remains silent can score well on overlap alone. | Interpret overlap with false stops and misses. In a new design, record pre-onset interruptions on H1 worlds as an explicit outcome. Preserve the original estimand. |
| Major | The acoustic surrogate assumes iid binary cues, while the generator retains the previous cue with positive probability. RTT/2 can also be biased under asymmetry. | Restrict optimality to the stated surrogate. Do not interpret this experiment as measuring the best possible delay-aware policy. |
| Major | Browser receipts are based on spectral landmarks. The offline FFT sees the same output graph through a separate tap. | Nine agreements support software-boundary detection. They cannot verify correct word endings, unaltered samples across concealment, hardware output, or human hearing. |
| Major | The browser study has three trials per delay direction on one host, with a scripted source. | Report all observations and medians. Withhold population-level telephony and natural-dialogue conclusions. |
| Major | The tool-factorial experiment enumerates a small schedule; the durable Journal test uses a cooperative local receiver. | The receipt-loss test supports a scoped idempotency property. It does not prove global exactly-once effects, authorization across arbitrary DAGs or recovery for ambiguous irreversible operations. |
| Major | Summary-only and trace-emitting simulation modes share the same state transitions. | Their agreement checks instrumentation and replay. It is not an independent transport implementation or an external validation of the simulator. |
| Major | Existing work already applies continuous pause/continue/resume decisions and word alignment in a live dialogue task. | Keep playback-duration truncation and incremental decisions in the prior-art baseline set. A bounded-error protocol would need a closer pinned implementation comparison and a calibrated observation boundary. |

## Remediation order

1. Compare F and F-blind using saved paired rows, including disagreement counts at the session level.
2. Publish a pre-onset-stop sensitivity analysis with explicit denominators, labeled exploratory.
3. Validate natural-speech word alignment against an independent reference, or retain the narrower marker-only claim.
4. Complete full clean TeX reproduction and independent scientific review before marking the release ready.

Primary sources for the prior-art finding: [Selfridge et al., SIGDIAL 2013](https://aclanthology.org/W13-4063/) and [OpenAI Realtime conversations](https://developers.openai.com/api/docs/guides/realtime-conversations).
