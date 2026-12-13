import { BrowserRouter, Route, Routes } from 'react-router-dom'
import Navbar from './components/Navbar'
import Hero from './components/Hero'
import Features from './components/Features'
import HowItWorks from './components/HowItWorks'
import AnalysisPreview from './components/AnalysisPreview'
import CTA from './components/CTA'
import Footer from './components/Footer'
import Analyze from './pages/Analyze'

function Home() {
  return <div className="app"><Navbar /><main><Hero /><Features /><HowItWorks /><AnalysisPreview /><CTA /></main><Footer /></div>
}

function App() {
  return <BrowserRouter><Routes><Route path="/" element={<Home />} /><Route path="/analyze" element={<Analyze />} /></Routes></BrowserRouter>
}

export default App;