# 🚀 SETUP INSTRUCTIONS - Step by Step

## 📋 Complete File Structure

Your downloaded files should look like:

```
job-search-app/
├── api.py
├── models.py
├── filters.py
├── schemas.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
└── frontend/
    ├── package.json
    ├── public/
    │   └── index.html
    └── src/
        ├── App.jsx
        ├── App.css
        ├── index.jsx
        └── index.css
```

---

## ✅ Step 1: Upload to GitHub

### 1A. Create GitHub Repository
1. Go to **https://github.com/new**
2. **Repository name**: `job-search-app`
3. **Visibility**: PUBLIC
4. Click "Create repository"

### 1B. Upload Files
1. Click green **"Code"** button
2. Click **"Upload files"**
3. **Drag & drop** all files/folders into upload area
4. Click **"Commit changes"**

✅ **Files are now on GitHub!**

---

## 🚀 Step 2: Launch GitHub Codespaces

1. Go to: `https://github.com/YOUR_USERNAME/job-search-app`
2. Click green **"Code"** button
3. Click **"Codespaces"** tab
4. Click **"Create codespace on main"**
5. **Wait 1-2 minutes** for VS Code to open

✅ **Codespaces environment is ready!**

---

## 💻 Step 3: Install Dependencies

### Terminal 1: Install Python & Node packages

```bash
# Make sure you're in the root directory
cd /workspaces/job-search-app

# Install Python packages
pip install -r requirements.txt

# Install Node packages
cd frontend
npm install
cd ..
```

**Wait for both to complete** (30-60 seconds)

You should see:
```
Successfully installed fastapi-104.1 uvicorn-0.24.0 pydantic-2.5.0 ...
added 250+ packages ...
```

✅ **Dependencies installed!**

---

## 🔥 Step 4: Start Backend

### Terminal 2: Run Backend API

```bash
python -m uvicorn api:app --reload --host 0.0.0.0 --port 8000
```

You should see:
```
INFO:     Uvicorn running on http://0.0.0.0:8000
INFO:     Application startup complete
```

✅ **Backend is running on port 8000!**

---

## 🎨 Step 5: Start Frontend

### Terminal 3 (NEW): Run React

```bash
cd frontend
npm start
```

**Wait 30 seconds...**

You should see:
```
Compiled successfully!

Local: http://localhost:3000
```

✅ **Frontend is running on port 3000!**

---

## 🌐 Step 6: Open Website

### Look for popup in Codespaces

You'll see a notification:
```
Port 3000 is now available
[Open in Browser]
```

Click **"Open in Browser"**

OR

Manually go to: **http://localhost:3000**

✅ **Website is live!**

---

## ✨ Step 7: Test the Website

You should see:

```
🇺🇸 US Tech Jobs
H-1B · C2C · Updated Hourly
```

With:
- ✅ Filter sidebar on left
- ✅ Job listings in middle/right
- ✅ H-1B checkbox
- ✅ C2C checkbox
- ✅ Sort options
- ✅ Job cards with scores

### Try it:
1. ✅ Check "H-1B Sponsorship" → See H-1B jobs
2. ✅ Check "C2C / Contract" → See C2C jobs
3. ✅ Change "Sort By" → See results reorder
4. ✅ Click on job → Opens in new tab

---

## 📞 Troubleshooting

### ❌ Backend won't start
```bash
# Make sure Python is installed
python --version

# Make sure you're in root directory
pwd

# Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

### ❌ Frontend won't compile
```bash
# Clear npm cache
npm cache clean --force

# Reinstall node packages
cd frontend
npm install --force
npm start
```

### ❌ Can't access http://localhost:3000
- Wait 30 seconds for frontend to compile
- Refresh the browser
- Check terminal for errors
- Make sure "npm start" completed successfully

### ❌ Website shows "Error loading jobs"
- Make sure backend is running (check Terminal 2)
- Make sure backend shows "Application startup complete"
- Make sure both are running on correct ports (8000 and 3000)

---

## 🎯 Terminal Commands Quick Reference

```bash
# Terminal 1 - Install everything
cd /workspaces/job-search-app
pip install -r requirements.txt
cd frontend && npm install && cd ..

# Terminal 2 - Start backend
python -m uvicorn api:app --reload --host 0.0.0.0 --port 8000

# Terminal 3 - Start frontend
cd frontend && npm start

# Open website
http://localhost:3000
```

---

## 🎉 You're Done!

Your **job search website** is now live!

### Features:
- 🇺🇸 Shows US tech jobs
- ✅ H-1B visa filtering
- ✅ C2C contract options
- 📊 Relevance scoring
- ⏱️ Recent jobs (24-hour freshness)
- 💰 Salary display
- 🔄 Real-time filtering

---

## 📊 Backend API Endpoints

You can also test the API directly:

**Get Jobs:**
```
http://localhost:8000/api/jobs?requires_h1b=true&requires_c2c=false&sort_by=relevance
```

**API Documentation (Swagger UI):**
```
http://localhost:8000/docs
```

**Health Check:**
```
http://localhost:8000/health
```

---

## 🚀 Next Steps (Optional)

Want to customize further?

- **Add more jobs**: Edit `MOCK_JOBS` in `api.py`
- **Change styling**: Edit `frontend/src/App.css`
- **Modify filters**: Edit `filters.py`
- **Add database**: Connect PostgreSQL to `models.py`
- **Deploy**: Use Railway, Vercel, or Render

---

## ✅ Checklist

- [ ] Downloaded all files
- [ ] Folder structure is correct
- [ ] Uploaded to GitHub
- [ ] Launched Codespaces
- [ ] Ran `pip install -r requirements.txt`
- [ ] Ran `npm install` in frontend
- [ ] Started backend with uvicorn
- [ ] Started frontend with npm start
- [ ] Opened http://localhost:3000
- [ ] Website is working! 🎉

---

**That's it! You have a working job search platform!** 🚀

For help, check the error message in the terminal - it usually tells you what's wrong!
