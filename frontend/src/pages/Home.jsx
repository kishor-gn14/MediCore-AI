import { useState, useEffect } from 'react'
import { Link } from 'react-router-dom'
import { getHealth, getPatients, getDoctors, getAppointments } from '../api/medical'

const STATS_CONFIG = [
  { key: 'patients',     label: 'Total Patients',     color: '#1a5cff', icon: '👥' },
  { key: 'doctors',      label: 'Active Doctors',     color: '#0891b2', icon: '🩺' },
  { key: 'appointments', label: 'Appointments Today', color: '#16a34a', icon: '📅' },
  { key: 'departments',  label: 'Departments',        color: '#d97706', icon: '🏥' },
]

const FEATURES = [
  { to: '/patients',     title: 'Patient Records',    color: '#1a5cff', bg: '#eff6ff',
    desc: 'Search and manage patient demographics, allergies, and chronic conditions.',
    icon: <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round"><path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/></svg> },
  { to: '/doctors',      title: 'Doctor Directory',   color: '#0891b2', bg: '#e0f7fa',
    desc: 'Find specialists by department, check availability and consultation fees.',
    icon: <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round"><path d="M22 12h-4l-3 9L9 3l-3 9H2"/></svg> },
  { to: '/appointments', title: 'Appointments',       color: '#16a34a', bg: '#f0fdf4',
    desc: 'Track scheduled, completed, and upcoming patient appointments.',
    icon: <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round"><rect x="3" y="4" width="18" height="18" rx="2" ry="2"/><line x1="16" y1="2" x2="16" y2="6"/><line x1="8" y1="2" x2="8" y2="6"/><line x1="3" y1="10" x2="21" y2="10"/></svg> },
  { to: '/records',      title: 'Medical Records',    color: '#7c3aed', bg: '#f5f3ff',
    desc: 'Access diagnoses, prescriptions, lab results, and vitals for any patient.',
    icon: <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/><line x1="16" y1="13" x2="8" y2="13"/><line x1="16" y1="17" x2="8" y2="17"/></svg> },
]

export default function Home() {
  const [stats, setStats] = useState({ patients: 0, doctors: 0, appointments: 0, departments: 0 })
  const [status, setStatus] = useState(null)

  useEffect(() => {
    Promise.all([getPatients(), getDoctors(), getAppointments(), getHealth()])
      .then(([p, d, a, h]) => {
        const depts = new Set(d.map(doc => doc.department)).size
        setStats({ patients: p.length, doctors: d.length,
                   appointments: a.filter(ap => ap.status === 'scheduled').length,
                   departments: depts })
        setStatus(h)
      }).catch(() => {})
  }, [])

  return (
    <div>
      {/* Hero */}
      <section style={{
        background: 'linear-gradient(135deg, #0f172a 0%, #1e293b 50%, #0c1a3d 100%)',
        padding: '5rem 1.5rem 4rem', position: 'relative', overflow: 'hidden'
      }}>
        <div style={{
          position: 'absolute', top: -60, right: -60, width: 320, height: 320,
          borderRadius: '50%', border: '1px solid rgba(26,92,255,0.15)', pointerEvents: 'none'
        }}/>
        <div style={{
          position: 'absolute', top: -20, right: -20, width: 200, height: 200,
          borderRadius: '50%', border: '1px solid rgba(26,92,255,0.1)', pointerEvents: 'none'
        }}/>

        <div style={{ maxWidth: 1100, margin: '0 auto', position: 'relative' }}>
          <div style={{
            display: 'inline-flex', alignItems: 'center', gap: 8,
            background: 'rgba(26,92,255,0.12)', border: '1px solid rgba(26,92,255,0.25)',
            borderRadius: 99, padding: '5px 14px', marginBottom: '1.5rem'
          }}>
            <span style={{ width: 7, height: 7, borderRadius: '50%', background: '#22c55e' }}/>
            <span style={{ color: '#93c5fd', fontSize: 13, fontWeight: 500 }}>
              {status ? `AI Index: ${status.index_chunks} medical knowledge chunks` : 'Agentic AI — LangGraph + Hybrid RAG'}
            </span>
          </div>

          <h1 style={{
            fontFamily: 'Sora, sans-serif', fontWeight: 700,
            fontSize: 'clamp(30px, 5vw, 50px)',
            color: '#fff', lineHeight: 1.15, marginBottom: '1.2rem', maxWidth: 580
          }}>
            Intelligent medical assistance, <span style={{ color: '#1a5cff' }}>powered by AI</span>
          </h1>
          <p style={{
            color: 'rgba(255,255,255,0.55)', fontSize: 17,
            maxWidth: 480, marginBottom: '2rem', lineHeight: 1.65
          }}>
            RAG-based clinical knowledge retrieval, patient record management, and a medical AI chatbot with hallucination detection — built for modern healthcare.
          </p>
          <div style={{ display: 'flex', gap: 12, flexWrap: 'wrap' }}>
            <Link to="/patients" className="btn-primary" style={{ fontSize: 15, padding: '12px 28px' }}>
              View Patients
            </Link>
            <Link to="/doctors" className="btn-ghost" style={{
              fontSize: 15, padding: '12px 28px',
              color: 'rgba(255,255,255,0.7)', borderColor: 'rgba(255,255,255,0.15)'
            }}>
              Find Doctors
            </Link>
          </div>

          {/* Stats */}
          <div style={{ display: 'flex', gap: '3rem', marginTop: '3.5rem', flexWrap: 'wrap' }}>
            {STATS_CONFIG.map(s => (
              <div key={s.key}>
                <div style={{
                  fontFamily: 'Sora, sans-serif', fontSize: 30,
                  fontWeight: 700, color: '#fff'
                }}>{stats[s.key]}</div>
                <div style={{ fontSize: 13, color: 'rgba(255,255,255,0.4)', marginTop: 2 }}>
                  {s.label}
                </div>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* Features */}
      <section style={{ padding: '3.5rem 1.5rem' }}>
        <div style={{ maxWidth: 1100, margin: '0 auto' }}>
          <h2 style={{ fontSize: 24, fontWeight: 700, marginBottom: '0.4rem' }}>
            Everything your clinic needs
          </h2>
          <p style={{ color: '#475569', marginBottom: '2rem' }}>
            AI-powered tools for patients, doctors, and administrators.
          </p>
          <div style={{
            display: 'grid',
            gridTemplateColumns: 'repeat(auto-fill, minmax(240px, 1fr))',
            gap: '1.1rem'
          }}>
            {FEATURES.map(f => (
              <Link key={f.to} to={f.to} className="card fade-up" style={{
                display: 'block', transition: 'box-shadow 0.2s, transform 0.2s'
              }}
              onMouseEnter={e => { e.currentTarget.style.boxShadow = '0 8px 28px rgba(0,0,0,0.10)'; e.currentTarget.style.transform = 'translateY(-2px)' }}
              onMouseLeave={e => { e.currentTarget.style.boxShadow = ''; e.currentTarget.style.transform = '' }}
              >
                <div style={{
                  width: 42, height: 42, borderRadius: 10,
                  background: f.bg, color: f.color,
                  display: 'flex', alignItems: 'center', justifyContent: 'center',
                  marginBottom: '1rem'
                }}>{f.icon}</div>
                <h3 style={{ fontSize: 16, fontWeight: 600, marginBottom: 6 }}>{f.title}</h3>
                <p style={{ color: '#475569', fontSize: 13.5, lineHeight: 1.6 }}>{f.desc}</p>
              </Link>
            ))}
          </div>
        </div>
      </section>
    </div>
  )
}