from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from datetime import datetime, timedelta
import logging
from typing import List

from schemas import JobResponse
from filters import JobFilters, JobRanking, process_jobs

logger = logging.getLogger(__name__)

# Create FastAPI app
app = FastAPI(
    title="Job Search API",
    description="Filter H-1B, C2C jobs in the US",
    version="1.0.0"
)

# CORS - Allow frontend to access backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://localhost:5173",
        "http://127.0.0.1:3000",
        "*"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mock data for demo
MOCK_JOBS = [
    {
        "id": "1",
        "title": "Senior Python Backend Engineer",
        "company": "TechCorp Inc",
        "location": "San Francisco, CA",
        "posted_at": datetime.utcnow() - timedelta(hours=1),
        "salary_min": 180000,
        "salary_max": 240000,
        "visa_sponsorship": {"h1b": True, "l1b": False, "gc": False},
        "c2c_available": True,
        "source_url": "https://example.com/job1",
        "source_platform": "indeed",
        "employment_type": "full-time",
        "description": "We sponsor H-1B visas for qualified candidates. Also accepting C2C contracts.",
    },
    {
        "id": "2",
        "title": "Full Stack Engineer (Remote)",
        "company": "StartupXYZ",
        "location": "Remote, US",
        "posted_at": datetime.utcnow() - timedelta(hours=2),
        "salary_min": 150000,
        "salary_max": 200000,
        "visa_sponsorship": {"h1b": True, "l1b": True, "gc": False},
        "c2c_available": True,
        "source_url": "https://example.com/job2",
        "source_platform": "linkedin",
        "employment_type": "full-time",
        "description": "H-1B visa sponsorship available. Flexible contract and full-time options.",
    },
    {
        "id": "3",
        "title": "DevOps Engineer",
        "company": "CloudServices Ltd",
        "location": "Seattle, WA",
        "posted_at": datetime.utcnow() - timedelta(hours=4),
        "salary_min": 140000,
        "salary_max": 190000,
        "visa_sponsorship": {"h1b": True, "l1b": False, "gc": True},
        "c2c_available": False,
        "source_url": "https://example.com/job3",
        "source_platform": "custom",
        "employment_type": "full-time",
        "description": "H-1B sponsorship available for this position.",
    },
    {
        "id": "4",
        "title": "React Developer (Contract)",
        "company": "WebAgency Co",
        "location": "New York, NY",
        "posted_at": datetime.utcnow() - timedelta(hours=5),
        "salary_min": 130000,
        "salary_max": 170000,
        "visa_sponsorship": {"h1b": True, "l1b": False, "gc": False},
        "c2c_available": True,
        "source_url": "https://example.com/job4",
        "source_platform": "indeed",
        "employment_type": "contract",
        "description": "Looking for experienced React developers. H-1B visa sponsorship and C2C rates available.",
    },
    {
        "id": "5",
        "title": "Data Engineer",
        "company": "DataCorp",
        "location": "Austin, TX",
        "posted_at": datetime.utcnow() - timedelta(hours=3),
        "salary_min": 160000,
        "salary_max": 220000,
        "visa_sponsorship": {"h1b": True, "l1b": True, "gc": True},
        "c2c_available": True,
        "source_url": "https://example.com/job5",
        "source_platform": "linkedin",
        "employment_type": "full-time",
        "description": "We support all visa types including H-1B. Open to C2C arrangements.",
    },
]

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "ok",
        "timestamp": datetime.utcnow().isoformat(),
        "service": "job-search-api"
    }

@app.get("/api/jobs", response_model=List[JobResponse])
async def list_jobs(
    limit: int = Query(20, ge=1, le=100),
    offset: int = Query(0, ge=0),
    requires_h1b: bool = Query(False),
    requires_c2c: bool = Query(False),
    sort_by: str = Query("relevance", regex="^(relevance|date|salary)$"),
) -> List[JobResponse]:
    """Get filtered and ranked job listings"""
    
    try:
        filtered, total = process_jobs(
            MOCK_JOBS,
            require_h1b=requires_h1b,
            require_c2c=requires_c2c,
            sort_by=sort_by,
            limit=limit + offset
        )
        
        results = filtered[offset:offset + limit]
        return results
        
    except Exception as e:
        logger.error(f"Error fetching jobs: {e}")
        raise HTTPException(status_code=500, detail="Error fetching jobs")

@app.get("/api/jobs/count")
async def job_count() -> dict:
    """Get count of fresh jobs"""
    cutoff = datetime.utcnow() - timedelta(hours=24)
    fresh_jobs = [j for j in MOCK_JOBS if j['posted_at'] >= cutoff]
    
    return {
        "fresh_jobs": len(fresh_jobs),
        "total_jobs": len(MOCK_JOBS),
        "last_updated": datetime.utcnow()
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)
