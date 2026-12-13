import { Link } from 'react-router-dom'

function Hero() {
  return (
    <section className="hero section-shell" id="top">
      <div className="hero-copy">
        <p className="eyebrow"><span className="eyebrow-dot" /> AI-powered career clarity</p>
        <h1>Build a resume that <em>gets you hired.</em></h1>
        <p className="hero-description">ResumeIQ helps you turn your experience into a stronger story. Understand your match, close skill gaps, and apply with confidence.</p>
        <div className="hero-actions">
          <Link className="button button-primary" to="/analyze">Analyze My Resume <span aria-hidden="true">↗</span></Link>
          <a className="text-link" href="#how-it-works">See how it works <span aria-hidden="true">↓</span></a>
        </div>
        <div className="hero-note"><div className="avatar-stack"><span>JD</span><span>AK</span><span>MS</span></div><span>Join 2,000+ ambitious applicants</span></div>
      </div>
      <div className="hero-visual" aria-label="Resume analysis preview">
        <div className="visual-orbit orbit-one" /><div className="visual-orbit orbit-two" />
        <div className="resume-card">
          <div className="card-topline"><span>RESUME ANALYSIS</span><span className="status-dot">Live</span></div>
          <div className="resume-card-header"><div className="resume-avatar">JD</div><div><strong>Jordan Davis</strong><small>Product-minded developer</small></div><span className="more">•••</span></div>
          <div className="score-row"><div className="score-ring"><strong>82</strong><span>/100</span></div><div><small>OVERALL MATCH</small><h3>Strong match</h3><p>Ready to stand out</p></div></div>
          <div className="mini-stats"><div><span>ATS SCORE</span><strong>85%</strong></div><div><span>SEMANTIC MATCH</span><strong>79%</strong></div></div>
          <div className="skill-group"><div className="group-heading"><span>Matched skills</span><b>4 found</b></div><div className="pills"><span className="pill pill-green">Python</span><span className="pill pill-green">SQL</span><span className="pill pill-green">React</span><span className="pill pill-green">Git</span></div></div>
          <div className="skill-group"><div className="group-heading"><span>Skills to develop</span><b className="muted">2 missing</b></div><div className="pills"><span className="pill pill-orange">Docker</span><span className="pill pill-orange">AWS</span></div></div>
        </div>
        <div className="floating-tag"><span className="spark">✦</span><span><strong>Insight unlocked</strong><small>Your experience is a great fit.</small></span></div>
      </div>
    </section>
  )
}

export default Hero
