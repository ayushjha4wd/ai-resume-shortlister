from typing import List
from fastapi import APIRouter, UploadFile, File, Form, HTTPException
from app.services.scoring import shortlist_resumes
from app.services.parsing import extract_text_from_file
from app.models.resume_log import insert_log

router = APIRouter(prefix="/resume", tags=["resume"])


@router.post("/shortlist")
async def shortlist_api(
    jd_text: str = Form(...),
    top_k: int = Form(5),
    resume_files: List[UploadFile] = File(...),
):
    if not jd_text:
        raise HTTPException(status_code=400, detail="Job description required.")
    if not resume_files:
        raise HTTPException(status_code=400, detail="No resumes uploaded.")

    resumes = []
    filenames = []

    for file in resume_files:
        content = await file.read()
        extracted = extract_text_from_file(file.filename, content)
        resumes.append(extracted)
        filenames.append(file.filename)

    results = shortlist_resumes(resumes, jd_text, top_k)

    for r in results:
        insert_log(
            file_name=filenames[r["resume_index"]],
            score=r["score"],
            similarity=r["similarity"],
            skill_match=r["skill_match"],
            explanation=r["explanation"],
            job_description=jd_text,
        )

    for r in results:
        r["file_name"] = filenames[r["resume_index"]]

    return results
