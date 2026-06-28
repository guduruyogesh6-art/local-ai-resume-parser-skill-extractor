# TalentLens AI Constitution

## Principles

1. Privacy first: resume data, local databases, reports, model files, and secrets must stay out of source control.
2. Offline capable: core resume parsing and scoring should work with local services and local models.
3. Testable behavior: parsing, scoring, matching, and export changes require focused tests.
4. Quality gates: formatting, linting, typing, security, dependency audit, and tests run in CI.
5. Conventional changes: commits and changelog entries follow Conventional Commits.

## Governance

Changes that affect user-visible behavior should update `README.md`, `USER_MANUAL.md`, and specs under `specs/`.

