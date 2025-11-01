import React, {useState} from 'react'
import api from '../api'
import { useNavigate } from 'react-router-dom'

export default function Register(){
  const [email,setEmail]=useState(''); const [password,setPassword]=useState('')
  const [msg,setMsg]=useState(null); const navigate = useNavigate()
  async function submit(e){
    e.preventDefault()
    try{
      await api.post('/auth/register',{email,password})
      setMsg('Registered. Please login.'); setTimeout(()=>navigate('/login'),1200)
    }catch(err){ setMsg('Registration failed') }
  }
  return (
    <div style={{maxWidth:400,margin:'40px auto'}} className="card">
      <h3>Register</h3>
      <form onSubmit={submit} style={{display:'flex',flexDirection:'column',gap:8}}>
        <input placeholder="Email" value={email} onChange={e=>setEmail(e.target.value)} />
        <input placeholder="Password" type="password" value={password} onChange={e=>setPassword(e.target.value)} />
        <button>Register</button>
        {msg && <div>{msg}</div>}
      </form>
    </div>
  )
}
