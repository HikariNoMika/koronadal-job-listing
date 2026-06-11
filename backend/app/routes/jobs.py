from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models.job import Job as JobModel
from app.schemas.jobs import Job, JobCreate

router = APIRouter()


@router.get("/")
def read_root():
    return {"message": "Backend is running!"}


def get_db():
    db = SessionLocal()
    try:
        yield db
        
    finally:
        db.close()

@router.get("/jobs", response_model=list[Job])
def get_jobs(db: Session = Depends(get_db)):
    return db.query(JobModel).all()
     
     

@router.post("/jobs", response_model=Job)
def create_job(job: JobCreate, db: Session = Depends(get_db)):
    db_job = JobModel(title=job.title)
    db.add(db_job)
    db.commit()
    db.refresh(db_job)
    return db_job


@router.put("/jobs/{job_id}", response_model=Job)
def update_job(job_id: int, job: JobCreate, db:Session = Depends(get_db)):
     db_job =db.query(JobModel).filter(JobModel.id == job_id).first()
     if not db_job:
        raise HTTPException(status_code=404, detail="Job not found")
     db_job.title = job.title
     db.commit()
     db.refresh(db_job)
     return db_job
 
@router.delete("/jobs/{job_id}")
def delete_job(job_id: int, db: Session = Depends(get_db)):
    db_job = db.query(JobModel).filter(JobModel.id == job_id).first()
    if not db_job:
        raise HTTPException(status_code=404, detail="Job not found")
    db.delete(db_job)
    db.commit()
    return {"message": "Job deleted successfully"}

    