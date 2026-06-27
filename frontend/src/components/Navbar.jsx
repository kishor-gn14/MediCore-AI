import { NavLink } from 'react-router-dom'

const links = [
  { to: '/',             label: 'Dashboard'   },
  { to: '/patients',     label: 'Patients'    },
  { to: '/doctors',      label: 'Doctors'     },
  { to: '/appointments', label: 'Appointments'},
  { to: '/records',      label: 'Records'     },
]

export default function Navbar() {
  return (
    <header style={{
      background: '#0f172a',
      borderBottom: '1px solid rgba(255,255,255,0.07)',
      position: 'sticky', top: 0, zIndex: 100,
      boxShadow: '0 2px 12px rgba(0,0,0,0.2)'
    }}>
      <div style={{
        maxWidth: 1100, margin: '0 auto', padding: '0 1.5rem',
        height: 60, display: 'flex', alignItems: 'center', justifyContent: 'space-between'
      }}>
        <NavLink to="/" style={{ display: 'flex', alignItems: 'center', gap: 10 }}>
          <div style={{
            width: 34, height: 34, borderRadius: 8,
            background: '#1a5cff',
            display: 'flex', alignItems: 'center', justifyContent: 'center'
          }}>
            <svg width="18" height="18" viewBox="0 0 24 24" fill="none"
                 stroke="#fff" strokeWidth="2.2" strokeLinecap="round">
              <path d="M22 12h-4l-3 9L9 3l-3 9H2"/>
            </svg>
          </div>
          <span style={{
            fontFamily: 'Sora, sans-serif', fontWeight: 700,
            fontSize: 18, color: '#fff', letterSpacing: '-0.3px'
          }}>MediCore <span style={{ color: '#1a5cff' }}>AI</span></span>
        </NavLink>

        <nav style={{ display: 'flex', gap: 2 }}>
          {links.map(({ to, label }) => (
            <NavLink key={to} to={to} end={to === '/'} style={({ isActive }) => ({
              padding: '6px 13px', borderRadius: 8, fontSize: 13.5, fontWeight: 500,
              color: isActive ? '#fff' : 'rgba(255,255,255,0.5)',
              background: isActive ? 'rgba(26,92,255,0.25)' : 'transparent',
              transition: 'all 0.18s'
            })}>
              {label}
            </NavLink>
          ))}
        </nav>
      </div>
    </header>
  )
}