const BASE = '/api'

async function request(path, options = {}) {
  const res = await fetch(`${BASE}${path}`, {
    headers: { 'Content-Type': 'application/json' }, ...options
  })
  if (!res.ok) {
    const err = await res.json().catch(() => ({ detail: 'Unknown error' }))
    throw new Error(err.detail || `HTTP ${res.status}`)
  }
  return res.json()
}

export const sendChat      = (message, sessionId) =>
  request('/chat', { method: 'POST', body: JSON.stringify({ message, session_id: sessionId }) })

export const getPatients   = ()          => request('/patients')
export const getPatient    = (id)        => request(`/patients/${id}`)
export const getPatientAppointments = (id) => request(`/patients/${id}/appointments`)
export const getPatientRecords      = (id) => request(`/patients/${id}/records`)

export const getDoctors    = ()          => request('/doctors')
export const getDoctor     = (id)        => request(`/doctors/${id}`)

export const getAppointments = ()        => request('/appointments')

export const retrieve      = (query, category, topK = 3) =>
  request('/retrieve', { method: 'POST',
    body: JSON.stringify({ query, category: category || null, top_k: topK }) })

export const getHealth     = ()          => request('/health')