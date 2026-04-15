import React, { useState } from 'react';
import { useQuery } from '@tanstack/react-query';
import axios from 'axios';
import './App.css';

const API_BASE = process.env.REACT_APP_API_URL || 'http://localhost:8000';

const JobCard = ({ job }) => {
  const formatDate = (dateString) => {
    const date = new Date(dateString);
    const now = new Date();
    const diffMs = now - date;
    const diffHours = Math.floor(diffMs / (1000 * 60 * 60));
    const diffDays = Math.floor(diffHours / 24);
    
    if (diffHours < 1) return 'Just now';
    if (diffHours < 24) return `${diffHours}h ago`;
    return `${diffDays}d ago`;
  };

  const salaryRange = job.salary_min && job.salary_max
    ? `$${(job.salary_min / 1000).toFixed(0)}k - $${(job.salary_max / 1000).toFixed(0)}k`
    : null;

  const scoreColor = job.relevance_score >= 80 ? '#16a34a' : 
                      job.relevance_score >= 60 ? '#2563eb' : '#6b7280';

  return (
    <a href={job.source_url} target="_blank" rel="noopener noreferrer" className="job-card">
      <div className="job-header">
        <div className="job-info">
          <h3 className="job-title">{job.title}</h3>
          <p className="job-company">{job.company}</p>
        </div>
        <div className="score-badge" style={{ backgroundColor: scoreColor }}>
          {Math.round(job.relevance_score)}
        </div>
      </div>
      
      <div className="job-meta">
        <span>📍 {job.location}</span>
        <span>⏱️ {formatDate(job.posted_at)}</span>
        {salaryRange && <span>💰 {salaryRange}</span>}
      </div>
      
      <div className="job-badges">
        {job.visa_sponsorship?.h1b && <span className="badge badge-h1b">✓ H-1B</span>}
        {job.c2c_available && <span className="badge badge-c2c">✓ C2C</span>}
        {job.visa_sponsorship?.l1b && <span className="badge badge-l1b">✓ L-1B</span>}
        <span className="badge badge-source">{job.source_platform.toUpperCase()}</span>
      </div>
    </a>
  );
};

const FilterPanel = ({ filters, onFilterChange }) => {
  return (
    <aside className="sidebar">
      <h2>⚙️ Filters</h2>
      
      <div className="filter-group">
        <h3>Visa Support</h3>
        <label className="checkbox-label">
          <input
            type="checkbox"
            checked={filters.requires_h1b}
            onChange={(e) => onFilterChange({ requires_h1b: e.target.checked })}
          />
          <span>H-1B Sponsorship</span>
        </label>
      </div>

      <div className="filter-group">
        <h3>Employment Type</h3>
        <label className="checkbox-label">
          <input
            type="checkbox"
            checked={filters.requires_c2c}
            onChange={(e) => onFilterChange({ requires_c2c: e.target.checked })}
          />
          <span>C2C / Contract</span>
        </label>
      </div>

      <div className="filter-group">
        <h3>Sort By</h3>
        <div className="radio-group">
          {['relevance', 'date', 'salary'].map((option) => (
            <label key={option} className="radio-label">
              <input
                type="radio"
                name="sort"
                value={option}
                checked={filters.sort_by === option}
                onChange={(e) => onFilterChange({ sort_by: e.target.value })}
              />
              <span>
                {option === 'relevance' && 'Most Relevant'}
                {option === 'date' && 'Most Recent'}
                {option === 'salary' && 'Highest Salary'}
              </span>
            </label>
          ))}
        </div>
      </div>
    </aside>
  );
};

function App() {
  const [filters, setFilters] = useState({
    requires_h1b: false,
    requires_c2c: false,
    sort_by: 'relevance',
  });
  const [page, setPage] = useState(0);

  const { data, isLoading, error } = useQuery({
    queryKey: ['jobs', filters, page],
    queryFn: async () => {
      const response = await axios.get(`${API_BASE}/api/jobs`, {
        params: {
          requires_h1b: filters.requires_h1b,
          requires_c2c: filters.requires_c2c,
          sort_by: filters.sort_by,
          limit: 20,
          offset: page * 20,
        },
      });
      return response.data;
    },
    staleTime: 5 * 60 * 1000,
  });

  const handleFilterChange = (newFilters) => {
    setFilters((prev) => ({ ...prev, ...newFilters }));
    setPage(0);
  };

  return (
    <div className="app">
      <header className="header">
        <h1>🇺🇸 US Tech Jobs</h1>
        <p>H-1B · C2C · Updated Hourly</p>
      </header>

      <div className="container">
        <FilterPanel filters={filters} onFilterChange={handleFilterChange} />

        <main className="main">
          {isLoading && (
            <div className="loading">
              <div className="spinner"></div>
            </div>
          )}

          {error && (
            <div className="error">
              <p>Error loading jobs. Please try again.</p>
            </div>
          )}

          {data && data.length === 0 && (
            <div className="empty-state">
              <p>No jobs match your criteria. Try adjusting filters.</p>
            </div>
          )}

          {data && data.length > 0 && (
            <>
              <div className="job-list">
                {data.map((job) => (
                  <JobCard key={job.id} job={job} />
                ))}
              </div>

              <div className="pagination">
                <button
                  onClick={() => setPage((p) => Math.max(0, p - 1))}
                  disabled={page === 0 || isLoading}
                  className="btn-pagination"
                >
                  ← Previous
                </button>
                <span>Page {page + 1}</span>
                <button
                  onClick={() => setPage((p) => p + 1)}
                  disabled={!data || data.length < 20 || isLoading}
                  className="btn-pagination"
                >
                  Next →
                </button>
              </div>
            </>
          )}
        </main>
      </div>
    </div>
  );
}

export default App;
