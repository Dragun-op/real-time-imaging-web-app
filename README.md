# 🏥 Real-Time Imaging Workflow Orchestration

**Hackathon Project** — Simulates a hospital workflow tool where incoming medical scans (DICOM/PNG) are ingested, routed through anomaly detection models, and prioritized cases are pushed to a mock "Radiologist Dashboard."

## 🚀 Problem Statement

In hospitals, multiple scans arrive every minute. Radiologists need a way to quickly review urgent cases.

This project builds an end-to-end pipeline:

```
Input (DICOM/PNG) → AI Model → Results sorted by urgency → Web Dashboard
```

## 🎯 Features (MVP)

- ✅ **File upload API (DICOM/PNG)** - Accept medical imaging files
- ✅ **Workflow automation (process + store in DB)** - Automated processing pipeline
- ✅ **AI model integration (mocked, replaceable by ML teammates)** - Pluggable anomaly detection
- ✅ **Case queue API (sorted by severity + timestamp)** - Prioritized case management
- ✅ **Simple frontend dashboard** - Web interface for radiologists

## 🛠️ Tech Stack

- **Backend**: Flask + SQLAlchemy + Flask-CORS
- **AI Integration**: pydicom + Pillow + (mock model, pluggable with anomaly detection)
- **Database**: SQLite (default) / PostgreSQL (optional)
- **Frontend**: HTML, CSS, JavaScript (fetches API results)

## 📁 Project Structure

```
real-time-imaging-workflow/
├── backend/
│   ├── app.py                 # Flask entry point
│   ├── config.py              # Config (DB, URL path, etc.)
│   ├── models.py              # SQLAlchemy models
│   ├── ai_integration.py      # Mock AI pipeline
│   ├── uploads/               # Incoming files
│   ├── thumbnails/            # Preview files
│   └── requirements.txt       # Backend dependencies
├── frontend/
│   ├── index.html             # Dashboard UI
│   ├── js/style.js            # Fetch cases
│   └── css/style.css          # Styling
├── .gitignore
├── README.md                  # This file
└── docker-compose.yml         # (optional, for containers)
```

## 🔧 Setup Instructions (for teammates)

### 1. Clone Repo

```bash
git clone https://github.com/your-username/Real-time-imaging.git
cd Real-time-imaging
```

### 2. Create Virtual Environment

```bash
python -m venv venv
```

**Activate it:**
- **Windows PowerShell**: 
  ```powershell
  venv\Scripts\activate
  ```
- **Mac/Linux**: 
  ```bash
  source venv/bin/activate
  ```

### 3. Install Dependencies

```bash
pip install -r backend/requirements.txt
```

### 4. Run Backend Server

```bash
cd backend
python app.py
```

Flask runs by default at 🌐 **http://127.0.0.1:5000**

### 5. API Endpoints

- **POST /upload** – Upload scan file
- **GET /cases** – Get prioritized case queue

### 6. Run Frontend

Just open `frontend/index.html` in a browser (or serve with VS Code Live Server).

## ⚠️ Contributor Guide

### Branch Workflow
- **main** – stable, working code
- **feature/** – create branches for features (*feature/frontend*, *feature/ai-model*)
- Always **git pull** --rebase origin main before pushing.

### Quick Git Sync

```bash
git pull origin main --allow-unrelated-histories
git add .
git commit -m "your message"
git push origin main
```

## 🎭 Roles (Hackathon)

- **Person 1 (Backend & API)** – Flask app, DB, workflow logic
- **Person 2 (AI)** – Replace mock AI with real anomaly detection model  
- **Person 3 (Frontend)** – Build dashboard consuming */cases* API

## 🚀 Next Steps

- 🔄 **Replace mock AI with actual anomaly detection (PyTorch/TensorFlow)**
- 📊 **Improve frontend dashboard (filters, patient details)**
- 🗃️ **Move from SQLite → PostgreSQL for scalability**
- ☁️ **Deploy on cloud (Heroku / Render / Docker)**

---

**Happy Coding! 🩺💻**