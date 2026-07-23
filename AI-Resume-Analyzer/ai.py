def analyze_resume(resume_text, role):

    skills_list = [
        "Python", "Java", "C++", "HTML", "CSS", "JavaScript",
        "React", "SQL", "Flask", "Git", "Machine Learning",
        "AI", "Data Science"
    ]

    found_skills = []

    for skill in skills_list:
        if skill.lower() in resume_text.lower():
            found_skills.append(skill)

    required = {
        "Software Engineer": ["Python", "Git", "SQL", "Flask"],
        "Frontend Developer": ["HTML", "CSS", "JavaScript", "React"],
        "Backend Developer": ["Python", "Flask", "SQL", "Git"],
        "Data Scientist": ["Python", "Machine Learning", "AI", "SQL"]
    }

    missing = []

    if role in required:
        for skill in required[role]:
            if skill not in found_skills:
                missing.append(skill)

    score = min(100, len(found_skills) * 10 + 30)

    summary = f"This resume is for a candidate applying for {role}. The resume contains {len(found_skills)} technical skills."

    result = f"""
Summary:
{summary}

Skills:
{", ".join(found_skills)}

Missing Skills:
{", ".join(missing)}

Resume Score:
{score}/100

ATS Score:
80/100
"""

    return result