# Security Policy

## Supported Versions

Security fixes are accepted for the `main` branch.

## Reporting a Vulnerability

Do not open public issues for sensitive reports. Contact the repository maintainers through the project owner or GitLab private disclosure channel.

Please include:

- affected file or workflow
- reproduction steps
- expected and actual behavior
- impact assessment
- suggested fix, if known

## Security Baseline

This project uses local-first processing and includes checks for:

- secret scanning with detect-secrets and Gitleaks configuration
- dependency audit with pip-audit and Safety
- static analysis with Bandit and Semgrep
- linting and type checking with Ruff, Pylint, Flake8, Vulture, Pyupgrade, and mypy

