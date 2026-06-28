# User Manual

## Overview

TalentLens AI runs locally to parse resumes, extract skills, calculate an ATS score, compare a resume with a job description, and export a JSON report.

## Start the App

```powershell
streamlit run app.py
```

Open the URL shown by Streamlit in your browser.

## Analyze a Resume

1. Upload a PDF or DOCX resume.
2. Paste the target job description.
3. Wait for local extraction, LLM parsing, matching, and ATS scoring.
4. Review the profile, skills, summary, projects, experience, feedback, and score breakdown.
5. Download the JSON report.

## Run the API

```powershell
uvicorn api:app --reload
```

Use `POST /analyze` with a PDF or DOCX file to receive ATS scoring and feedback.

## Local Model

The default parser expects Ollama with the `qwen2.5:3b` model:

```powershell
ollama pull qwen2.5:3b
```

## Privacy

Resume files, extracted text, SQLite data, and model responses stay on your machine unless you explicitly publish, export, or upload them elsewhere.

