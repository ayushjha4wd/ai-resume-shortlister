from typing import List

from fastapi import APIRouter, UploadFile, File, Form, HTTPException

from app.services.scoring import shortlist_resumes
from app.services.parsing import extract_text_from_file
from app.models.resume_log import insert_log

router = APIRouter(prefix="/resume", tags=["resume"])


@router.post("/shortlist")
async def shortlist_endpoint(
    jd_text: str = Form(...),
    top_k: int = Form(5),
    resume_files: List[UploadFile] = File(...),
):
    """
    Shortlist resumes for a given job description.
    Accepts:
      - jd_text (str)
      - top_k (int)
      - resume_files (list of files)
    """
    if not jd_text:
        raise HTTPException(status_code=400, detail="Job description is required.")
    if not resume_files:
        raise HTTPException(status_code=400, detail="At least one resume file is required.")

    resumes_text = []
    filenames = []

    # Parse each uploaded file
    for f in resume_files:
        content = await f.read()
        text = extract_text_from_file(f.filename, content)
        resumes_text.append(text)
        filenames.append(f.filename)

    # Score and rank
    results = shortlist_resumes(resumes_text, jd_text, top_k)

    # Log each shortlisted resume
    for res in results:
        idx = res["resume_index"]
        insert_log(
            file_name=filenames[idx],
            score=res["score"],
            similarity=res["similarity"],
            skill_match=res["skill_match"],
            explanation=res["explanation"],
            job_description=jd_text,
        )

    # Attach filename in response
    for res in results:
        res["file_name"] = filenames[res["resume_index"]]

    return results
