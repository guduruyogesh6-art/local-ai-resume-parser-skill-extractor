# Resume Intelligence Specification

## Goal

TalentLens AI extracts structured resume data locally, evaluates ATS readiness, compares against a job description, and exports a JSON report.

## Functional Requirements

- Accept PDF and DOCX resumes.
- Extract readable text locally.
- Parse profile, skills, education, experience, projects, certifications, summary, and recommended roles.
- Calculate ATS score and feedback.
- Calculate job-description match score.
- Export JSON output.

## Non-Functional Requirements

- No cloud LLM API is required.
- Generated reports, uploaded resumes, SQLite databases, and model artifacts are ignored by git.
- CI must run formatting, linting, type checking, tests, coverage, dependency audit, secret scanning, and static security analysis.

