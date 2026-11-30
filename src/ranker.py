"""Ranker: skill matching + TF-IDF cosine similarity."""

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from src.preprocess import preprocess
from src.skills import extract_skills

W_SKILLS = 0.7
W_TEXT = 0.3
LOW_QUALITY = 0.7  # placeholder threshold, tune it once you see your quality numbers


def rank_resumes(job_description: str, resumes: list[dict]) -> list[dict]:
    """Score each resume against the job description, sorted best first."""
    jd_clean = preprocess(job_description)
    if not jd_clean:
        raise ValueError("The job description has no usable text.")
    jd_skills = extract_skills(job_description)

    resume_clean = [preprocess(r["text"]) for r in resumes]

    # Fit on JD + resumes together so they share one vocabulary
    vectorizer = TfidfVectorizer(ngram_range=(1, 2))
    matrix = vectorizer.fit_transform([jd_clean] + resume_clean)
    text_scores = cosine_similarity(matrix[0:1], matrix[1:])[0]

    rows = []
    for resume, text_score in zip(resumes, text_scores):
        found = extract_skills(resume["text"])
        matched = sorted(jd_skills & found)
        missing = sorted(jd_skills - found)
        skill_score = len(matched) / len(jd_skills) if jd_skills else 0.0
        final = W_SKILLS * skill_score + W_TEXT * float(text_score)

        warning = ""
        if resume["is_scanned"]:
            warning = "Little or no text found (scanned PDF?)"
        elif resume["quality"] < LOW_QUALITY:
            warning = "Text looks garbled (poor OCR), score may be unreliable"

        rows.append({
            "filename": resume["filename"],
            "score": round(final * 100, 1),
            "skill_score": round(skill_score * 100, 1),
            "text_score": round(float(text_score) * 100, 1),
            "matched": matched,
            "missing": missing,
            "quality": resume["quality"],
            "warning": warning,
        })
    return sorted(rows, key=lambda r: r["score"], reverse=True)
