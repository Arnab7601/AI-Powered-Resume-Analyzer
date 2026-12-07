import React, { useState } from "react";
import { UploadCloud, FileText, Sparkles, Target, BriefcaseBusiness, CheckCircle2, AlertCircle, LoaderCircle } from "lucide-react";

const API = "http://127.0.0.1:8000";

function App() {
  const [file, setFile] = useState(null);
  const [description, setDescription] = useState("");
  const [result, setResult] = useState(null);
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  async function analyze() {
    if (!file) { setError("Please choose your resume PDF first."); return; }
    setLoading(true); setError(""); setResult(null);
    const body = new FormData();
    body.append("file", file);
    body.append("job_description", description);
    try {
      const response = await fetch(`${API}/api/analyze`, { method: "POST", body });
      const data = await response.json();
      if (!response.ok) throw new Error(data.detail || "Analysis failed.");
      setResult(data);
    } catch (e) {
      setError(`${e.message} Make sure the FastAPI backend is running.`);
    } finally { setLoading(false); }
  }

  return (
    <main className="page-shell">
      <nav className="navbar">
        <div className="brand"><span className="brand-mark"><Sparkles size={19}/></span> TalentLens</div>
        <span className="nav-label">AI CAREER INTELLIGENCE</span>
      </nav>

      <section className="hero">
        <div className="eyebrow"><span className="pulse"/> SMART CAREER MATCHING</div>
        <h1>Your next opportunity<br/><span>starts with your resume.</span></h1>
        <p className="hero-copy">Turn your resume into a career advantage. Discover your strongest skills, check job compatibility and find the skills that move you forward.</p>
      </section>

      <section className="workspace">
        <div className="panel upload-panel">
          <div className="section-kicker">01 — YOUR PROFILE</div>
          <h2>Upload your resume</h2>
          <p className="muted">Add a PDF resume to get your personalized analysis.</p>
          <label className={`dropzone ${file ? "has-file" : ""}`}>
            <input type="file" accept="application/pdf,.pdf" onChange={e => {setFile(e.target.files[0] || null); setError(""); setResult(null);}} />
            {file ? <FileText size={34}/> : <UploadCloud size={34}/>}
            <strong>{file ? file.name : "Drop your PDF here"}</strong>
            <span>{file ? `${(file.size / 1024 / 1024).toFixed(2)} MB · Ready to analyze` : "or click to browse · PDF up to 8 MB"}</span>
          </label>
          <div className="field-label">TARGET JOB DESCRIPTION <span>OPTIONAL</span></div>
          <textarea value={description} onChange={e => setDescription(e.target.value)} placeholder="Paste a job description here to calculate an ATS-style match score and identify missing skills..." rows="5"/>
          <button className="analyze-btn" onClick={analyze} disabled={loading}>
            {loading ? <><LoaderCircle className="spin" size={18}/> Analyzing resume...</> : <><Sparkles size={18}/> Analyze my resume</>}
          </button>
          {error && <div className="error"><AlertCircle size={17}/>{error}</div>}
          <p className="privacy-note">Your resume is processed by the local backend. Avoid uploading documents containing information you do not wish to process.</p>
        </div>

        <div className="panel preview-panel">
          <div className="section-kicker">02 — YOUR INSIGHTS</div>
          <h2>Career snapshot</h2>
          {!result ? <div className="empty-state">
            <div className="empty-icon"><Target size={28}/></div>
            <strong>Your insights will appear here</strong>
            <p>Upload a resume to reveal your skills, job matches and growth opportunities.</p>
            <div className="mini-stats"><div><b>01</b><span>Upload</span></div><i/><div><b>02</b><span>Analyze</span></div><i/><div><b>03</b><span>Improve</span></div></div>
          </div> : <div className="results">
            <div className="score-card">
              <div><span className="result-label">ATS-STYLE MATCH SCORE</span><div className="score">{result.ats_score === null ? "—" : `${Math.round(result.ats_score)}%`}</div><small>{result.ats_score === null ? "Add a job description to calculate a score" : "Based on skills and text similarity"}</small></div>
              <div className="score-ring" style={{"--score": `${result.ats_score || 0}%`}}><span>{result.ats_score === null ? "N/A" : `${Math.round(result.ats_score)}%`}</span></div>
            </div>
            <div className="result-block">
              <div className="result-heading"><h3>Detected skills</h3><span>{result.skills.length} FOUND</span></div>
              <div className="chips">{result.skills.length ? result.skills.map(s => <span className="chip" key={s}>{s}</span>) : <small>No listed skills detected. Add more skill keywords to your resume.</small>}</div>
            </div>
            {description.trim() && <div className="result-block">
              <div className="result-heading"><h3>Skills to develop</h3><span>{result.missing_skills.length} MISSING</span></div>
              <div className="chips">{result.missing_skills.length ? result.missing_skills.map(s => <span className="chip missing" key={s}>{s}</span>) : <small>No missing skills detected from the recognized skill list.</small>}</div>
            </div>}
            <div className="result-block">
              <div className="result-heading"><h3>Recommended job roles</h3><span>TOP MATCHES</span></div>
              {result.recommendations.map((job, i) => <div className="job-row" key={job.title}>
                <div className="job-icon"><BriefcaseBusiness size={17}/></div>
                <div className="job-info"><b>{job.title}</b><small>{job.matched_skills.length} matching skills · {job.missing_skills.length} gaps</small></div>
                <strong>{Math.round(job.score)}%</strong>
              </div>)}
            </div>
            <div className="meta-line"><CheckCircle2 size={15}/> Analyzed {result.word_count} words from {result.filename}</div>
          </div>}
        </div>
      </section>
      <footer>© 2026 TalentLens <span>Built with React · FastAPI · NLP · MongoDB</span></footer>
    </main>
  );
}
export default App;
