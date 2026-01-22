# CloudTasker 🚀 - Distributed Job Scheduler

CloudTasker is a mini Airflow/Celery-like platform:
- Submit background jobs
- Schedule jobs
- Run distributed workers
- Track status, retries, logs
- View everything in a web UI

## Stack
- Backend: FastAPI
- Queue: Redis
- DB: Postgres
- Worker: Celery
- Frontend: Streamlit
- Infra: Docker Compose

## Run locally
```bash
docker compose up --build
```
