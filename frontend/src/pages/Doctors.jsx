import { useState, useEffect } from 'react'
import { getDoctors } from '../api/medical'

const DEPT_COLORS = {
  'Cardiology':              { bg: '#fef2f2', color: '#991b1b' },
  'General Medicine':        { bg: '#f0fdf4', color: '#166534' },
  'Neurology':               { bg: '#fdf4ff', color: '#7e22ce' },
  'Obstetrics & Gynaecology':{ bg: '#fdf4ff', color: '#9d174d' },
  'Orthopaedics':            { bg: '#fff7ed', color: '#9a3412' },
  'Endocrinology':           { bg: '#fffbeb', color: '#92400e' },
  'Pulmonology':             { bg: '#eff6ff', color: '#1e40af' },
  'Paediatrics':             { bg: '#f0fdf4', color: '#166534' },
  'Nephrology':              { bg: '#f0f9ff', color: '#0c4a6e' },
  'Psychiatry':              { bg: '#fdf4ff', color: '#6b21a8' },
  'Gastroenterology':        { bg: '#fff7ed', color: '#7c2d12' },
  'Ophthalmology':           { bg: '#eff6ff', color: '#1e3a8a' },
}

function DoctorCard({ d }) {
  const tc = DEPT_COLORS[d.department] || { bg: '#f1f5f9', color: '#475569' }
  return (
    <div className="card fade-up">
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', marginBottom: 12 }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: 12 }}>
          <div style={{
            width: 46, height: 46, borderRadius: '50%',
            background: tc.bg, color: tc.color,
            display: 'flex', alignItems: 'center', justifyContent: 'center',
            fontWeight: 700, fontSize: 14, fontFamily: 'Sora, sans-serif'
          }}>
            {d.full_name.split(' ').map(n => n[0]).join('').slice(0,2)}
          </div>
          <div>
            <div style={{ fontWeight: 600, fontSize: 15 }}>Dr. {d.full_name}</div>
            <div style={{ fontSize: 12, color: '#94a3b8' }}>{d.doctor_id}</div>
          </div>
        </div>
        <span className="badge" style={{ background: tc.bg, color: tc.color }}>
          {d.specialization}
        </span>
      </div>

      <div style={{
        display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 8,
        padding: '10px 0', borderTop: '1px solid #f1f5f9',
        borderBottom: '1px solid #f1f5f9', marginBottom: 10
      }}>
        {[
          ['Department',   d.department],
          ['Experience',   `${d.experience_years} years`],
          ['Available',    d.available_days],
          ['Consult Fee',  `₹${Number(d.consultation_fee).toLocaleString('en-IN')}`],
        ].map(([k, v]) => (
          <div key={k}>
            <div style={{ fontSize: 11, color: '#94a3b8', marginBottom: 2 }}>{k}</div>
            <div style={{ fontSize: 13, fontWeight: 500 }}>{v}</div>
          </div>
        ))}
      </div>

      <div style={{ fontSize: 12, color: '#64748b' }}>{d.qualification}</div>
    </div>
  )
}

export default function Doctors() {
  const [all, setAll]           = useState([])
  const [filtered, setFiltered] = useState([])
  const [search, setSearch]     = useState('')
  const [dept, setDept]         = useState('')
  const [loading, setLoading]   = useState(true)

  useEffect(() => {
    getDoctors().then(data => { setAll(data); setFiltered(data); setLoading(false) })
      .catch(() => setLoading(false))
  }, [])

  const depts = [...new Set(all.map(d => d.department))].sort()

  useEffect(() => {
    let res = all
    if (search.trim()) {
      const q = search.toLowerCase()
      res = res.filter(d =>
        d.full_name.toLowerCase().includes(q) ||
        d.specialization.toLowerCase().includes(q) ||
        d.department.toLowerCase().includes(q)
      )
    }
    if (dept) res = res.filter(d => d.department === dept)
    setFiltered(res)
  }, [search, dept, all])

  return (
    <div className="page-wrap">
      <h1 className="page-title">Doctors</h1>
      <p className="page-sub">Browse our specialist team by department or name.</p>

      <div className="card" style={{ marginBottom: '1.5rem' }}>
        <div style={{ display: 'flex', gap: 10, flexWrap: 'wrap' }}>
          <input className="input-field"
            placeholder="Search by name or specialization..."
            value={search} onChange={e => setSearch(e.target.value)}
            style={{ flex: 2, minWidth: 200 }} />
          <select className="input-field" value={dept}
            onChange={e => setDept(e.target.value)}
            style={{ flex: 1, minWidth: 160 }}>
            <option value="">All Departments</option>
            {depts.map(d => <option key={d} value={d}>{d}</option>)}
          </select>
        </div>
      </div>

      {loading ? (
        <div className="empty-state"><p>Loading doctors...</p></div>
      ) : filtered.length === 0 ? (
        <div className="empty-state"><p>No doctors found.</p></div>
      ) : (
        <>
          <p style={{ fontSize: 13, color: '#94a3b8', marginBottom: '1rem' }}>
            {filtered.length} doctor{filtered.length !== 1 ? 's' : ''} found
          </p>
          <div style={{
            display: 'grid',
            gridTemplateColumns: 'repeat(auto-fill, minmax(320px, 1fr))',
            gap: '1.1rem'
          }}>
            {filtered.map(d => <DoctorCard key={d.doctor_id} d={d} />)}
          </div>
        </>
      )}
    </div>
  )
}