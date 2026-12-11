
import Navbar from './Navbar'
import UploadSection from './UploadSection'
import './App.css'

function App() {
  return (
    <div className="app">
      <Navbar />

      <main className="main-content">
        <UploadSection />
      </main>

      <footer className="footer">
        <p>CSV Contract Guard © 2026</p>
        <p>Built for better data quality.</p>
      </footer>
    </div>
  )
}

export default App
