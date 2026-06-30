"""Fail CI when required compliance files are missing."""

from __future__ import annotations

from pathlib import Path

REQUIRED_PATHS = [
    "README.md",
    "CONTRIBUTING.md",
    "USER_MANUAL.md",
    "AGENTS.md",
    "CHANGELOG.md",
    "SECURITY.md",
    "CODE_OF_CONDUCT.md",
    "LICENSE",
    ".gitignore",
    ".editorconfig",
    ".env.example",
    "Dockerfile",
    ".dockerignore",
    ".gitlab-ci.yml",
    ".pre-commit-config.yaml",
    ".gitleaks.toml",
    ".semgrep.yml",
    "cliff.toml",
    ".specify/constitution.md",
    ".specify/memory/constitution.md",
    ".specify/templates/spec-template.md",
    ".specify/templates/plan-template.md",
    ".specify/templates/tasks-template.md",
    "specs/resume-intelligence/spec.md",
]


def main() -> int:
    missing = [path for path in REQUIRED_PATHS if not Path(path).exists()]
    if missing:
        print("Missing compliance files:")
        for path in missing:
            print(f"- {path}")
        return 1

    print(f"Compliance file check passed ({len(REQUIRED_PATHS)} files).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
