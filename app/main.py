from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routers.resume import router as resume_router
from app.models.database import engine, Base

app = FastAPI(
    title="AI Resume Shortlister API",
    description="FastAPI backend for AI-based resume shortlisting.",
    version="1.0.0",
)

# CORS (allow all – tighten for prod if you want)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
def on_startup():
    # Create tables
    Base.metadata.create_all(bind=engine)


@app.get("/")
def root():
    return {"message": "AI Resume Shortlister API is running"}


# Routers
app.include_router(resume_router)
