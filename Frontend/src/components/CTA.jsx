import { Link } from 'react-router-dom'

function CTA() {
  return <section className="cta section-shell" id="start"><div className="cta-inner"><div className="cta-sun" /><p className="eyebrow">Your next chapter starts with one step</p><h2>Ready to improve<br /><em>your resume?</em></h2><Link className="button button-light" to="/analyze">Analyze My Resume <span aria-hidden="true">↗</span></Link></div></section>
}

export default CTA
