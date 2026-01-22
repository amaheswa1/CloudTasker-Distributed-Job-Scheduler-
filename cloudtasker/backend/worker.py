from celery import Celery
from time import sleep
from database import SessionLocal
from models import Job

celery = Celery(__name__, broker="redis://redis:6379/0")

@celery.task(bind=True, autoretry_for=(Exception,), retry_kwargs={'max_retries': 3, 'countdown': 5})
def run_job(self, job_id: int):
    db = SessionLocal()
    job = db.query(Job).get(job_id)
    job.status = "RUNNING"
    db.commit()

    for i in range(5):
        sleep(1)

    job.status = "SUCCESS"
    job.log = "Job finished successfully"
    db.commit()
