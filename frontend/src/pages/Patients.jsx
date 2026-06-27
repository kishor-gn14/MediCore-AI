import { useState, useEffect } from 'react'
import { getPatients, getPatient } from '../api/medical'

function PatientCard({ p }) {
  const age = Math.floor((new Date() - new Date(p.date_of_birth)) / 31557600000)
  return (
    <div className="card fade-up">
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', marginBottom: 12 }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: 12 }}>
          <div style={{
            width: 44, height: 44, borderRadius: '50%',
            background: p.gender === 'Male' ? '#eff6ff' : '#fdf4ff',
            color: p.gender === 'Male' ? '#1e40af' : '#7e22ce',
            display: 'flex', alignItems: 'center', justifyContent: 'center',
            fontWeight: 600, fontSize: 15, fontFamily: 'Sora, sans-serif'
          }}>
            {p.full_name.split(' ').map(n => n[0]).join('').slice(0,2)}
          </div>
          <div>
            <div style={{ fontWeight: 600, fontSize: 15 }}>{p.full_name}</div>
            <div style={{ fontSize: 12, color: '#94a3b8' }}>{p.patient_id}</div>
          </div>
        </div>
        <span className={`badge badge-${p.gender?.toLowerCase()}`}>{p.gender}</span>
      </div>

      <div style={{
        display: 'grid', gridTemplateColumns: '1fr 1fr',
        gap: 8, padding: '10px 0',
        borderTop: '1px solid #f1f5f9', borderBottom: '1px solid #f1f5f9',
        marginBottom: 10
      }}>
        {[
          ['Age',         `${age} years`],
          ['Blood Group', p.blood_group],
          ['Phone',       p.phone],
          ['DOB',         p.date_of_birth],
        ].map(([k, v]) => (
          <div key={k}>
            <div style={{ fontSize: 11, color: '#94a3b8', marginBottom: 2 }}>{k}</div>
            <div style={{ fontSize: 13, fontWeight: 500 }}>{v}</div>
          </div>
        ))}
      </div>

      {p.allergies && p.allergies !== 'None' && (
        <div style={{
          padding: '6px 10px', borderRadius: 8,
          background: '#fef2f2', marginBottom: 8
        }}>
          <span style={{ fontSize: 12, color: '#991b1b', fontWeight: 500 }}>
            ⚠️ Allergies: {p.allergies}
          </span>
        </div>
      )}
      {p.chronic_conditions && p.chronic_conditions !== 'None' && (
        <div style={{ fontSize: 12, color: '#64748b' }}>
          <span style={{ fontWeight: 500 }}>Conditions:</span> {p.chronic_conditions}
        </div>
      )}
    </div>
  )
}

export default function Patients() {
  const [all, setAll]           = useState([])
  const [filtered, setFiltered] = useState([])
  const [search, setSearch]     = useState('')
  const [loading, setLoading]   = useState(true)

  useEffect(() => {
    getPatients().then(data => { setAll(data); setFiltered(data); setLoading(false) })
      .catch(() => setLoading(false))
  }, [])

  useEffect(() => {
    if (!search.trim()) { setFiltered(all); return }
    const q = search.toLowerCase()
    setFiltered(all.filter(p =>
      p.full_name.toLowerCase().includes(q) ||
      p.patient_id.toLowerCase().includes(q) ||
      (p.chronic_conditions || '').toLowerCase().includes(q)
    ))
  }, [search, all])

  return (
    <div className="page-wrap">
      <h1 className="page-title">Patients</h1>
      <p className="page-sub">Search and browse registered patient records.</p>

      <div className="card" style={{ marginBottom: '1.5rem' }}>
        <input className="input-field"
          placeholder="Search by name, patient ID, or condition..."
          value={search} onChange={e => setSearch(e.target.value)} />
      </div>

      {loading ? (
        <div className="empty-state"><p>Loading patients...</p></div>
      ) : filtered.length === 0 ? (
        <div className="empty-state">
          <p>No patients found{search ? ` for "${search}"` : ''}.</p>
        </div>
      ) : (
        <>
          <p style={{ fontSize: 13, color: '#94a3b8', marginBottom: '1rem' }}>
            Showing {filtered.length} patient{filtered.length !== 1 ? 's' : ''}
          </p>
          <div style={{
            display: 'grid',
            gridTemplateColumns: 'repeat(auto-fill, minmax(320px, 1fr))',
            gap: '1.1rem'
          }}>
            {filtered.map(p => <PatientCard key={p.patient_id} p={p} />)}
          </div>
        </>
      )}
    </div>
  )
}