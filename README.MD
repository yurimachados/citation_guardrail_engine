# Citation Guardrail Engine

## Setup

1. Create and activate a virtual environment.

```bash
python3.11 -m venv .venv
source .venv/bin/activate
```

2. Install dependencies.

```bash
python -m pip install -r requirements.txt
```

3. Run the API.

```bash
uvicorn src.main:app --reload
```

4. Verify the service.

```bash
curl http://localhost:8000/
curl http://localhost:8000/health
```

Expected:
- `/` returns service status.
- `/health` returns `ok`.
