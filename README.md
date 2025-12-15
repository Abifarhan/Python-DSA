DSA Python Workspace
====================

Starter workspace for practicing data structures & algorithms in Python.

Structure
- `problems/` - problem implementations
- `tests/` - pytest tests
- `run.py` - simple CLI to run problems
- `requirements.txt` - dependencies
- `pyproject.toml` - project metadata

Quick start

1. Create a virtual environment:

```bash
python -m venv .venv
# Activate on Windows:
.venv\Scripts\activate
```

2. Install dev deps:

```bash
python -m pip install -r requirements.txt
```

3. Run tests:

```bash
pytest -q
```

Windows note
-
- If `python` is not found, install Python 3.8+ from https://python.org and ensure the installer adds Python to PATH.

CI / Running here
-
- Tests couldn't be executed from this assistant because the hosted environment doesn't have `python` available. You can run the commands above locally.
