import React, {useState} from 'react'
import api from '../api'

export default function Payments(){
  const [amount,setAmount]=useState('')
  const [result,setResult]=useState(null)
  async function pay(){
    const res = await api.post('/payments/stripe/create',{amount: Math.round(Number(amount))})
    setResult(res.data)
  }
  return (
    <div>
      <h2>Payments</h2>
      <div className="card" style={{marginTop:12}}>
        <input placeholder="Amount in paise (e.g. 10000 for ₹100)" value={amount} onChange={e=>setAmount(e.target.value)} />
        <button onClick={pay}>Create Stripe PaymentIntent (mock)</button>
        {result && <pre>{JSON.stringify(result,null,2)}</pre>}
      </div>
    </div>
  )
}
