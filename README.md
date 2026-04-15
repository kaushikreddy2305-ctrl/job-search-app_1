# 🇺🇸 Job Search Platform - H-1B & C2C

A modern job search platform that filters tech jobs for US-based positions with H-1B visa sponsorship and C2C (Corp-to-Corp) contract options.

## ✨ Features

- 🇺🇸 **US Location Filter** - Finds jobs in United States (remote or onsite)
- ✅ **H-1B Visa Detection** - Automatically identifies jobs with visa sponsorship
- 📋 **C2C Contract Options** - Filters for contract and C2C engagement types
- 🎯 **Relevance Scoring** - Ranks jobs by multiple factors (freshness, salary, visa flexibility)
- ⏱️ **24-Hour Freshness** - Only shows recently posted jobs
- 💰 **Salary Display** - Shows salary ranges when available
- 🎨 **Beautiful UI** - Clean, responsive design
- ⚡ **Fast Filtering** - Real-time job filtering

## 🚀 Quick Start

### 1. Install Dependencies

```bash
# Install Python packages
pip install -r requirements.txt

# Install Node packages
cd frontend
npm install
cd ..
```

### 2. Start Backend

```bash
python -m uvicorn api:app --reload --host 0.0.0.0 --port 8000
```

### 3. Start Frontend

```bash
cd frontend
npm start
```

### 4. Open Website

Visit **http://localhost:3000**

---

## 📁 Project Structure

```
job-search-app/
├── api.py                    # FastAPI backend
├── models.py                 # Database models
├── filters.py                # Filtering & ranking logic
├── schemas.py                # Data validation
├── requirements.txt          # Python dependencies
├── .env.example              # Environment template
├── .gitignore                # Git ignore file
├── SETUP_INSTRUCTIONS.md     # Full setup guide
├── README.md                 # This file
│
└── frontend/
    ├── package.json          # Node dependencies
    ├── public/
    │   └── index.html        # HTML entry point
    └── src/
        ├── App.jsx           # Main React component
        ├── App.css           # Component styling
        ├── index.jsx         # React entry point
        └── index.css         # Global styles
```

---

## 🔧 How It Works

### Backend (FastAPI)

**api.py** - Main API server with endpoints:
- `GET /api/jobs` - Get filtered jobs
- `GET /api/jobs/count` - Count total jobs
- `GET /health` - Health check
- `GET /docs` - Swagger UI

**filters.py** - Smart filtering logic:
- Location detection (US states, cities, remote)
- Visa sponsorship detection (H-1B, L-1B, GC)
- C2C contract detection
- Relevance scoring

**schemas.py** - Data validation using Pydantic

### Frontend (React)

**App.jsx** - Main React component with:
- Job listing with pagination
- Filter sidebar (H-1B, C2C, sort)
- Job cards with scores and badges
- Real-time filtering

**App.css** - Beautiful styling with:
- Dark mode friendly colors
- Responsive design
- Smooth animations
- Badge system

---

## 📊 Filtering Logic

### Hard Constraints (Must Match)

1. **Location**: United States
   - Detects state abbreviations (CA, NY, TX, etc.)
   - Recognizes common US cities
   - Identifies "Remote US" keywords

2. **Freshness**: Posted within 24 hours
   - Only shows recent jobs
   - Hourly updates

3. **H-1B Sponsorship** (if selected)
   - Checks visa_sponsorship field
   - Searches description for keywords
   - Keywords: 'h-1b', 'h1b', 'visa sponsorship', etc.

4. **C2C Availability** (if selected)
   - Checks c2c_available field
   - Searches description for keywords
   - Keywords: 'c2c', 'contract', '1099', 'corp-to-corp', etc.

### Soft Scoring (Ranking 0-100)

- **Base Score**: 50 points
- **Freshness** (0-30): Newer jobs score higher
- **Salary Transparency** (0-10): Jobs with ranges score higher
- **Visa Flexibility** (0-20): Multiple visa types score higher
- **Employment Flexibility** (0-10): H-1B + C2C together score higher

---

## 🔌 API Endpoints

### Get Jobs

```
GET /api/jobs?requires_h1b=false&requires_c2c=false&sort_by=relevance&limit=20&offset=0
```

**Query Parameters:**
- `requires_h1b` (bool): Filter for H-1B support
- `requires_c2c` (bool): Filter for C2C availability
- `sort_by` (string): 'relevance', 'date', or 'salary'
- `limit` (int): Results per page (1-100)
- `offset` (int): Pagination offset

**Response:**
```json
[
  {
    "id": "1",
    "title": "Senior Python Engineer",
    "company": "TechCorp",
    "location": "San Francisco, CA",
    "posted_at": "2024-01-15T10:30:00",
    "salary_min": 180000,
    "salary_max": 240000,
    "visa_sponsorship": {"h1b": true, "l1b": false},
    "c2c_available": true,
    "relevance_score": 87,
    "source_url": "https://example.com/job1",
    "source_platform": "indeed"
  }
]
```

### Get Job Count

```
GET /api/jobs/count
```

**Response:**
```json
{
  "fresh_jobs": 150,
  "total_jobs": 250,
  "last_updated": "2024-01-15T12:00:00"
}
```

### Health Check

```
GET /health
```

---

## 🛠️ Tech Stack

**Backend:**
- FastAPI (modern Python web framework)
- Pydantic (data validation)
- Python 3.10+

**Frontend:**
- React 18 (UI library)
- TanStack Query (data fetching)
- Axios (HTTP client)
- CSS3 (styling)

**Optional (for production):**
- PostgreSQL (database)
- Redis (caching)
- Celery (background jobs)
- Docker (containerization)

---

## 📖 Full Setup Guide

See **SETUP_INSTRUCTIONS.md** for:
- Step-by-step installation
- GitHub upload instructions
- Codespaces launch guide
- Troubleshooting tips
- API testing examples

---

## 🚀 Deployment Options

### Quick Deploy (Free)
- GitHub Codespaces (included in this setup)
- Railway.app
- Vercel (frontend only)
- Render.com

### Production Deploy
- AWS EC2 + RDS
- DigitalOcean
- Google Cloud Run
- Azure App Service

---

## 🔐 Environment Variables

See `.env.example` for configuration options:

```
DATABASE_URL=postgresql://...
REDIS_URL=redis://...
API_PORT=8000
API_HOST=0.0.0.0
REACT_APP_API_URL=http://localhost:8000
LOG_LEVEL=INFO
```

---

## 📝 License

MIT - Feel free to use for any purpose

---

## 🤝 Contributing

Want to improve this project?

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

---

## 📞 Support

Having issues? Check:
1. **SETUP_INSTRUCTIONS.md** - Full setup guide
2. **Terminal errors** - Often tells you what's wrong
3. **Backend logs** - Check Terminal 2 for API errors
4. **Frontend console** - Press F12 in browser for JS errors

---

**Happy job searching!** 🎉

Built with ❤️ for H-1B and C2C professionals
