from fastapi import FastAPI, UploadFile, File

from parser import extract_text
from llm import parse_resume
from modules.scorer import calculate_ats_score


app = FastAPI(
    title="TalentLens AI",
    description="Offline AI Resume Intelligence System - ATS + Skill Analyzer",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "status": "TalentLens API running"
    }


@app.post(
    "/analyze",
    tags=["Resume Analysis"],
    summary="Analyze Resume",
    description="Upload a PDF/DOCX resume to get ATS score, skill analysis, and AI feedback."
)
async def analyze(
    file: UploadFile = File(..., description="Upload your resume file (PDF or DOCX)")
):

    # Read file
    file_bytes = await file.read()

    # Extract text
    text = extract_text(file_bytes)

    # AI parsing
    result = parse_resume(text)

    # ATS scoring
    ats = calculate_ats_score(text, result)

    return {
        "filename": file.filename,
        "ats_score": ats["score"],
        "breakdown": ats["breakdown"],
        "feedback": ats["feedback"],
        "explanation": ats["explanation"]
    }