# TalentLens AI

TalentLens AI is an offline-first resume intelligence app. It extracts text from PDF/DOCX resumes, asks a local model to produce structured JSON, scores ATS readiness, compares the resume against a job description, and exports the result.

## Features

- PDF and DOCX resume upload
- Local text extraction with PyMuPDF and python-docx
- Local LLM parsing through Ollama or llama.cpp-compatible models
- ATS scoring, job-description matching, and improvement feedback
- Streamlit UI and FastAPI API entry points
- SQLite persistence for parsed resume data
- JSON report export
- Local-first quality gates for formatting, linting, typing, tests, dependency audit, secret scanning, and Conventional Commits
- AGPLv3 licensing and repository health files required for compliance checks

## Requirements

- Python 3.11 or newer
- A local Ollama runtime for LLM parsing
- A local model such as `qwen2.5:3b`
- GitLab Runner registered on your machine with the `local` tag
- Optional local binaries for full parity with the CI hooks: `gitleaks` and `git-cliff`

## Setup

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt -r requirements-dev.txt
pre-commit install
pre-commit install --hook-type commit-msg
```

Pull the default model:

```powershell
ollama pull qwen2.5:3b
```

Run the Streamlit app:

```powershell
streamlit run app.py
```

Run the API:

```powershell
uvicorn api:app --reload
```

## Quality Gates

The repository defines more than ten local checks through pre-commit and GitLab CI:

- trailing whitespace
- end-of-file normalization
- YAML validation
- TOML validation
- JSON validation
- merge-conflict detection
- large-file protection
- mixed-line-ending normalization
- debug statement detection
- private-key detection
- requirements sorting
- Black formatting
- isort import sorting
- Ruff linting
- mypy type checking
- Pylint linting
- Flake8 linting
- Vulture dead-code analysis
- Pyupgrade syntax modernization
- pytest with coverage
- Bandit static security scan
- Semgrep static security scan
- detect-secrets secret scan
- Gitleaks secret scan configuration
- pip-audit dependency scan
- Safety dependency scan
- Git-Cliff changelog configuration
- Conventional Commit validation

Run everything locally:

```powershell
pre-commit run --all-files
pytest
```

## GitLab CI

`.gitlab-ci.yml` is configured for a local GitLab Runner using the `local` tag. Register a runner on the same machine and give it that tag, or update the `tags` value in the CI file to match your runner.

Pipeline stages:

- `validate`: metadata build, dependency consistency, semantic commit title
- `quality`: pre-commit, formatting, linting, type checking
- `security`: Bandit, dependency audits, secret scanning
- `test`: pytest

## Conventional Commits

Commit messages must use this format:

```text
type(optional-scope): short summary
```

Examples:

```text
feat(parser): support docx uploads
fix(ci): install dev dependencies
docs: add runner setup notes
```

Allowed types are `build`, `chore`, `ci`, `docs`, `feat`, `fix`, `perf`, `refactor`, `revert`, `style`, and `test`.

## Privacy

TalentLens AI is designed to run without cloud LLM APIs. Resume files, extracted text, model responses, SQLite data, and generated reports stay local unless you explicitly move or publish them.

## Compliance Files

The repository includes `LICENSE`, `CONTRIBUTING.md`, `USER_MANUAL.md`, `AGENTS.md`, `SECURITY.md`, `CODE_OF_CONDUCT.md`, `.editorconfig`, `.env.example`, `Dockerfile`, `.dockerignore`, `.gitlab-ci.yml`, `.pre-commit-config.yaml`, `cliff.toml`, `.gitleaks.toml`, `.semgrep.yml`, and Spec-Kit files under `.specify/` and `specs/`.
