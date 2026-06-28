# Agents Guide

This repository is a Python resume intelligence app with Streamlit and FastAPI entry points.

## Working Rules

- Keep resume data, model files, local databases, reports, uploads, and secrets out of git.
- Prefer small, focused changes with tests for parsing, scoring, matching, and API behavior.
- Run local quality gates before handing off:

```powershell
ruff check .
mypy .
pytest
```

- Run the full hook set after installing dev dependencies:

```powershell
pre-commit run --all-files
```

## Key Files

- `app.py`: Streamlit UI.
- `api.py`: FastAPI entry point.
- `parser.py` and `text_extractor.py`: PDF/DOCX extraction.
- `llm.py` and `resume_parser.py`: local LLM JSON parsing.
- `modules/scorer.py`: ATS scoring.
- `modules/matcher.py`: job description matching.

## Commit Style

Use Conventional Commits, for example:

```text
feat(parser): support docx normalization
fix(ci): add missing audit dependency
docs: update user manual
```

