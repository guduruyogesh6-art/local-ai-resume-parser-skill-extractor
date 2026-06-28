# Contributing

Thanks for improving TalentLens AI. This project is local-first, so keep privacy, reproducibility, and simple developer workflows in mind.

## Local Setup

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt -r requirements-dev.txt
pre-commit install
pre-commit install --hook-type commit-msg
```

## Before You Commit

Run the full local gate:

```powershell
pre-commit run --all-files
```

For focused checks:

```powershell
black --check .
isort --check-only .
ruff check .
mypy .
pytest
bandit -c pyproject.toml -r .
pip-audit -r requirements.txt
safety check -r requirements.txt
detect-secrets scan --baseline .secrets.baseline
```

## Commit Messages

Use Conventional Commits:

```text
feat(scope): short summary
fix(scope): short summary
docs: short summary
```

The commit hook and GitLab CI both validate the message format.

## GitLab Runner

The CI pipeline expects a local runner tagged `local`. To use a differently tagged runner, update `default.tags` in `.gitlab-ci.yml`.

## Pull Request Checklist

- The app still runs through Streamlit or FastAPI for the touched flow.
- `pre-commit run --all-files` passes.
- New behavior has focused tests where practical.
- No resume files, model files, secrets, databases, or generated reports are committed.
- The changelog is updated for user-facing changes.

