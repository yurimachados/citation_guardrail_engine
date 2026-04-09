from __future__ import annotations

from fastapi import FastAPI


app = FastAPI(
    title="Citation Guardrail Engine",
    version="0.1.0",
    description=(
        "Citation Guardrail Engine: a deterministic post-processing API that enforces "
        "R1-R5 citation rules, preserves answer semantics with append-only citations, "
        "and provides observability for citation decision outcomes."
    ),
)


@app.get("/")
def root() -> dict[str, str]:
    return {
        "service": "citation-guardrail-engine",
        "status": "running",
    }


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}