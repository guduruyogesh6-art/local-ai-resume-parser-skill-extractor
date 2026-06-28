def calculate_ats_score(text, data, match_score=0):

    score = 0

    breakdown = {}
    feedback = []
    explanation = []

    resume_text = str(text).lower()



    # =========================
    # Profile Completeness (15)
    # =========================

    profile = data.get("profile", {})

    profile_fields = ["name", "email", "phone"]

    completed = sum(
        1 for field in profile_fields
        if profile.get(field)
    )

    profile_score = completed * 5

    score += profile_score
    breakdown["Profile"] = profile_score

    if profile_score == 15:
        explanation.append("✅ Contact information is complete")
    else:
        feedback.append("Add missing profile details")



    # =========================
    # Skills Analysis (30)
    # =========================

    skills = data.get("skills", {})

    technical = skills.get("technical", [])

    skill_count = len(technical)

    if skill_count >= 12:
        skill_score = 30
    elif skill_count >= 8:
        skill_score = 25
    elif skill_count >= 5:
        skill_score = 20
    elif skill_count >= 3:
        skill_score = 15
    else:
        skill_score = 5

    score += skill_score
    breakdown["Skills"] = skill_score

    if skill_score >= 20:
        explanation.append(f"✅ Strong technical skills detected ({skill_count})")
    else:
        feedback.append("Increase technical skills relevant to your role")



    # =========================
    # Experience (20)
    # =========================

    experience = data.get("experience", [])

    exp_score = 0

    for exp in experience:

        if exp.get("company"):
            exp_score += 4

        if exp.get("role"):
            exp_score += 4

        if exp.get("description"):
            exp_score += 6

    exp_score = min(exp_score, 20)

    score += exp_score
    breakdown["Experience"] = exp_score

    if exp_score >= 15:
        explanation.append("✅ Experience section is ATS friendly")
    elif exp_score > 0:
        feedback.append("Add achievements and measurable results")
    else:
        feedback.append("Add internship/work experience")



    # =========================
    # Projects (15)
    # =========================

    projects = data.get("projects", [])

    project_score = 0

    for project in projects:

        if project.get("name"):
            project_score += 3

        if project.get("technologies"):
            project_score += 4

        if project.get("description"):
            project_score += 5

    project_score = min(project_score, 15)

    score += project_score
    breakdown["Projects"] = project_score

    if project_score >= 10:
        explanation.append("✅ Projects contain useful ATS keywords")
    else:
        feedback.append("Add projects with tools, technologies and results")



    # =========================
    # Certifications (10)
    # =========================

    certifications = data.get("certifications", [])

    if len(certifications) >= 3:
        cert_score = 10
    elif len(certifications) >= 1:
        cert_score = 5
    else:
        cert_score = 0

    score += cert_score
    breakdown["Certifications"] = cert_score

    if cert_score == 0:
        feedback.append("Add certifications to improve credibility")



    # =========================
    # ATS Keywords (5)
    # =========================

    keywords = [
        "python", "java", "sql", "machine learning",
        "api", "cloud", "docker", "git",
        "database", "framework"
    ]

    matched_keywords = [
        k for k in keywords
        if k in resume_text
    ]

    keyword_score = min(len(matched_keywords), 5)

    score += keyword_score
    breakdown["Keywords"] = keyword_score

    if matched_keywords:
        explanation.append(
            f"✅ ATS keywords found: {', '.join(matched_keywords)}"
        )
    else:
        feedback.append("Add more job-related keywords")



    # =========================
    # Resume Structure (5)
    # =========================

    sections = ["skills", "experience", "education", "projects", "summary"]

    found_sections = sum(
        1 for s in sections
        if s in resume_text
    )

    structure_score = found_sections

    score += structure_score
    breakdown["Structure"] = structure_score

    if structure_score < 4:
        feedback.append("Use standard resume sections")



    # =========================
    # Action Words (Bonus 5)
    # =========================

    action_words = [
        "developed", "created", "built",
        "implemented", "designed",
        "managed", "optimized"
    ]

    actions_found = sum(
        1 for word in action_words
        if word in resume_text
    )

    if actions_found >= 3:
        action_score = 5
        explanation.append("✅ Good use of action words")
    else:
        action_score = 0
        feedback.append("Use stronger action verbs like developed, built, implemented")

    score += action_score
    breakdown["Action Verbs"] = action_score



    # =========================
    # JOB MATCH INTEGRATION (NEW ⭐)
    # =========================

    match_score = float(match_score)

    # weighted impact on ATS score
    job_bonus = (match_score / 100) * 15

    score += job_bonus

    breakdown["Job Match"] = round(job_bonus, 2)

    if match_score >= 70:
        explanation.append(f"🎯 Strong job match detected ({match_score}%)")
    elif match_score >= 40:
        feedback.append("Improve alignment with job description")
    else:
        feedback.append("Resume does not match job requirements well")



    # =========================
    # FINAL RESULT
    # =========================

    return {
        "score": min(round(score), 100),
        "breakdown": breakdown,
        "explanation": explanation,
        "feedback": feedback
    }