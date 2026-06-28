import json
import re

MODEL = "qwen2.5:3b"


# =========================
# SAFE FALLBACK STRUCTURE
# =========================
def fallback_data():
    return {
        "profile": {
            "name": "",
            "email": "",
            "phone": "",
            "location": "",
            "career_level": ""
        },
        "skills": {
            "technical": [],
            "soft": []
        },
        "education": [],
        "experience": [],
        "projects": [],
        "certifications": [],
        "summary": "",
        "recommended_roles": []
    }


# =========================
# CLEAN LLM OUTPUT
# =========================
def clean_output(text):
    text = text.strip()

    # remove markdown
    text = text.replace("```json", "").replace("```", "")

    # extract JSON block safely
    match = re.search(r"\{.*\}", text, re.DOTALL)
    if match:
        return match.group(0)

    return text


def chat_with_ollama(prompt):
    try:
        import ollama
    except ModuleNotFoundError as exc:
        raise RuntimeError(
            "The 'ollama' Python package is not installed. "
            "Install dependencies with: python -m pip install -r requirements.txt"
        ) from exc

    return ollama.chat(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}]
    )


# =========================
# MAIN FUNCTION
# =========================
def parse_resume(text):

    prompt = f"""
You are an expert AI Resume Intelligence System.

STRICT RULES:
- Output ONLY valid JSON
- No explanation
- No markdown
- No extra text
- If unknown, use "" or []

Extract:

- name, email, phone, location
- career_level (Intern, Fresher, Junior, Mid, Senior)
- technical skills
- soft skills (communication, teamwork, leadership, etc.)
- education, experience, projects
- certifications
- summary
- recommended_roles

Return EXACT JSON format:

{{
  "profile": {{
    "name": "",
    "email": "",
    "phone": "",
    "location": "",
    "career_level": ""
  }},
  "skills": {{
    "technical": [],
    "soft": []
  }},
  "education": [],
  "experience": [],
  "projects": [],
  "certifications": [],
  "summary": "",
  "recommended_roles": []
}}

Resume:
{text}
"""

    try:
        response = chat_with_ollama(prompt)

        raw_output = response["message"]["content"].strip()

        cleaned = clean_output(raw_output)

        try:
            parsed = json.loads(cleaned)
        except json.JSONDecodeError:
            return {
                "error": "Invalid JSON from model",
                "raw_output": raw_output,
                "cleaned_output": cleaned,
                "data": fallback_data()
            }

        # =========================
        # SAFE NORMALIZATION
        # =========================

        parsed["profile"] = parsed.get("profile") or {}
        parsed["skills"] = parsed.get("skills") or {}

        parsed["profile"].setdefault("name", "")
        parsed["profile"].setdefault("email", "")
        parsed["profile"].setdefault("phone", "")
        parsed["profile"].setdefault("location", "")
        parsed["profile"].setdefault("career_level", "")

        parsed["skills"].setdefault("technical", [])
        parsed["skills"].setdefault("soft", [])

        parsed.setdefault("education", [])
        parsed.setdefault("experience", [])
        parsed.setdefault("projects", [])
        parsed.setdefault("certifications", [])
        parsed.setdefault("summary", "")
        parsed.setdefault("recommended_roles", [])

        return parsed


    except Exception as e:
        return {
            "error": str(e),
            "data": fallback_data()
        }


# =========================
# TEST BLOCK
# =========================
if __name__ == "__main__":

    sample_resume = """

John Doe

Email: john@gmail.com

Phone: 9876543210

Location:
Hyderabad

Skills:
Python, React, Node.js, SQL, Docker

Education:
B.Tech Computer Science
ABC University
2024

Experience:
Software Engineer
ABC Technologies
2 years

Projects:
AI Resume Parser
Technologies: Python, Streamlit, Ollama

Certification:
AWS Cloud Practitioner
"""

    output = parse_resume(sample_resume)

    print(json.dumps(output, indent=4))
