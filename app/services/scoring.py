from typing import List, Dict
import re

import numpy as np
from sentence_transformers import SentenceTransformer

# Load model once at startup
embed_model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

# Simple skill dictionary – extend as you like
SKILL_KEYWORDS = {
    "python": ["python"],
    "sql": ["sql", "postgresql", "mysql"],
    "ml": ["machine learning", "ml", "scikit-learn"],
    "dl": ["deep learning", "tensorflow", "pytorch"],
    "backend": ["fastapi", "django", "flask"],
}


def clean_text(text: str) -> str:
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def get_embedding(text: str) -> np.ndarray:
    # Model returns list of embeddings; take the first one
    return embed_model.encode([text])[0]


def cosine_sim(a: np.ndarray, b: np.ndarray) -> float:
    denom = (np.linalg.norm(a) * np.linalg.norm(b)) or 1e-8
    return float(np.dot(a, b) / denom)


def skill_score(resume_text: str, jd_text: str) -> float:
    resume_lower = resume_text.lower()
    jd_lower = jd_text.lower()
    hits = 0
    total = 0

    for _, variants in SKILL_KEYWORDS.items():
        # Only count skills actually requested in JD
        if any(v in jd_lower for v in variants):
            total += 1
            if any(v in resume_lower for v in variants):
                hits += 1

    return (hits / total) if total > 0 else 0.0


def score_resume(resume_text: str, jd_text: str) -> Dict:
    resume_text = clean_text(resume_text)
    jd_text = clean_text(jd_text)

    jd_emb = get_embedding(jd_text)
    res_emb = get_embedding(resume_text)

    sim = cosine_sim(jd_emb, res_emb)   # 0–1
    sk = skill_score(resume_text, jd_text)  # 0–1

    # Weighted final score
    final_score = (0.7 * sim + 0.3 * sk) * 100

    explanation_parts = []

    if sk > 0.7:
        explanation_parts.append("Strong skill match with JD.")
    elif sk > 0.3:
        explanation_parts.append("Partial skill match with JD.")
    else:
        explanation_parts.append("Few required skills found.")

    if sim > 0.7:
        explanation_parts.append("High semantic similarity to JD.")
    elif sim > 0.5:
        explanation_parts.append("Moderate semantic similarity to JD.")
    else:
        explanation_parts.append("Low semantic similarity to JD.")

    return {
        "score": round(final_score, 2),
        "similarity": round(sim, 3),
        "skill_match": round(sk, 3),
        "explanation": " ".join(explanation_parts),
    }


def shortlist_resumes(resumes: List[str], jd_text: str, top_k: int = 5):
    results = []
    for i, text in enumerate(resumes):
        s = score_resume(text, jd_text)
        s["resume_index"] = i
        results.append(s)

    # Sort descending by final score
    results.sort(key=lambda x: x["score"], reverse=True)
    return results[:top_k]
