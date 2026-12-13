import { Link } from 'react-router-dom'

function Navbar() {
  return (
    <header className="navbar">
      <Link className="brand" to="/" aria-label="ResumeIQ home">
        <span className="brand-mark">R</span>
        <span>Resume<span className="brand-accent">IQ</span></span>
      </Link>
      <nav className="nav-links" aria-label="Main navigation">
        <a href="#features">Features</a>
        <a href="#how-it-works">How It Works</a>
        <a href="#about">About</a>
      </nav>
      <Link className="button button-small button-dark" to="/analyze">Get Started <span aria-hidden="true">↗</span></Link>
    </header>
  )
}

export default Navbar
