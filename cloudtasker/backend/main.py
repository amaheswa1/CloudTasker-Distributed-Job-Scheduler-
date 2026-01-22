from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from database import SessionLocal, engine
from models import Base, Job
from schemas import JobCreate, JobOut
from worker import run_job

Base.metadata.create_all(bind=engine)

app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/jobs", response_model=JobOut)
def create_job(job: JobCreate, db: Session = Depends(get_db)):
    j = Job(name=job.name, status="QUEUED")
    db.add(j)
    db.commit()
    db.refresh(j)
    run_job.delay(j.id)
    return j

@app.get("/jobs", response_model=list[JobOut])
def list_jobs(db: Session = Depends(get_db)):
    return db.query(Job).all()
