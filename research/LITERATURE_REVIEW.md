# Discovery review · 5 December 2026

**Continuously Predicting and Processing Barge-in During a Live Spoken Dialogue Task**. Continuous prediction and action during system speech. Live dialogue task. Continuous decisions precede this work; effect magnitudes not extracted. Task-specific policy; transport conditioning not established from record. [Primary record](https://aclanthology.org/W13-4063/)

**Contextual Acoustic Barge-In Classification for Spoken Dialog Systems**. Distinguish genuine and false barge-in. Supervised classification of acoustic representations. Authors report accuracy/latency benefits relative to lexical baseline. Acoustic classifier not reproduced here. [Primary record](https://www.isca-archive.org/interspeech_2022/bekal22_interspeech.html)

**Voice Activity Projection: Self-supervised Learning of Turn-taking Events**. Anticipate turn changes and backchannels. Joint future activity prediction. Four zero-shot tasks compared to previous approaches. Projected activity is a different endpoint from physical stop latency. [Primary record](https://www.isca-archive.org/interspeech_2022/ekstedt22_interspeech.html)

**A General, Abstract Model of Incremental Dialogue Processing**. Model incremental dialogue state. Abstract processing units and dependencies. Formal antecedent for provisional dialogue state. Physical playback evidence needs separate instrumentation. [Primary record](https://aclanthology.org/E09-1081/)

**Full-Duplex-Bench v1.5: Evaluating Overlap Handling for Full-Duplex Speech Models**. Measure overlap behavior. Four scenario types across five agents. Different yielding and continuity behaviors reported. Scope is model evaluation; this experiment fixes the recognizer. [Primary record](https://arxiv.org/abs/2507.23159)

**Time, Clocks, and the Ordering of Events in a Distributed System**. Distributed ordering. Happens-before and logical clocks. Partial order can be extended by a consistent total order. Total ordering does not identify physical playout time. [Primary record](https://lamport.azurewebsites.net/pubs/time-clocks.pdf)

**Sagas**. Long transactions. Sequence of local transactions and compensations. Compensation permits interleaving local work. Compensation needs domain semantics. [Primary record](https://www.cs.cornell.edu/andru/cs711/2002fa/reading/sagas.pdf)

## Implementations and measurement standards

WebSocket played duration plus conversation.item.truncate. Precise transcript alignment is not available. Compare scalar duration with range-aware prefix at matched observation boundaries. [openai](https://developers.openai.com/api/docs/guides/realtime-conversations)

Tool interruption behavior depends on SDK and operation; Python work can continue after speech is interrupted. Compare receiver outcomes after ambiguous completion and restart. [livekit](https://docs.livekit.io/agents/logic/tools/definition/)

Media mark and clear are existing playout/flush mechanisms. Returned marks for cleared items must not certify playback. [twilio](https://www.twilio.com/docs/voice/media-streams/websocket-messages)

Controlled SIP measurement of VAD versus transcript trigger is existing work. Our browser loopback changes the observation site and is not a replication. [onset](https://github.com/rmsdev0/telnyx-onset)

Jitter and cumulative packet statistics describe RTP reception; per-word render coverage needs separate evidence. [stats](https://www.w3.org/TR/webrtc-stats/)

Atomic local event release still requires receiver idempotence. [outbox](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html)

RTP ticks, sequence and wall time have distinct purposes. [rtp](https://datatracker.ietf.org/doc/html/rfc3550)

These entries reflect published descriptions. No framework implementation or commercial service was independently replicated in this review.
