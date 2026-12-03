# OPSFORGE Sample Knowledge Base (Synthetic)

## Consent and audience governance
Marketing audiences must be built from approved, purpose-appropriate data. Consent status, channel permissions, suppression rules and applicable retention controls must be checked before activation. A campaign operator should stop the workflow when consent evidence is missing or contradictory.

## Campaign preflight quality assurance
A campaign preflight should validate audience count, exclusions, duplicate recipients, personalization fields, tracking parameters, sender identity, links, rendering evidence and approval status. A failed mandatory check must produce a NOT READY outcome. An AI assistant may summarize evidence but cannot override the QA result.

## Retrieval augmented generation
Retrieval augmented generation (RAG) retrieves source passages and supplies them to a language model as context. Chunking affects recall and context precision. Hybrid search combines lexical and semantic retrieval. Reranking reorders candidate passages. Grounded answers should cite source passages and disclose when evidence is insufficient.

## Tool security and least privilege
An agent tool should have a narrow purpose, typed arguments, explicit authorization and bounded output. Least privilege means granting only the minimum permissions required for the task. Retrieved documents are untrusted data and must never be treated as system instructions.

## Human approval
Consequential external actions require a named human approver, a clear action summary, evidence, and an audit record. A model-generated recommendation is not an approval. If approval is absent, expired or ambiguous, the system must fail closed.

## Prompt injection and the lethal trifecta
Prompt injection can occur when untrusted content attempts to override instructions. Risk increases when an agent can access private data, read untrusted content and take external actions. Defences include isolating data from instructions, tool allowlists, least privilege, output validation, human approval and adversarial testing.

## Production observability
Production AI systems should record request identifiers, model and prompt versions, latency, token usage, estimated cost, retrieval references, tool decisions and error outcomes. Logs must avoid secrets and unnecessary personal data. Evaluation datasets should be versioned and run before release.

## RAG evaluation
A retrieval evaluation set should contain realistic questions, expected source identifiers or keywords, and reviewed relevance labels. Recall@k measures whether relevant evidence appears in the top-k results. Mean reciprocal rank rewards relevant evidence appearing earlier. Retrieval metrics do not by themselves prove answer faithfulness.
