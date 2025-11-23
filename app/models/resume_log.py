from sqlalchemy import Column, Integer, String, Float, Text
from app.models.database import Base, SessionLocal


class ResumeLog(Base):
    __tablename__ = "resume_logs"

    id = Column(Integer, primary_key=True)
    file_name = Column(String)
    score = Column(Float)
    similarity = Column(Float)
    skill_match = Column(Float)
    explanation = Column(Text)
    job_description = Column(Text)


def insert_log(file_name, score, similarity, skill_match, explanation, job_description):
    db = SessionLocal()
    log = ResumeLog(
        file_name=file_name,
        score=score,
        similarity=similarity,
        skill_match=skill_match,
        explanation=explanation,
        job_description=job_description,
    )
    db.add(log)
    db.commit()
    db.close()
