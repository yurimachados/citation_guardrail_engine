# Copilot Instructions for Citation Guardrail Engine

## Tech Stack

- Python 3.11 with FastAPI
- Pydantic v2 for request/response validation
- Uvicorn as ASGI server
- HuggingFace embeddings as default provider
- OpenAI embeddings as optional provider via config flag/env var

## Project Conventions

- Enforce guardrail rules R1-R5 before any citation injection
- Never modify the semantic meaning of `llm_answer`; only append citation when required
- Never duplicate citation URLs in `final_answer`
- Keep guardrail decisions deterministic and explainable through `citation_decision.reason`
- Matching strategy must be configurable (`keyword`, `semantic`, optional `hybrid`)
- On embedding provider failure, fallback to deterministic keyword matching
- Do not hardcode API keys; use environment variables only
- Keep endpoint contract stable for `POST /guardrail` and `GET /health`

## Testing Requirements

- Use pytest for unit and integration tests
- Maintain golden set with at least 10 cases
- Always cover: chitchat, ungrounded, already present, injected, no match
- Include edge coverage for: ambiguous keyword, empty candidate list, below-threshold match, close-score candidates
- Keep an eval script that outputs per-case pass/fail and `correct_decision_rate`
- Seed cases (5 provided in spec) must pass at 100%

## Security

- Never log secrets (API keys, tokens) or sensitive user data
- Validate all inputs with Pydantic schemas
- Sanitize and validate candidate URLs before output rendering
- Restrict provider credentials to environment variables
- Fail safe: if provider errors/timeouts occur, never break the endpoint response
