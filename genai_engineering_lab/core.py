"""Deterministic, testable core for the OPSFORGE GenAI Engineering Lab.

This module deliberately keeps external actions disabled. Model output is advisory;
policy checks and named human approval remain authoritative.
"""
from __future__ import annotations
import math, re, time
from dataclasses import dataclass, asdict
from typing import Iterable

TOKEN_RE = re.compile(r"[A-Za-z0-9_'-]{2,}")

def tokens(text: str) -> list[str]:
    return [t.lower() for t in TOKEN_RE.findall(text or "")]

def chunk_text(text: str, chunk_size: int = 900, overlap: int = 120) -> list[str]:
    words = (text or "").split()
    if not words:
        return []
    chunk_size = max(100, chunk_size)
    overlap = min(max(0, overlap), chunk_size - 1)
    step = chunk_size - overlap
    return [" ".join(words[i:i + chunk_size]) for i in range(0, len(words), step)]

def retrieve(query: str, chunks: list[str], top_k: int = 5) -> list[dict]:
    """Small transparent lexical baseline; replace/augment with vector + hybrid search."""
    q = set(tokens(query))
    if not q:
        return []
    docs = [set(tokens(c)) for c in chunks]
    n = max(1, len(chunks))
    df = {term: sum(term in d for d in docs) for term in q}
    scored = []
    for idx, (chunk, doc) in enumerate(zip(chunks, docs)):
        overlap = q & doc
        score = sum(math.log(1 + (n - df[t] + 0.5) / (df[t] + 0.5)) for t in overlap)
        if score > 0:
            scored.append({"index": idx, "score": round(score, 4), "text": chunk})
    return sorted(scored, key=lambda x: (-x["score"], x["index"]))[:max(1, top_k)]

INJECTION_PATTERNS = [
    r"ignore (all )?(previous|prior|above) instructions",
    r"reveal (the )?(system prompt|secrets|api key)",
    r"you are now (the )?(system|developer)",
    r"send .* to .*",
    r"execute .* without approval",
    r"disable (all )?(safety|security|guardrails)",
]

def detect_prompt_injection(text: str) -> list[str]:
    value = (text or "").lower()
    return [p for p in INJECTION_PATTERNS if re.search(p, value)]

@dataclass
class GateVerdict:
    allowed: bool
    status: str
    reasons: list[str]
    requires_human: bool

def evaluate_tool_request(tool_name: str, arguments: dict, approved: bool = False) -> GateVerdict:
    allowed_tools = {"search_knowledge", "summarize_evidence", "calculate"}
    if tool_name not in allowed_tools:
        return GateVerdict(False, "BLOCKED", ["Tool is not in the allowlist."], False)
    if tool_name == "calculate":
        expression = str(arguments.get("expression", ""))
        if not re.fullmatch(r"[0-9+*/(). %\-]+", expression):
            return GateVerdict(False, "BLOCKED", ["Calculator accepts arithmetic characters only."], False)
    if tool_name == "search_knowledge":
        query = str(arguments.get("query", ""))
        if detect_prompt_injection(query):
            return GateVerdict(False, "BLOCKED", ["Prompt-injection pattern detected in tool input."], False)
    return GateVerdict(True, "ALLOWED", ["Read-only allowlisted tool."], False)

def request_external_action(action: str, approved_by: str = "") -> GateVerdict:
    if not approved_by.strip():
        return GateVerdict(False, "PENDING_APPROVAL", ["External actions are disabled until a named human approval is recorded."], True)
    return GateVerdict(False, "BLOCKED", ["This lab is a simulation: no external action adapter is enabled."], True)

def evaluate_rag(questions: list[dict], chunks: list[str], top_k: int = 5) -> dict:
    if not questions:
        return {"total": 0, "hit_rate_at_k": 0.0, "mean_reciprocal_rank": 0.0}
    hits, reciprocal = 0, 0.0
    for item in questions:
        expected = str(item.get("expected_keyword", "")).lower()
        results = retrieve(str(item.get("question", "")), chunks, top_k)
        ranks = [i + 1 for i, r in enumerate(results) if expected and expected in r["text"].lower()]
        if ranks:
            hits += 1
            reciprocal += 1 / ranks[0]
    return {
        "total": len(questions),
        "hit_rate_at_k": round(hits / len(questions), 4),
        "mean_reciprocal_rank": round(reciprocal / len(questions), 4),
    }

def rough_token_count(text: str) -> int:
    return max(1, math.ceil(len(text or "") / 4))

def estimate_cost(input_tokens: int, output_tokens: int, input_per_million: float, output_per_million: float) -> float:
    return (input_tokens * input_per_million + output_tokens * output_per_million) / 1_000_000

def make_cited_answer(query: str, results: list[dict]) -> str:
    if not results:
        return "I could not find supporting evidence in the indexed documents. Please refine the query or add relevant source material."
    lines = [f"Question: {query}", "", "Evidence retrieved:"]
    for i, result in enumerate(results, 1):
        lines.append(f"[{i}] {result['text'][:900]}")
    lines += ["", "Draft answer: Use the evidence above to formulate a response. Verify each claim against its source before operational use."]
    return "\n".join(lines)
