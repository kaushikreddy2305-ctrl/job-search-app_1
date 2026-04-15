from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional, Dict, Any

class JobResponse(BaseModel):
    id: str
    title: str
    company: str
    description: str
    location: str
    posted_at: datetime
    salary_min: Optional[int] = None
    salary_max: Optional[int] = None
    visa_sponsorship: Dict[str, bool]
    c2c_available: bool
    relevance_score: float = Field(ge=0, le=100)
    source_url: str
    source_platform: str
    employment_type: Optional[str] = None
    
    class Config:
        from_attributes = True
