import { BrowserRouter, Routes, Route } from 'react-router-dom'
import Layout from './components/Layout'
import Home           from './pages/Home'
import Patients       from './pages/Patients'
import Doctors        from './pages/Doctors'
import Appointments   from './pages/Appointments'
import MedicalRecords from './pages/MedicalRecords'

export default function App() {
  return (
    <BrowserRouter>
      <Layout>
        <Routes>
          <Route path="/"             element={<Home />}           />
          <Route path="/patients"     element={<Patients />}       />
          <Route path="/doctors"      element={<Doctors />}        />
          <Route path="/appointments" element={<Appointments />}   />
          <Route path="/records"      element={<MedicalRecords />} />
        </Routes>
      </Layout>
    </BrowserRouter>
  )
}