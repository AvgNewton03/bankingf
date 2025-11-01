import React from 'react'
import { Routes, Route, Navigate } from 'react-router-dom'
import Sidebar from './components/Sidebar'
import Dashboard from './pages/Dashboard'
import Payments from './pages/Payments'
import Lending from './pages/Lending'
import Login from './pages/Login'
import Register from './pages/Register'
import ProtectedRoute from './components/ProtectedRoute'

export default function App(){
  return (
    <div className="app-grid">
      <Sidebar />
      <main className="main-area">
        <Routes>
          <Route path="/" element={<Navigate to="/dashboard" replace />} />
          <Route path="/login" element={<Login/>} />
          <Route path="/register" element={<Register/>} />
          <Route path="/dashboard" element={<ProtectedRoute><Dashboard/></ProtectedRoute>} />
          <Route path="/payments" element={<ProtectedRoute><Payments/></ProtectedRoute>} />
          <Route path="/lending" element={<ProtectedRoute><Lending/></ProtectedRoute>} />
        </Routes>
      </main>
    </div>
  )
}
