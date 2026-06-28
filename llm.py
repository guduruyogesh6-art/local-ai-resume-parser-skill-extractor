import json
import ollama

MODEL = "qwen2.5:3b"


def parse_resume(text):
    prompt = f"""
You are a Resume Parser.

Extract the information below from the resume.

Return ONLY valid JSON.

Format:

{{
  "name": "",
  "email": "",
  "phone": "",
  "skills": [],
  "education": [],
  "experience": [],
  "projects": [],
  "certifications": []
}}

Resume:

{text}
"""

    try:
        response = ollama.chat(
            model=MODEL,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        result = response["message"]["content"].strip()

        # Remove markdown code fences if present
        if result.startswith("```"):
            result = result.replace("```json", "").replace("```", "").strip()

        return json.loads(result)

    except json.JSONDecodeError:
        return {
            "error": "Model returned invalid JSON",
            "raw_output": result
        }

    except Exception as e:
        return {
            "error": str(e)
        }


if __name__ == "__main__":

    sample_resume = """
John Doe

Email: john@gmail.com

Phone: 9876543210

Skills:
Python
React
Node.js
SQL

Education:
B.Tech Computer Science

Experience:
Software Engineer at ABC Technologies

Projects:
AI Resume Parser

Certification:
AWS Cloud Practitioner
"""

    output = parse_resume(sample_resume)

    print(json.dumps(output, indent=4))