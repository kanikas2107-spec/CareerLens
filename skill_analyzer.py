import re

SKILLS = [
    "python", "java", "c++", "sql",
    "html", "css", "javascript",
    "machine learning", "deep learning",
    "artificial intelligence", "data science",
    "pandas", "numpy", "scikit-learn",
    "tensorflow", "pytorch",
    "fastapi", "flask", "django",
    "streamlit", "git", "github",
    "docker", "aws", "excel",
    "power bi", "tableau",
    "data analysis", "nlp",
    "rest api", "mongodb", "mysql"
]


def extract_skills(text):

    text = text.lower()
    found_skills = []

    for skill in SKILLS:

        pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"

        if re.search(pattern, text):
            found_skills.append(skill.title())

    return sorted(set(found_skills))


def analyze_skills(resume_text, job_description):

    resume_skills = set(extract_skills(resume_text))
    job_skills = set(extract_skills(job_description))

    matched = sorted(resume_skills & job_skills)
    missing = sorted(job_skills - resume_skills)

    return {
        "resume_skills": sorted(resume_skills),
        "required_skills": sorted(job_skills),
        "matched_skills": matched,
        "missing_skills": missing
    }