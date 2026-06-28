# Project Specification

## Project Name

Local AI Resume Intelligence System

---

## Goal

Convert unstructured resumes into structured datasets completely offline using local AI.

---

## Inputs

- PDF Resume
- DOCX Resume

---

## Outputs

Structured JSON

Example

{
    "name":"",
    "email":"",
    "skills":[],
    "education":[],
    "experience":[]
}

---

## Architecture

Upload Resume

↓

Extract Text

↓

Normalize Text

↓

Local Small Language Model

↓

Generate JSON

↓

SQLite Storage

↓

Dashboard

---

## AI Model

Model:
Qwen2.5-3B-Instruct GGUF

Inference:
llama.cpp

---

## Database

SQLite

Table

Resumes

Columns

- id
- name
- email
- phone
- skills
- education
- experience
- json_data

---

## Performance Goals

• CPU Only

• Less than 4GB RAM

• Offline Processing

• Response Time <15 seconds per resume

---

## Future Scope

- OCR for scanned resumes
- Semantic Search
- Resume Ranking
- Skill Matching