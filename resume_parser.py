import json

MODEL = "qwen2.5:3b"


# -----------------------------
# SAFE JSON EXTRACTION (ROBUST)
# -----------------------------
def clean_json(text: str):
    """
    Extract safest possible JSON from LLM output
    """
    text = text.strip()

    # remove markdown
    text = text.replace("```json", "").replace("```", "").strip()

    # find first JSON block using brace tracking (safer than regex)
    start = text.find("{")
    end = text.rfind("}")

    if start != -1 and end != -1 and end > start:
        return text[start:end + 1]

    return text


# -----------------------------
# FALLBACK STRUCTURE
# -----------------------------
def get_fallback():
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


# -----------------------------
# TYPE NORMALIZER (IMPORTANT FIX)
# -----------------------------
def ensure_list(value):
    if value is None:
        return []
    if isinstance(value, list):
        return value
    if isinstance(value, str):
        return [value]
    return []


def ensure_dict(value):
    if isinstance(value, dict):
        return value
    return {}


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


# -----------------------------
# MAIN PARSER
# -----------------------------
def parse_resume(text):

    prompt = f"""
You are an expert AI Resume Parser.

STRICT RULES:
- Output ONLY valid JSON
- No markdown
- No explanation
- No extra text
- If unknown, use "" or []

Extract resume data accurately.

Return ONLY this JSON format:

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

        cleaned = clean_json(raw_output)

        try:
            parsed = json.loads(cleaned)
        except json.JSONDecodeError:
            return {
                "error": "Invalid JSON returned by model",
                "raw_output": raw_output,
                "fixed_attempt": cleaned,
                "data": get_fallback()
            }

        # -----------------------------
        # SAFE STRUCTURE NORMALIZATION
        # -----------------------------
        parsed = ensure_dict(parsed)

        parsed["profile"] = ensure_dict(parsed.get("profile"))
        parsed["skills"] = ensure_dict(parsed.get("skills"))

        parsed["profile"]["name"] = parsed["profile"].get("name", "")
        parsed["profile"]["email"] = parsed["profile"].get("email", "")
        parsed["profile"]["phone"] = parsed["profile"].get("phone", "")
        parsed["profile"]["location"] = parsed["profile"].get("location", "")
        parsed["profile"]["career_level"] = parsed["profile"].get("career_level", "")

        parsed["skills"]["technical"] = ensure_list(parsed["skills"].get("technical"))
        parsed["skills"]["soft"] = ensure_list(parsed["skills"].get("soft"))

        parsed["education"] = ensure_list(parsed.get("education"))
        parsed["experience"] = ensure_list(parsed.get("experience"))
        parsed["projects"] = ensure_list(parsed.get("projects"))
        parsed["certifications"] = ensure_list(parsed.get("certifications"))
        parsed["recommended_roles"] = ensure_list(parsed.get("recommended_roles"))

        parsed["summary"] = parsed.get("summary", "")

        return parsed


    except Exception as e:
        return {
            "error": str(e),
            "data": get_fallback()
        }
