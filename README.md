# AI-Powered Resume Analyzer & Job Recommendation System

A full-stack starter project with a React (Vite) frontend and a Python FastAPI backend.
It accepts PDF resumes, extracts text and skills, estimates ATS-style compatibility against
a selected job description, recommends matching job roles, and identifies missing skills.

## Project structure

```text
ai_resume_analyzer/
├── frontend/                 # React + Vite UI
│   ├── src/
│   │   ├── App.jsx
│   │   ├── App.css
│   │   └── main.jsx
│   ├── index.html
│   └── package.json
├── backend/                  # FastAPI + NLP/matching logic
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py
│   │   ├── analyzer.py
│   │   ├── database.py
│   │   └── jobs.py
│   ├── .env.example
│   └── requirements.txt
└── README.md
```

## Requirements

- Python 3.10+
- Node.js 18+
- MongoDB (optional; app still runs without it)

## 1. Run the backend (Windows PowerShell)

```powershell
cd backend
py -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
uvicorn app.main:app --reload
```

Backend API: http://127.0.0.1:8000  
Interactive API docs: http://127.0.0.1:8000/docs

If PowerShell blocks activation, run:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\venv\Scripts\Activate.ps1
```

## 2. Run the frontend (new terminal)

```powershell
cd frontend
npm install
npm run dev
```

Open the URL printed by Vite (usually http://localhost:5173).

## 3. Optional MongoDB

For local MongoDB, leave `MONGODB_URI=mongodb://localhost:27017` in `backend/.env`.
For Atlas, replace it with your MongoDB connection string. The API attempts to save analysis
history when MongoDB is reachable; if not, analysis still works and the API reports that
history storage is unavailable.

## How to use

1. Start backend and frontend.
2. Upload a text-based PDF resume.
3. Optionally paste a target job description.
4. Click **Analyze resume**.
5. Review extracted skills, ATS-style score, role recommendations and missing skills.

## API endpoints

- `GET /api/health` – health check
- `GET /api/jobs` – built-in job role catalogue
- `POST /api/analyze` – multipart upload (`file`) and optional `job_description`

## Notes and limitations

- The ATS score is an explainable heuristic, not a score from a real employer ATS.
- PDF text extraction works best with selectable text. Scanned/image-only PDFs need OCR,
  which is not included in this starter version.
- Skill extraction uses a curated skill vocabulary and keyword matching. Extend `SKILL_BANK`
  in `backend/app/analyzer.py` for your target industry.
- Job recommendations use TF-IDF/cosine similarity when scikit-learn is installed, with a
  keyword-overlap fallback.
- Do not upload sensitive personal documents to a public deployment without adding
  authentication, access controls, retention policies and secure storage.

## Author

**Arnab Maity**

GitHub: https://github.com/Arnab7601
