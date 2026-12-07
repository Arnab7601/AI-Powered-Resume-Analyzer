import re
from collections import Counter

SKILL_BANK = [
    "python", "java", "javascript", "typescript", "c++", "c#", "html", "css",
    "react", "angular", "vue", "node.js", "express", "fastapi", "django", "flask",
    "sql", "mysql", "postgresql", "mongodb", "firebase", "rest api", "api",
    "machine learning", "deep learning", "nlp", "natural language processing",
    "scikit-learn", "tensorflow", "pytorch", "pandas", "numpy", "excel",
    "power bi", "tableau", "data visualization", "statistics",
    "aws", "azure", "gcp", "docker", "kubernetes", "linux", "git", "github",
    "ci/cd", "jenkins", "terraform", "networking", "cybersecurity",
    "penetration testing", "wireshark", "siem", "communication", "teamwork",
    "project management", "problem solving", "agile"
]

def normalize(text: str) -> str:
    return re.sub(r"\s+", " ", text.lower()).strip()

def extract_skills(text: str) -> list[str]:
    normalized = normalize(text)
    found = []
    for skill in SKILL_BANK:
        pattern = r"(?<![a-z0-9])" + re.escape(skill.lower()) + r"(?![a-z0-9])"
        if re.search(pattern, normalized):
            found.append(skill)
    return sorted(set(found))

def extract_qualifications(text: str) -> list[str]:
    patterns = [
        r"\b(B\.?\s?Tech|B\.?\s?E\.?|M\.?\s?Tech|M\.?\s?E\.?|BCA|MCA|BSc|MSc|MBA|PhD)\b",
        r"\b(Bachelor(?:'s)?|Master(?:'s)?|Diploma)\b"
    ]
    matches = []
    for pattern in patterns:
        matches.extend(re.findall(pattern, text, flags=re.IGNORECASE))
    return sorted(set(str(x).strip() for x in matches), key=str.lower)

def similarity_score(resume_text: str, job_text: str) -> float:
    if not job_text.strip():
        return 0.0
    try:
        from sklearn.feature_extraction.text import TfidfVectorizer
        from sklearn.metrics.pairwise import cosine_similarity
        matrix = TfidfVectorizer(stop_words="english").fit_transform([resume_text, job_text])
        return float(cosine_similarity(matrix[0:1], matrix[1:2])[0][0] * 100)
    except Exception:
        resume_words = set(re.findall(r"[a-zA-Z+#.]+", normalize(resume_text)))
        job_words = set(re.findall(r"[a-zA-Z+#.]+", normalize(job_text)))
        return 100 * len(resume_words & job_words) / max(1, len(job_words))

def analyze_resume(text: str, job_description: str, jobs: list[dict]) -> dict:
    skills = extract_skills(text)
    qualifications = extract_qualifications(text)
    recommendations = []
    for job in jobs:
        required = set(job["skills"])
        present = required.intersection(skills)
        missing = sorted(required - present)
        coverage = len(present) / max(1, len(required)) * 100
        similarity = similarity_score(text, job["description"] + " " + " ".join(job["skills"]))
        score = round(coverage * 0.75 + similarity * 0.25, 1)
        recommendations.append({
            "title": job["title"],
            "score": score,
            "matched_skills": sorted(present),
            "missing_skills": missing[:10]
        })
    recommendations.sort(key=lambda item: item["score"], reverse=True)

    if job_description.strip():
        target_skills = extract_skills(job_description)
        matched = sorted(set(skills).intersection(target_skills))
        missing = sorted(set(target_skills) - set(skills))
        semantic = similarity_score(text, job_description)
        coverage = len(matched) / max(1, len(target_skills)) * 100
        ats_score = round(coverage * 0.7 + semantic * 0.3, 1)
    else:
        matched, missing = [], []
        ats_score = None

    return {
        "skills": skills,
        "qualifications": qualifications,
        "ats_score": ats_score,
        "matched_skills": matched,
        "missing_skills": missing,
        "recommendations": recommendations[:5],
        "word_count": len(text.split())
    }
