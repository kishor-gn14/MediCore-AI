import { useState } from 'react'
import { getPatientRecords } from '../api/medical'

function VitalBadge({ label, value, unit, normal }) {
  return (
    <div style={{
      background: '#f8fafc', borderRadius: 8, padding: '8px 12px',
      border: '1px solid #e2e8f0', textAlign: 'center'
    }}>
      <div style={{ fontSize: 11, color: '#94a3b8', marginBottom: 3 }}>{label}</div>
      <div style={{ fontWeight: 700, fontSize: 16, color: '#0f172a' }}>{value}</div>
      {unit && <div style={{ fontSize: 11, color: '#94a3b8' }}>{unit}</div>}
    </div>
  )
}

function RecordCard({ r }) {
  const [expanded, setExpanded] = useState(false)
  const vitals = r.vitals || {}
  return (
    <div className="card fade-up">
      <div style={{ display: 'flex', justifyContent: 'space-between',
                    alignItems: 'flex-start', marginBottom: 12 }}>
        <div>
          <div style={{ fontSize: 12, color: '#94a3b8', marginBottom: 3 }}>
            {r.record_id} · Visit: {r.visit_date}
          </div>
          <div style={{ fontWeight: 600, fontSize: 15 }}>{r.diagnosis}</div>
          <div style={{ fontSize: 13, color: '#64748b' }}>
            Dr. {r.doctor_name} · {r.specialization}
          </div>
        </div>
        {r.follow_up_date && (
          <div style={{
            padding: '4px 10px', borderRadius: 8,
            background: '#eff6ff', color: '#1e40af',
            fontSize: 12, fontWeight: 500, textAlign: 'right'
          }}>
            Follow-up<br/>{r.follow_up_date}
          </div>
        )}
      </div>

      {/* Vitals */}
      {Object.keys(vitals).length > 0 && (
        <div style={{
          display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(80px, 1fr))',
          gap: 8, marginBottom: 12
        }}>
          {vitals.bp   && <VitalBadge label="Blood Pressure" value={vitals.bp} unit="mmHg" />}
          {vitals.hr   && <VitalBadge label="Heart Rate"     value={vitals.hr} unit="bpm" />}
          {vitals.temp && <VitalBadge label="Temperature"    value={vitals.temp} unit="°C" />}
          {vitals.spo2 && <VitalBadge label="SpO2"           value={`${vitals.spo2}%`} unit="" />}
          {vitals.weight && <VitalBadge label="Weight"       value={vitals.weight} unit="kg" />}
        </div>
      )}

      <div style={{
        padding: '10px 0', borderTop: '1px solid #f1f5f9',
        fontSize: 13, color: '#475569'
      }}>
        <strong style={{ color: '#0f172a' }}>Symptoms:</strong> {r.symptoms}
      </div>

      <button onClick={() => setExpanded(e => !e)} style={{
        background: 'none', border: 'none', color: '#1a5cff',
        fontSize: 13, fontWeight: 500, cursor: 'pointer',
        padding: '6px 0', fontFamily: 'Inter, sans-serif',
        display: 'flex', alignItems: 'center', gap: 4, marginTop: 4
      }}>
        {expanded ? 'Hide' : 'Show'} full details
        <svg width="12" height="12" viewBox="0 0 24 24" fill="none"
             stroke="currentColor" strokeWidth="2.5" strokeLinecap="round"
             style={{ transform: expanded ? 'rotate(180deg)' : 'none', transition: '0.2s' }}>
          <polyline points="6 9 12 15 18 9"/>
        </svg>
      </button>

      {expanded && (
        <div style={{ marginTop: 10, display: 'flex', flexDirection: 'column', gap: 8 }}>
          {r.prescription && (
            <div style={{
              padding: '10px 12px', background: '#f0fdf4',
              borderRadius: 8, borderLeft: '3px solid #16a34a'
            }}>
              <div style={{ fontSize: 11, color: '#166534', fontWeight: 600, marginBottom: 4 }}>
                PRESCRIPTION
              </div>
              <div style={{ fontSize: 13, color: '#15803d', lineHeight: 1.6 }}>{r.prescription}</div>
            </div>
          )}
          {r.lab_results && (
            <div style={{
              padding: '10px 12px', background: '#eff6ff',
              borderRadius: 8, borderLeft: '3px solid #1a5cff'
            }}>
              <div style={{ fontSize: 11, color: '#1e40af', fontWeight: 600, marginBottom: 4 }}>
                LAB RESULTS
              </div>
              <div style={{ fontSize: 13, color: '#1e40af', lineHeight: 1.6 }}>{r.lab_results}</div>
            </div>
          )}
          {r.notes && (
            <div style={{ fontSize: 13, color: '#64748b', padding: '6px 10px',
                          background: '#f8fafc', borderRadius: 8 }}>
              <strong>Notes:</strong> {r.notes}
            </div>
          )}
        </div>
      )}
    </div>
  )
}

