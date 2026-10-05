# AI Resume Shortlister

An AI-assisted resume screening API that compares candidate resumes with job requirements using semantic embeddings and structured scoring.

## Features

- PDF and DOCX resume text extraction
- Semantic embeddings with Sentence Transformers
- Semantic similarity + rule-based scoring
- FastAPI REST API with interactive documentation

## Pipeline

```text
Resume PDF / DOCX
       |
       v
Text Extraction
       |
       v
Resume Normalization
       |
       v
Sentence Transformer Embeddings
       |
       +------------------+
       |                  |
       v                  v
Semantic Score     Rule-based Score
       |                  |
       +--------+---------+
                v
        Final Candidate Score
                |
                v
            FastAPI API
```

## Tech Stack

- Python
- FastAPI
- Uvicorn
- SQLAlchemy
- Sentence Transformers
- PyPDF
- python-docx

## Getting Started

```bash
git clone https://github.com/ayushjha4wd/ai-resume-shortlister.git
cd ai-resume-shortlister
python -m venv .venv
```

Windows:

```bash
.venv\\Scripts\\activate
```

Linux/macOS:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Start the API:

```bash
uvicorn main:app --reload
```

Then open `http://127.0.0.1:8000/docs` for Swagger/OpenAPI documentation.

## Why Semantic Matching?

Keyword-only screening can miss relevant candidates when a resume and job description use different terminology. Embedding-based similarity helps capture relationships between related skills and descriptions instead of relying only on exact keyword matches.

## Future Improvements

- PostgreSQL-backed candidate storage
- LLM-based skill extraction
- Explainable candidate scoring
- Recruiter dashboard
- Celery background processing
- Docker deployment
- Automated tests and CI/CD

## Author

**Ayush Kumar** — Backend & AI Engineer

[GitHub](https://github.com/ayushjha4wd) · [LinkedIn](https://www.linkedin.com/in/ayush-kumar-9b48ba24b/)
