import React, {useState} from 'react'
import api from '../api'

export default function Lending(){
  const [amount,setAmount]=useState('')
  const [income,setIncome]=useState('')
  const [res,setRes]=useState(null)
  async function apply(e){
    e.preventDefault()
    const r = await api.post('/lending/apply',{amount,income})
    setRes(r.data)
  }
  return (
    <div>
      <h2>Digital Lending</h2>
      <div className="card" style={{marginTop:12}}>
        <form onSubmit={apply} style={{display:'flex',flexDirection:'column',gap:8}}>
          <input placeholder="Amount (INR)" value={amount} onChange={e=>setAmount(e.target.value)} />
          <input placeholder="Monthly income (INR)" value={income} onChange={e=>setIncome(e.target.value)} />
          <button>Apply</button>
        </form>
        {res && <pre>{JSON.stringify(res,null,2)}</pre>}
      </div>
    </div>
  )
}
