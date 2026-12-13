import { Link } from 'react-router-dom'
import { useState } from 'react'
import JobDescriptionInput from '../components/JobDescriptionInput'
import ResumeUploader from '../components/ResumeUploader'
import AnalysisResults from '../components/AnalysisResults'
import './analyze.css'

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://127.0.0.1:8000'

function Analyze() {
  const [resumeFile, setResumeFile] = useState(null)
  const [jobDescription, setJobDescription] = useState('')
  const [result, setResult] = useState(null)
  const [isLoading, setIsLoading] = useState(false)
  const [error, setError] = useState('')
  const isReady = Boolean(resumeFile && jobDescription.trim())

  async function handleSubmit(event) {
    event.preventDefault()
    if (!isReady || isLoading) return

    setIsLoading(true)
    setError('')
    setResult(null)
    const formData = new FormData()
    formData.append('file', resumeFile)
    formData.append('job_description', jobDescription.trim())

    try {
      const response = await fetch(`${API_BASE_URL}/api/analyze`, { method: 'POST', body: formData })
      const payload = await response.json()
      if (!response.ok) throw new Error(payload.detail || 'The resume could not be analyzed.')
      setResult(payload)
    } catch (requestError) {
      setError(requestError.message || 'Could not connect to the ResumeIQ backend.')
    } finally {
      setIsLoading(false)
    }
  }

  function resetAnalysis() {
    setResult(null)
    setError('')
    setResumeFile(null)
    setJobDescription('')
  }

  return <div className="analyze-page"><header className="analyze-nav"><Link className="brand" to="/" aria-label="ResumeIQ home"><span className="brand-mark">R</span><span>Resume<span className="brand-accent">IQ</span></span></Link><Link className="back-home" to="/">← Back to Home</Link></header><main className={`analyze-main ${result ? 'has-results' : ''}`}><div className="analyze-heading"><p className="eyebrow"><span className="eyebrow-dot" /> Your next application</p><h1>Let’s make your resume <em>work harder.</em></h1><p>Upload your resume and add the job description. We’ll show you where you already shine and where you can get even stronger.</p></div>{result ? <AnalysisResults result={result} onStartOver={resetAnalysis} /> : <form className="analysis-form" onSubmit={handleSubmit}><div className="form-card"><div className="form-card-heading"><span className="step-badge">01</span><div><h2>Share your materials</h2><p>Two pieces of context are all we need to get started.</p></div></div><ResumeUploader file={resumeFile} onFileChange={(file) => { setResumeFile(file); setError('') }} /><JobDescriptionInput value={jobDescription} onChange={(value) => { setJobDescription(value); setError('') }} /><div className="form-footer"><span className="privacy-note"><span>✦</span> Your files stay private in this demo.</span><button className="button button-primary analyze-button" type="submit" disabled={!isReady || isLoading}>{isLoading ? 'Analyzing...' : 'Analyze Resume'} <span aria-hidden="true">{isLoading ? '◌' : '↗'}</span></button></div>{error && <p className="request-error" role="alert">{error}</p>}</div></form>}</main></div>
}

export default Analyze