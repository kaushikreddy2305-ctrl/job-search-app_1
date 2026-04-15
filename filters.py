from datetime import datetime, timedelta
from typing import List, Dict, Any, Tuple
import re

class JobFilters:
    US_STATES = {
        'AL', 'AK', 'AZ', 'AR', 'CA', 'CO', 'CT', 'DE', 'FL', 'GA',
        'HI', 'ID', 'IL', 'IN', 'IA', 'KS', 'KY', 'LA', 'ME', 'MD',
        'MA', 'MI', 'MN', 'MS', 'MO', 'MT', 'NE', 'NV', 'NH', 'NJ',
        'NM', 'NY', 'NC', 'ND', 'OH', 'OK', 'OR', 'PA', 'RI', 'SC',
        'SD', 'TN', 'TX', 'UT', 'VT', 'VA', 'WA', 'WV', 'WI', 'WY', 'DC'
    }
    
    LOCATION_KEYWORDS = {
        'remote', 'distributed', 'anywhere', 'us-based', 'nationwide',
        'work from home', 'fully remote'
    }
    
    H1B_KEYWORDS = {
        'h-1b', 'h1b', 'visa sponsorship', 'visa support', 'visa needed',
        'visa required', 'sponsor h-1b', 'h1b visa'
    }
    
    C2C_KEYWORDS = {
        'c2c', 'corp to corp', 'corp-to-corp', 'corporation to corporation',
        'contract', '1099', 'independent contractor', 'freelance',
        'contract-to-hire'
    }
    
    @staticmethod
    def is_us_location(job: Dict[str, Any]) -> bool:
        location = job.get('location', '').lower().strip()
        if not location:
            return False
        
        if any(keyword in location for keyword in JobFilters.LOCATION_KEYWORDS):
            return True
        
        tokens = re.split(r'[,;]', location)
        for token in tokens:
            token = token.strip().upper()
            if token in JobFilters.US_STATES:
                return True
            if token.replace(' ', '') in ['UNITEDSTATES', 'USA', 'US']:
                return True
        
        return False
    
    @staticmethod
    def is_fresh(posted_at: datetime) -> bool:
        if posted_at.tzinfo is None:
            posted_at = posted_at.replace(tzinfo=None)
        
        now = datetime.utcnow()
        age = now - posted_at.replace(tzinfo=None)
        return age <= timedelta(hours=24)
    
    @staticmethod
    def has_h1b_support(job: Dict[str, Any]) -> bool:
        visa_sponsorship = job.get('visa_sponsorship', {})
        if isinstance(visa_sponsorship, dict):
            if visa_sponsorship.get('h1b', False):
                return True
        
        description = job.get('description', '').lower()
        full_text = description
        return any(keyword in full_text for keyword in JobFilters.H1B_KEYWORDS)
    
    @staticmethod
    def has_c2c_option(job: Dict[str, Any]) -> bool:
        if job.get('c2c_available', False):
            return True
        
        description = job.get('description', '').lower()
        return any(keyword in description for keyword in JobFilters.C2C_KEYWORDS)
    
    @staticmethod
    def apply_filters(
        jobs: List[Dict[str, Any]],
        require_h1b: bool = False,
        require_c2c: bool = False,
        require_us: bool = True,
    ) -> List[Dict[str, Any]]:
        filtered = []
        
        for job in jobs:
            if not JobFilters.is_fresh(job.get('posted_at')):
                continue
            
            if require_us and not JobFilters.is_us_location(job):
                continue
            
            if require_h1b and not JobFilters.has_h1b_support(job):
                continue
            
            if require_c2c and not JobFilters.has_c2c_option(job):
                continue
            
            filtered.append(job)
        
        return filtered


class JobRanking:
    @staticmethod
    def calculate_score(job: Dict[str, Any]) -> float:
        score = 50.0
        
        now = datetime.utcnow()
        posted_at = job.get('posted_at')
        if posted_at:
            if posted_at.tzinfo is None:
                posted_at = posted_at.replace(tzinfo=None)
            
            age_hours = (now - posted_at.replace(tzinfo=None)).total_seconds() / 3600
            freshness_bonus = max(0, 30 * (1 - (age_hours / 24)))
            score += freshness_bonus
        
        if job.get('salary_min') and job.get('salary_max'):
            score += 10
        
        visa_sponsorship = job.get('visa_sponsorship', {})
        if isinstance(visa_sponsorship, dict):
            visa_count = sum([
                visa_sponsorship.get('h1b', False),
                visa_sponsorship.get('l1b', False),
                visa_sponsorship.get('gc', False),
            ])
            score += min(visa_count * 5, 20)
        
        if JobFilters.has_h1b_support(job) and JobFilters.has_c2c_option(job):
            score += 10
        
        return min(score, 100)
    
    @staticmethod
    def rank_jobs(
        jobs: List[Dict[str, Any]],
        sort_by: str = 'relevance'
    ) -> List[Dict[str, Any]]:
        for job in jobs:
            job['relevance_score'] = JobRanking.calculate_score(job)
        
        if sort_by == 'relevance':
            return sorted(
                jobs,
                key=lambda x: (x['relevance_score'], x.get('posted_at', datetime.utcnow())),
                reverse=True
            )
        elif sort_by == 'date':
            return sorted(
                jobs,
                key=lambda x: x.get('posted_at', datetime.utcnow()),
                reverse=True
            )
        elif sort_by == 'salary':
            return sorted(
                jobs,
                key=lambda x: x.get('salary_max', 0),
                reverse=True
            )
        else:
            return jobs

def process_jobs(
    jobs: List[Dict[str, Any]],
    require_h1b: bool = False,
    require_c2c: bool = False,
    sort_by: str = 'relevance',
    limit: int = 20
) -> Tuple[List[Dict[str, Any]], int]:
    filtered = JobFilters.apply_filters(
        jobs,
        require_h1b=require_h1b,
        require_c2c=require_c2c,
    )
    
    total = len(filtered)
    ranked = JobRanking.rank_jobs(filtered, sort_by=sort_by)
    result = ranked[:limit]
    
    return result, total
