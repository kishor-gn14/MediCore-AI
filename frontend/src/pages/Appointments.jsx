import { useState, useEffect } from 'react'
import { getAppointments } from '../api/medical'

const STATUS_STYLE = {
  scheduled: { bg: '#eff6ff', color: '#1e40af', label: 'Scheduled' },
  completed:  { bg: '#f0fdf4', color: '#166534', label: 'Completed'  },
  cancelled:  { bg: '#fef2f2', color: '#991b1b', label: 'Cancelled'  },
}

export default function Appointments() {
  const [all, setAll]           = useState([])
  const [filtered, setFiltered] = useState([])
  const [search, setSearch]     = useState('')
  const [status, setStatus]     = useState('')
  const [loading, setLoading]   = useState(true)

  useEffect(() => {
    getAppointments().then(data => { setAll(data); setFiltered(data); setLoading(false) })
      .catch(() => setLoading(false))
  }, [])

  useEffect(() => {
    let res = all
    if (search.trim()) {
      const q = search.toLowerCase()
      res = res.filter(a =>
        a.patient_name.toLowerCase().includes(q) ||
        a.doctor_name.toLowerCase().includes(q) ||
        a.department.toLowerCase().includes(q) ||
        a.appointment_id.toLowerCase().includes(q)
      )
    }
    if (status) res = res.filter(a => a.status === status)
    setFiltered(res)
  }, [search, status, all])

  const counts = {
    scheduled: all.filter(a => a.status === 'scheduled').length,
    completed:  all.filter(a => a.status === 'completed').length,
    cancelled:  all.filter(a => a.status === 'cancelled').length,
  }

  return (
    <div className="page-wrap">
      <h1 className="page-title">Appointments</h1>
      <p className="page-sub">Track all scheduled and past appointments.</p>

      {/* Summary */}
      <div style={{
        display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(140px, 1fr))',
        gap: 12, marginBottom: '1.5rem'
      }}>
        {Object.entries(counts).map(([s, n]) => {
          const st = STATUS_STYLE[s]
          return (
            <div key={s} style={{
              background: st.bg, borderRadius: 12, padding: '14px 18px'
            }}>
              <div style={{ fontSize: 12, color: st.color, fontWeight: 500, marginBottom: 4 }}>
                {st.label}
              </div>
              <div style={{ fontSize: 26, fontWeight: 700, fontFamily: 'Sora, sans-serif',
                            color: st.color }}>{n}</div>
            </div>
          )
        })}
        <div style={{ background: '#f8fafc', borderRadius: 12, padding: '14px 18px' }}>
          <div style={{ fontSize: 12, color: '#64748b', fontWeight: 500, marginBottom: 4 }}>Total</div>
          <div style={{ fontSize: 26, fontWeight: 700, fontFamily: 'Sora, sans-serif' }}>{all.length}</div>
        </div>
      </div>

      {/* Filters */}
      <div className="card" style={{ marginBottom: '1.5rem' }}>
        <div style={{ display: 'flex', gap: 10, flexWrap: 'wrap' }}>
          <input className="input-field"
            placeholder="Search patient, doctor, department..."
            value={search} onChange={e => setSearch(e.target.value)}
            style={{ flex: 2, minWidth: 200 }} />
          <select className="input-field" value={status}
            onChange={e => setStatus(e.target.value)}
            style={{ flex: 1, minWidth: 140 }}>
            <option value="">All Status</option>
            <option value="scheduled">Scheduled</option>
            <option value="completed">Completed</option>
            <option value="cancelled">Cancelled</option>
          </select>
        </div>
      </div>

      {loading ? (
        <div className="empty-state"><p>Loading appointments...</p></div>
      ) : filtered.length === 0 ? (
        <div className="empty-state"><p>No appointments found.</p></div>
      ) : (
        <div style={{ display: 'flex', flexDirection: 'column', gap: '0.85rem' }}>
          {filtered.map(a => {
            const st = STATUS_STYLE[a.status] || STATUS_STYLE.scheduled
            return (
              <div key={a.appointment_id} className="card fade-up" style={{ padding: '1rem 1.25rem' }}>
                <div style={{ display: 'flex', justifyContent: 'space-between',
                              alignItems: 'flex-start', flexWrap: 'wrap', gap: 8 }}>
                  <div>
                    <div style={{ display: 'flex', alignItems: 'center', gap: 8, marginBottom: 4 }}>
                      <span style={{ fontSize: 12, color: '#94a3b8' }}>{a.appointment_id}</span>
                      <span className="badge" style={{ background: st.bg, color: st.color }}>
                        {st.label}
                      </span>
                    </div>
                    <div style={{ fontWeight: 600, fontSize: 15 }}>{a.patient_name}</div>
                    <div style={{ fontSize: 13, color: '#64748b' }}>
                      Dr. {a.doctor_name} · {a.department}
                    </div>
                  </div>
                  <div style={{ textAlign: 'right' }}>
                    <div style={{ fontWeight: 600, fontSize: 14 }}>{a.appointment_date}</div>
                    <div style={{ fontSize: 13, color: '#64748b' }}>
                      {a.appointment_time ? String(a.appointment_time).slice(0,5) : ''}
                    </div>
                  </div>
                </div>
                {a.reason && (
                  <div style={{ marginTop: 8, fontSize: 13, color: '#475569',
                                padding: '6px 10px', background: '#f8fafc',
                                borderRadius: 8, borderLeft: '3px solid #e2e8f0' }}>
                    {a.reason}
                  </div>
                )}
                {a.notes && (
                  <div style={{ marginTop: 6, fontSize: 12, color: '#94a3b8' }}>
                    Note: {a.notes}
                  </div>
                )}
              </div>
            )
          })}
        </div>
      )}
    </div>
  )
}