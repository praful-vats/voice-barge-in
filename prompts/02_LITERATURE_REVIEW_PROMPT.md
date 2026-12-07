# 02 · Structured discovery and source verification

**Assigned role** — Information specialist and speech/distributed-systems researcher.

**Objective** — Build a reproducible review that can disconfirm each proposed contribution.

## Prerequisites and required inputs

Use `research/CHARTER.md` and `research/RESEARCH_QUESTIONS.md`. If invoked on an empty tree, reconstruct the scope from RQ1–6 in 01 and record its provisional status.

**Dependencies** — Web access or a manual verification queue, a CSV parser, BibTeX and the phase-01 validator.

## Implementation instructions

Create a dated search protocol before screening. Search arXiv, ACM DL, IEEE Xplore, ISCA Archive, ACL Anthology, Google Scholar, Crossref and Semantic Scholar. Inspect standards, official WebRTC documentation, official Pipecat and LiveKit repositories and public realtime API docs. Log engine, exact query, filters, execution date, returned/screened counts where obtainable, inclusion/exclusion reason and forward/backward citation chaining. Record inaccessible engines and the date range covered. Deduplicate preprint, journal and proceedings versions while preserving links.

| Strand | Starting queries to expand with synonyms |
|---|---|
| Speech and dialogue | ("barge-in" OR backchannel OR interruption) AND (turn-taking OR full-duplex OR incremental dialogue); voice activity projection; echo and double-talk; incremental ASR/TTS and revocation |
| Decision theory | sequential probability ratio test AND dependent observations; Bayesian optimal stopping AND delayed action; finite-horizon POMDP, monotone policy, delayed network control |
| Transport and timing | WebRTC jitter buffer, playout timestamps, output latency, clock drift, RTP timestamps, one-way delay asymmetry, local cancellation |
| Distributed state | causal consistency, speculative execution and rollback, event sourcing, acknowledgments, prefix reconciliation, committed dialogue state |
| External effects | transactional outbox, idempotency, exactly-once limitations, saga, compensation and irreversible effects, agent tool authorization, interrupted function calling |

Open the primary publication or publisher record for every included paper. Record verified title, authors, year, venue, DOI or arXiv ID (explicitly record when neither exists), canonical URL, page/section supporting the claim, problem, method, population/data, results with conditions, limitations, relevance, overlap and verifier/date. Flag claims that could only be checked in an abstract. Never silently backfill an inaccessible result. Document software behavior separately with version, commit permalink and file/symbol or API event, transport, configuration, docs retrieval date and reproduction status.

Inspect these concrete leads first. Treat them as starting points that require version-specific comparison:

- Inspect played-duration truncation, audio/text alignment and the differences between transport modes in the [Realtime conversations guide](https://developers.openai.com/api/docs/guides/realtime-conversations).
- Trace interruption handling and tool lifecycle in the [LiveKit turn documentation](https://docs.livekit.io/agents/logic/turns/), [tool documentation](https://docs.livekit.io/agents/logic/tools/definition/), [LiveKit Agents source](https://github.com/livekit/agents) and [Pipecat source](https://github.com/pipecat-ai/pipecat).
- Inspect prior incremental voice-activity prediction. Follow citations from [Ekstedt and Skantze’s ISCA record](https://www.isca-archive.org/interspeech_2023/ekstedt23b_interspeech.html).
- Resolve measured fields and clock semantics against the [WebRTC statistics specification](https://www.w3.org/TR/webrtc-stats/) and [Web Audio specification](https://www.w3.org/TR/webaudio/).

Add a validator that checks unique citation keys, resolvable internal links from claim rows to sources and nonempty verification status. Human or agent reading of the cited passage remains essential.

## Expected outputs

`research/LITERATURE_REVIEW.md`, `research/RELATED_WORK_MATRIX.csv`, `research/search_log.csv`, `research/screening.csv`, `research/MANUAL_VERIFICATION.md`, `paper/references.bib`.

## Acceptance criteria

All topic families and discovery sources have coverage or an explicit access gap. Included papers have all requested fields; implementation claims identify the tested version or say documentation-only. Export a matrix sortable by mechanisms, evidence and overlap.

## Verification commands

Run from the implementation repository. Create the specified checks as part of this assignment where they do not yet exist. Record command, exit status and evidence path in the repository’s `BUILD_STATUS.md`. With uv-managed Python, `uv run --frozen python` can replace `python` after setup.

```text
python scripts/verify_stage.py literature
```

## Failure handling and prohibited shortcuts

When offline, generate exact queries, target sources, claims to check, fields to fill and required corroboration in the manual queue. Keep uncited hypotheses separate. Never manufacture metadata, citations, URLs, result numbers or a claim of exhaustive search.

## Proceed when

Start 03 on verified rows. An unresolved search can support a provisional scope but cannot close the novelty gate.
