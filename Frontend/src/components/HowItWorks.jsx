function HowItWorks() {
  const steps = [['01', 'Upload your resume', 'Share your current resume and let ResumeIQ get to know your experience.'], ['02', 'Add a job description', 'Paste the role you are excited about so we can understand what it needs.'], ['03', 'Get your analysis', 'See your match, your strengths, and the smartest next steps in seconds.']]
  return <section className="how-it-works section-shell" id="how-it-works"><div className="section-heading centered"><p className="eyebrow">A better application starts here</p><h2>From wondering to <em>knowing.</em></h2><p>Three simple steps to make your next application your strongest one yet.</p></div><div className="steps">{steps.map(([number, title, description], index) => <div className="step" key={number}><div className="step-number">{number}</div><div className="step-line">{index < 2 && <span />}</div><h3>{title}</h3><p>{description}</p></div>)}</div></section>
}

export default HowItWorks
