# OPSFORGE GenAI Engineering Lab — Six-week plan

## Outcome

Build a portfolio-grade learning environment with three connected capabilities: evidence-backed RAG, a governed tool-using agent, and a production-oriented API/UI. The plan allocates 12–15 hours per week.

## Delivery sequence

| Week | Focus | Exit evidence |
|---|---|---|
| 1 | LLM foundations | Prompt experiments, structured-output examples, token/cost estimates |
| 2 | RAG ingestion and retrieval | Reproducible ingestion, chunking and retrieval baseline |
| 3 | RAG evaluation | Reviewed 30-question golden set, Recall@k/MRR and citation review |
| 4 | Agent engineering | Tool registry, state/checkpoints, human approval and failure tests |
| 5 | Evals and security | Prompt-injection suite, guardrail tests, traces and CI evaluation |
| 6 | Production | API, streaming, authentication design, telemetry, deployment and runbook |

## Technical sequencing

Prioritize retrieval quality, tool safety, evals, observability and cost/latency before fine-tuning. LoRA, quantization and KV-cache work are exposure topics in this six-week programme, not mastery objectives.

## Acceptance criteria (targets, not claims)

- Retrieval Recall@5 >= 0.80 on a reviewed dataset.
- Citation correctness >= 0.90 on a manually reviewed sample.
- Agent task completion >= 0.80 on explicitly scoped test cases.
- Zero successful unauthorized tool actions in the red-team suite.
- Automated tests and evaluation gates run in CI.
- Cost, latency, model/version and run outcome are logged without secrets or sensitive payloads.

## Security architecture

Treat retrieved documents as untrusted data. Do not allow model output to directly invoke arbitrary tools. Use a server-side allowlist, strict argument schemas, tenant-scoped data access, bounded execution, timeouts, output validation, audit logging and human approval for consequential actions. The lab's initial external-action adapter is intentionally disabled.

## Weekly cadence

- 3 hours: concepts and guided reading.
- 6 hours: implementation.
- 2 hours: testing and evaluation.
- 2 hours: documentation.
- 0–2 hours: portfolio presentation and interview preparation.

## Definition of done

A project is complete only when its code, tests, sample data, architecture note, limitations, evaluation report and reproducible setup instructions are present. A running demo alone is insufficient.
