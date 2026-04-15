from sqlalchemy import Column, String, Text, Integer, Boolean, DateTime, JSON
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime
import uuid

Base = declarative_base()

class Job(Base):
    __tablename__ = "jobs"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    external_id = Column(String(255), unique=True, nullable=False)
    title = Column(String(255), nullable=False)
    company = Column(String(255), nullable=False)
    description = Column(Text, nullable=False)
    location = Column(String(255), nullable=False)
    visa_sponsorship = Column(JSON, default={})
    employment_type = Column(String(50))
    c2c_available = Column(Boolean, default=False)
    salary_min = Column(Integer)
    salary_max = Column(Integer)
    posted_at = Column(DateTime, nullable=False)
    source_platform = Column(String(50))
    source_url = Column(String(500), nullable=False)
