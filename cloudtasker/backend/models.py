from sqlalchemy import Column, Integer, String, DateTime, Text
from datetime import datetime
from database import Base

class Job(Base):
    __tablename__ = "jobs"
    id = Column(Integer, primary_key=True)
    name = Column(String)
    status = Column(String, default="PENDING")
    created_at = Column(DateTime, default=datetime.utcnow)
    log = Column(Text, default="")
