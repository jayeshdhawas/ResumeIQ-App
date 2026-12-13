function SkillPills({ skills, tone = 'green', emptyLabel }) {
  if (!skills.length) return <span className="result-empty">{emptyLabel}</span>
  return <div className="result-pills">{skills.map((skill) => <span className={`pill pill-${tone}`} key={skill}>{skill}</span>)}</div>
}

function AnalysisResults({ result, onStartOver }) {
  const { resume, job_description: jobDescription, matched_skills: matchedSkills, missing_skills: missingSkills, scores, ai_insights: insights } = result

  return <section className="results-shell" aria-live="polite">
    <div className="results-heading"><div><p className="eyebrow"><span className="eyebrow-dot" /> Analysis complete</p><h2>Your resume has <em>potential.</em></h2><p>Here is how your experience lines up with the role you shared.</p></div><button className="text-button" type="button" onClick={onStartOver}>Analyze another resume ↗</button></div>
    <div className="score-cards"><div className="result-score-card result-score-primary"><span>OVERALL MATCH</span><strong>{scores.overall}<small>%</small></strong><div className="result-progress"><i style={{ width: `${scores.overall}%` }} /></div><b>Based on skills and semantic fit</b></div><div className="result-score-card"><span>SKILL MATCH</span><strong>{scores.skill_match}<small>%</small></strong><p>{matchedSkills.length} of {jobDescription.skills.length || 0} requested skills found</p></div><div className="result-score-card"><span>SEMANTIC MATCH</span><strong>{scores.semantic_match}<small>%</small></strong><p>Meaning-level similarity</p></div></div>
    <div className="result-grid"><div className="result-panel"><div className="result-panel-heading"><h3>Matched skills</h3><span>{matchedSkills.length} found</span></div><SkillPills skills={matchedSkills} emptyLabel="No direct matches yet" /></div><div className="result-panel"><div className="result-panel-heading"><h3>Skills to develop</h3><span className="result-warning">{missingSkills.length} missing</span></div><SkillPills skills={missingSkills} tone="orange" emptyLabel="No missing skills detected" /></div></div>
    <div className="result-summary"><div className="result-file-icon">PDF</div><div><span>Analyzed resume</span><strong>{resume.filename}</strong><small>{resume.page_count} page{resume.page_count === 1 ? '' : 's'} · {resume.skills.length} skills detected</small></div><div className="result-summary-jd"><span>Job description skills</span><strong>{jobDescription.skills.length ? jobDescription.skills.join(' · ') : 'No controlled skills detected'}</strong></div></div>
    <div className="insights-grid"><div className="insight-panel insight-summary"><p className="eyebrow">AI readout</p><h3>{insights.summary}</h3></div><div className="insight-panel"><h3>Strengths</h3><ul>{insights.strengths.map((item) => <li key={item}>{item}</li>)}</ul></div><div className="insight-panel"><h3>Focus areas</h3><ul>{insights.weaknesses.map((item) => <li key={item}>{item}</li>)}</ul></div><div className="insight-panel insight-wide"><h3>Recommendations</h3><ul>{insights.recommendations.map((item) => <li key={item}>{item}</li>)}</ul></div><div className="insight-panel insight-wide"><h3>Interview questions</h3><ul>{insights.interview_questions.map((item) => <li key={item}>{item}</li>)}</ul></div></div>
  </section>
}

export default AnalysisResults
