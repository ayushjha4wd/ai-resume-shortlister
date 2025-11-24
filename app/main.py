from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

from app.routers.resume import router as resume_router
from app.models.database import Base, engine


app = FastAPI(
    title="AI Resume Shortlister",
    description="AI-based resume shortlisting using sentence-transformers.",
    version="1.0.0",
)

# CORS – keep open for now (HF Space + local dev)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
def startup_event():
    # Create DB tables if not present
    Base.metadata.create_all(bind=engine)


# API routes
app.include_router(resume_router)

# Static frontend
app.mount("/static", StaticFiles(directory="app/static"), name="static")


@app.get("/")
async def serve_index():
    """Serve the frontend UI."""
    return FileResponse("app/static/index.html")
