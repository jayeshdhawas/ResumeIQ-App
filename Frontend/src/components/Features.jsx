import FeatureCard from './FeatureCard'

const features = [
  ['01', '✦', 'AI Resume Analysis', 'Get a clear, thoughtful read on what makes your experience memorable.'],
  ['02', '⌁', 'Skill Gap Detection', 'See the skills that will make the biggest difference for your next role.'],
  ['03', '◎', 'Semantic Job Matching', 'Go beyond keywords to understand how your story fits the opportunity.'],
  ['04', '↗', 'AI Recommendations', 'Turn every insight into a practical next step you can actually take.'],
]

function Features() {
  return (
    <section className="features section-shell" id="features">
      <div className="section-heading"><div><p className="eyebrow">Everything you need to move forward</p><h2>Clarity for your next <em>big move.</em></h2></div><p>Less guessing. More intentional applications, built around the value you already bring.</p></div>
      <div className="feature-grid">{features.map(([number, icon, title, description]) => <FeatureCard key={title} number={number} icon={icon} title={title} description={description} />)}</div>
    </section>
  )
}

export default Features
