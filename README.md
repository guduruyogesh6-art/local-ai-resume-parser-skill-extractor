# Local AI Resume Intelligence System

## Overview
Local AI Resume Intelligence System is an offline-first, CPU-optimized application that extracts structured information from unstructured resumes (PDF/DOCX) using a locally running Small Language Model (SLM).

The application performs all processing locally without relying on cloud APIs, ensuring privacy, low latency, and complete offline functionality.

## Problem Statement
Recruiters spend significant time manually reviewing resumes. This application automates resume parsing and converts resumes into structured JSON for efficient searching and analysis.

## Features
- Upload PDF/DOCX resumes
- Local text extraction
- Local AI-based information extraction
- JSON generation
- SQLite storage
- Search parsed resumes
- Export structured data

## Tech Stack

Frontend
- Streamlit

Backend
- Python

AI
- llama.cpp
- Qwen2.5 GGUF (or Phi-3 Mini)

Database
- SQLite

Libraries
- PyMuPDF
- python-docx
- llama-cpp-python

## Workflow

Resume Upload
↓
Text Extraction
↓
Local LLM
↓
JSON Generation
↓
SQLite Storage
↓
Search & Export

## Offline Compliance

✔ No OpenAI API

✔ No Anthropic API

✔ CPU-only inference

✔ Local SQLite

✔ Fully Offline