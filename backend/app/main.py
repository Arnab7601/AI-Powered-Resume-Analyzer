import os
from io import BytesIO
from dotenv import load_dotenv
import fitz
from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from .analyzer import analyze_resume
from .database import save_analysis
from .jobs import JOBS

load_dotenv()
app = FastAPI(title="AI Resume Analyzer API", version="1.0.0")
origin = os.getenv("FRONTEND_ORIGIN", "http://localhost:5173")
app.add_middleware(
    CORSMiddleware,
    allow_origins=[origin, "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"message": "AI Resume Analyzer API is running", "docs": "/docs"}

@app.get("/api/health")
def health():
    return {"status": "ok"}

@app.get("/api/jobs")
def get_jobs():
    return JOBS

@app.post("/api/analyze")
async def analyze(file: UploadFile = File(...), job_description: str = Form("")):
    if not file.filename or not file.filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Please upload a PDF resume.")
    content = await file.read()
    if len(content) > 8 * 1024 * 1024:
        raise HTTPException(status_code=413, detail="PDF must be 8 MB or smaller.")
    try:
        document = fitz.open(stream=BytesIO(content), filetype="pdf")
        resume_text = "\n".join(page.get_text() for page in document).strip()
        document.close()
    except Exception:
        raise HTTPException(status_code=400, detail="Could not read this PDF. Please try another file.")
    if len(resume_text) < 30:
        raise HTTPException(
            status_code=422,
            detail="No readable text found. This may be a scanned PDF; upload a text-based PDF."
        )

    result = analyze_resume(resume_text, job_description, JOBS)
    stored = save_analysis({
        "filename": file.filename,
        "ats_score": result["ats_score"],
        "skills": result["skills"],
        "recommendations": result["recommendations"]
    })
    result["history_saved"] = stored
    result["filename"] = file.filename
    return result
