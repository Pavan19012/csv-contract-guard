
import './Navbar.css'

function Navbar() {
  return (
    <nav className="navbar">
      <div className="navbar-brand">
        <div className="brand-icon">C</div>
        <span>CSV Contract Guard</span>
      </div>

      <div className="navbar-right">
        <span className="status-dot"></span>
        <span>Smart CSV Data Validation</span>
      </div>
    </nav>
  )
}

export default Navbar
