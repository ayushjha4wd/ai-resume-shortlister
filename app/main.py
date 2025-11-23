from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routers.resume import router as resume_router
from app.models.database import Base, engine

app = FastAPI(
    title="AI Resume Shortlister API",
    description="FastAPI backend to rank resumes against job description using embeddings.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
def startup_event():
    Base.metadata.create_all(bind=engine)

@app.get("/")
def root():
    return {"status": "running", "message": "AI Resume Shortlister FastAPI"}

app.include_router(resume_router)