export default function MedicalRecords() {
  const [patientId, setPatientId] = useState('')
  const [records, setRecords]     = useState([])
  const [loading, setLoading]     = useState(false)
  const [error, setError]         = useState('')
  const [searched, setSearched]   = useState(false)

  const search = async () => {
    if (!patientId.trim()) return
    setError(''); setRecords([]); setLoading(true); setSearched(true)
    try {
      const data = await getPatientRecords(patientId.trim().toUpperCase())
      setRecords(Array.isArray(data) ? data : [])
    } catch (e) { setError(e.message) }
    finally { setLoading(false) }
  }

  return (
    <div className="page-wrap">
      <h1 className="page-title">Medical Records</h1>
      <p className="page-sub">Enter a patient ID to view their complete medical history.</p>

      <div className="card" style={{ marginBottom: '1.5rem' }}>
        <div style={{ display: 'flex', gap: 10 }}>
          <input className="input-field"
            placeholder="Patient ID e.g. PAT-001"
            value={patientId} onChange={e => setPatientId(e.target.value)}
            onKeyDown={e => e.key === 'Enter' && search()} />
          <button className="btn-primary" onClick={search} disabled={loading} style={{ minWidth: 100 }}>
            {loading ? <span className="spinner"/> : 'Search'}
          </button>
        </div>
        {error && <p style={{ color: '#dc2626', fontSize: 13, marginTop: 8 }}>{error}</p>}
        <div style={{ marginTop: 12, display: 'flex', gap: 8, flexWrap: 'wrap' }}>
          {['PAT-001','PAT-002','PAT-003','PAT-006','PAT-007','PAT-008'].map(id => (
            <button key={id} onClick={() => { setPatientId(id); }}
              style={{
                padding: '4px 10px', borderRadius: 99,
                border: '1px solid #e2e8f0', background: '#f8fafc',
                fontSize: 12, color: '#475569', cursor: 'pointer',
                fontFamily: 'Inter, sans-serif'
              }}>
              {id}
            </button>
          ))}
        </div>
      </div>

      {records.length > 0 && (
        <>
          <p style={{ fontSize: 13, color: '#94a3b8', marginBottom: '1rem' }}>
            {records.length} visit record{records.length !== 1 ? 's' : ''} for {patientId.toUpperCase()}
          </p>
          <div style={{ display: 'flex', flexDirection: 'column', gap: '1rem' }}>
            {records.map(r => <RecordCard key={r.record_id} r={r} />)}
          </div>
        </>
      )}

      {searched && !loading && records.length === 0 && !error && (
        <div className="empty-state">
          <p>No records found for patient {patientId.toUpperCase()}.</p>
        </div>
      )}

      {!searched && (
        <div className="empty-state">
          <p>Enter a patient ID above to view their medical history, prescriptions, and lab results.</p>
        </div>
      )}
    </div>
  )
}