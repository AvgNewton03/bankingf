import React, {useEffect, useState} from 'react'
import api from '../api'

export default function Dashboard(){
  const [series,setSeries] = useState([])
  useEffect(()=>{
    api.get('/wealth').then(r=>setSeries(r.data)).catch(()=>{})
  },[])
  return (
    <div>
      <h2>Dashboard</h2>
      <div className="card" style={{marginTop:12}}>
        <div>Wealth chart sample (data points: {series.length})</div>
        <pre>{JSON.stringify(series,null,2)}</pre>
      </div>
    </div>
  )
}
