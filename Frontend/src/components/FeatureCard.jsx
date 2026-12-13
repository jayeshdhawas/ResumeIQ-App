function FeatureCard({ number, icon, title, description }) {
  return (
    <article className="feature-card">
      <div className="feature-card-top"><span className="feature-icon">{icon}</span><span className="feature-number">{number}</span></div>
      <h3>{title}</h3>
      <p>{description}</p>
      <span className="card-arrow" aria-hidden="true">↗</span>
    </article>
  )
}

export default FeatureCard
