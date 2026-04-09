## Technical Decisions

1. Decoupled post-processing architecture
- The guardrail is an external deterministic layer, not prompt-only behavior.
- Why: improves controllability, repeatability, and auditability of citation decisions.

2. Hybrid matching strategy
- Citation matching combines lexical and semantic retrieval.
- Why: lexical matching handles exact terms and identifiers; semantic matching handles intent and paraphrases.

3. Default embedding model: all-MiniLM-L6-v2
- Local HuggingFace embeddings are preferred for baseline operation.
- Why: strong latency-performance balance for real-time guardrail decisions.

4. Rejection option with threshold
- The system abstains from citing when confidence is below a decision threshold.
- Why: reduces unsupported citations and extrinsic hallucination risk.

5. Resilience via fallback path
- On embedding provider failure or timeout, matching degrades to deterministic keyword mode.
- Why: preserves core grounding behavior under infrastructure stress.

6. Grounding-first citation policy (R1-R5)
- Chitchat and ungrounded responses do not receive citations.
- Citations are append-only and must not alter original answer semantics.
- Existing URLs are never duplicated.

7. Observability and continuous validation
- Decision health is tracked with status counters and latency monitoring.
- Why: enables operational auditing and long-term quality control.
