import './index.css'
import Navbar from './components/Navbar'
import Hero from './components/Hero'
import Topics from './components/Topics'
import HowItWorks from './components/HowItWorks'
import Features from './components/Features'
import FAQ from './components/FAQ'
import CTA from './components/CTA'
import Footer from './components/Footer'

function App() {
  return (
    <div className="min-h-screen bg-surface-950 text-surface-200">
      <Navbar />
      <Hero />
      <Topics />
      <HowItWorks />
      <Features />
      <FAQ />
      <CTA />
      <Footer />
    </div>
  )
}

export default App
