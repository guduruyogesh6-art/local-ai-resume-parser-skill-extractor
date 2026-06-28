import json

import streamlit as st

from llm import parse_resume
from modules.matcher import calculate_match
from modules.scorer import calculate_ats_score
from resume_parser import parse_resume
from text_extractor import extract_text

st.set_page_config(
    page_title="TalentLens AI",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 TalentLens AI")
st.subheader("Offline AI Resume Intelligence System")


# =========================
# INPUT SECTION
# =========================

uploaded_file = st.file_uploader(
    "📂 Upload Resume",
    type=["pdf", "docx"]
)

job_description = st.text_area(
    "🎯 Paste Job Description",
    height=200,
    placeholder="Paste the target job description here..."
)


# =========================
# ANALYSIS
# =========================

if uploaded_file and job_description:

    with st.spinner("🧠 AI is analyzing resume..."):

        text = extract_text(uploaded_file)

        result = parse_resume(text)

        match_score = calculate_match(text, job_description)

    st.success("✅ Resume Analysis Complete")


    # =========================
    # ERROR HANDLING
    # =========================
    if isinstance(result, dict) and "error" in result:
        st.error(result["error"])
        st.json(result)

    else:

        profile = result.get("profile") or {}
        skills = result.get("skills") or {}

        # =========================
        # ATS SCORE
        # =========================

        ats_result = calculate_ats_score(text, result, match_score)

        if not isinstance(ats_result, dict):
            ats_result = {}

        ats_score = ats_result.get("score", 0)
        explanation = ats_result.get("explanation") or []
        breakdown = ats_result.get("breakdown") or {}
        feedback = ats_result.get("feedback") or []


        # =========================
        # SCORE DISPLAY
        # =========================

        st.header("📊 Resume Intelligence Score")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("ATS Score", f"{ats_score}/100")

        with col2:
            st.metric("Job Match", f"{match_score}%")

        with col3:
            if ats_score >= 85:
                st.success("🔥 ATS Optimized")
            elif ats_score >= 60:
                st.warning("⚠ Improve Resume")
            else:
                st.error("❌ Low ATS Score")

        # SAFE PROGRESS BAR
        progress_value = ats_score / 100 if ats_score else 0
        st.progress(min(max(progress_value, 0), 1))


        # =========================
        # ATS EXPLANATION
        # =========================

        st.header("🔍 ATS Explanation")

        if explanation:
            for item in explanation:
                st.write("✔ " + str(item))
        else:
            st.info("No explanation generated.")


        # =========================
        # BREAKDOWN
        # =========================

        st.header("📈 Score Breakdown")

        if breakdown:
            for key, value in breakdown.items():
                st.write(f"**{key}:** {value}")
        else:
            st.info("No breakdown available.")


        # =========================
        # FEEDBACK
        # =========================

        st.header("💡 AI Improvement Suggestions")

        if feedback:
            for item in feedback:
                st.warning(item)
        else:
            st.success("Resume is ATS optimized 🚀")


        # =========================
        # PROFILE
        # =========================

        st.header("👤 Candidate Profile")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("Name", profile.get("name", "Not Found"))

        with col2:
            st.metric("Email", profile.get("email", "Not Found"))

        with col3:
            st.metric("Career Level", profile.get("career_level", "Unknown"))


        # =========================
        # SKILLS
        # =========================

        st.header("🧠 Skills Intelligence")

        col1, col2 = st.columns(2)

        with col1:
            st.subheader("Technical Skills")

            technical_skills = skills.get("technical") or []
            if technical_skills:
                for skill in technical_skills:
                    st.success(skill)
            else:
                st.info("No technical skills found")


        with col2:
            st.subheader("Soft Skills")

            soft_skills = skills.get("soft") or []
            if soft_skills:
                for skill in soft_skills:
                    st.info(skill)
            else:
                st.info("No soft skills found")


        # =========================
        # SUMMARY
        # =========================

        st.header("📄 AI Career Summary")

        st.write(result.get("summary") or "No summary generated")


        # =========================
        # EXPERIENCE
        # =========================

        st.header("💼 Experience")

        if result.get("experience"):
            for exp in result.get("experience"):
                st.write(f"""
### {exp.get('role','')}

🏢 {exp.get('company','')}

⏳ {exp.get('duration','')}

{exp.get('description','')}
""")
        else:
            st.info("No experience found")


        # =========================
        # PROJECTS
        # =========================

        st.header("🚀 Projects")

        if result.get("projects"):
            for project in result.get("projects"):
                st.write(f"""
### {project.get('name','')}

🛠 Technologies:
{project.get('technologies','')}

{project.get('description','')}
""")
        else:
            st.info("No projects found")


        # =========================
        # EXPORT
        # =========================

        st.header("⬇ Export Report")

        final_report = {
            "resume_analysis": result,
            "job_match_score": match_score,
            "ats_report": ats_result
        }

        json_file = json.dumps(final_report, indent=4)

        st.download_button(
            "Download JSON Report",
            json_file,
            "TalentLens_resume_report.json",
            "application/json"
        )

elif uploaded_file and not job_description:
    st.info("Please paste a Job Description to calculate matching score.")
