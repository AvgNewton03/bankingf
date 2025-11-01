import React from 'react'
import { NavLink } from 'react-router-dom'

export default function Sidebar(){
  return (
    <aside className="sidebar">
      <div style={{fontWeight:700,fontSize:18,marginBottom:12}}>Fintech Playground</div>
      <nav style={{display:'flex',flexDirection:'column',gap:8}}>
        <NavLink to="/dashboard">Dashboard</NavLink>
        <NavLink to="/payments">Payments</NavLink>
        <NavLink to="/lending">Lending</NavLink>
      </nav>
    </aside>
  )
}
