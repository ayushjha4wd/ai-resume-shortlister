from typing import List, Dict
import numpy as np
import re
from sentence_transformers import SentenceTransformer

embed_model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

SKILL_KEYWORDS = {
    "python": ["python"],
    "sql": ["sql", "postgresql", "mysql"],
    "ml": ["machine learning", "scikit-learn", "ml"],
    "dl": ["deep learning", "tensorflow", "pytorch"],
    "api": ["fastapi", "django", "flask"]
}


def clean(text):
    return re.sub(r"\s+", " ", text).strip()


def get_embedding(text: str) -> np.ndarray:
    return embed_model.encode([text])[0]


def cosine_sim(a, b):
    denom = (np.linalg.norm(a) * np.linalg.norm(b)) or 1e-8
    return float(np.dot(a, b) / denom)


def skill_score(resume_text, jd_text):
    hits = total = 0
    resume_lower = resume_text.lower()
    jd_lower = jd_text.lower()

    for _, variations in SKILL_KEYWORDS.items():
        if any(v in jd_lower for v in variations):
            total += 1
            if any(v in resume_lower for v in variations):
                hits += 1

    return hits / total if total else 0


def score_resume(resume, jd):
    resume = clean(resume)
    jd = clean(jd)

    sim = cosine_sim(get_embedding(resume), get_embedding(jd))
    sk = skill_score(resume, jd)

    final = (0.7 * sim + 0.3 * sk) * 100

    explanation = []
    if sk > 0.7:
        explanation.append("Strong skill match.")
    elif sk > 0.3:
        explanation.append("Moderate skill match.")
    else:
        explanation.append("Weak skill alignment.")

    if sim > 0.7:
        explanation.append("High similarity to JD.")
    elif sim > 0.5:
        explanation.append("Moderate similarity.")
    else:
        explanation.append("Low similarity.")

    return {
        "score": round(final, 2),
        "similarity": round(sim, 3),
        "skill_match": round(sk, 3),
        "explanation": " ".join(explanation),
    }


def shortlist_resumes(resumes: List[str], jd_text: str, top_k: int):
    results = []
    for i, text in enumerate(resumes):
        s = score_resume(text, jd_text)
        s["resume_index"] = i
        results.append(s)

    results.sort(key=lambda x: x["score"], reverse=True)
    return results[:top_k]
