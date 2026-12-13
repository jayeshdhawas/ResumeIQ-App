function JobDescriptionInput({ value, onChange }) {
  return <div className="field-group"><div className="field-label-row"><label htmlFor="job-description">Job Description</label><span>Required</span></div><textarea id="job-description" value={value} onChange={(event) => onChange(event.target.value)} placeholder="Paste the job description you're applying for..." rows="10" maxLength="5000" /><div className="character-count">{value.length.toLocaleString()} / 5,000 characters</div></div>
}

export default JobDescriptionInput