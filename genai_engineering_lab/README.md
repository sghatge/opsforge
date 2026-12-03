# OPSFORGE GenAI Engineering Lab

A six-week, build-first learning and portfolio environment covering LLMs, RAG, agents, evaluations, security and production engineering.

## Run locally

Python 3.10+ recommended.

```bash
cd genai_engineering_lab
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## Current implementation

- LLM prompt/token workbench (no provider call in the baseline).
- TXT/MD/PDF ingestion, chunking and transparent lexical retrieval.
- Evidence-first answer scaffold with source labels.
- Allowlisted tool gate, heuristic injection detector and simulated external-action block.
- Retrieval hit-rate@k and MRR evaluation.
- Editable token-cost estimator and production readiness checklist.
- Six-week curriculum.

## Engineering boundaries

This is a portfolio starter, not a production-ready enterprise service. The initial retriever is lexical, not embedding-based or vector search. The injection detector is heuristic and cannot prove safety. No external action is executed. Do not upload confidential customer, employee or production data.

## Next implementation increments

1. Embedding adapter + pgvector/FAISS and hybrid retrieval.
2. Reranker, query rewriting, source-level citations and 30+ reviewed Q&A cases.
3. LangGraph or equivalent state/checkpoint orchestration.
4. OpenTelemetry traces, provider adapters, FastAPI streaming endpoint.
5. Authentication, tenant isolation, rate limits, CI evaluation gates and deployment hardening.

See [six-week build plan](../docs/GENAI_ENGINEERING_LAB_PLAN.md).
