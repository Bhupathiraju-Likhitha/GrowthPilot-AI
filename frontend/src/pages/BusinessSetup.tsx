import React, { useState } from 'react'
import { postBusiness } from '../api'

export default function BusinessSetup({ businesses, selectedBusinessId, onBusinessCreated }: { businesses: any[]; selectedBusinessId: string | null; onBusinessCreated: (business: any) => void }) {
  const [form, setForm] = useState({ name: '', industry: '', stage: '', monthly_revenue: '', marketing_budget: '', goal: '', competitor: '' })
  const [status, setStatus] = useState('')

  const submit = async (e: React.FormEvent) => {
    e.preventDefault()
    const payload = {
      name: form.name,
      industry: form.industry,
      stage: form.stage,
      monthly_revenue: form.monthly_revenue ? Number(form.monthly_revenue) : undefined,
      marketing_budget: form.marketing_budget ? Number(form.marketing_budget) : undefined,
      goal: form.goal,
      competitor: form.competitor,
    }
    try {
      const business = await postBusiness(payload)
      onBusinessCreated(business)
      setStatus('Profile saved successfully.')
      setForm({ name: '', industry: '', stage: '', monthly_revenue: '', marketing_budget: '', goal: '', competitor: '' })
    } catch (err) {
      setStatus('Could not save the profile right now.')
    }
  }

  return (
    <section className="page-card">
      <div className="page-head">
        <div>
          <h2>Shape your growth profile</h2>
          <p>Share the essentials so the assistant can tailor every insight.</p>
        </div>
      </div>

      <div className="grid-2">
        <form onSubmit={submit}>
          <div className="form-grid">
            <label>Business Name<input value={form.name} onChange={(e) => setForm({ ...form, name: e.target.value })} /></label>
            <label>Industry<input value={form.industry} onChange={(e) => setForm({ ...form, industry: e.target.value })} /></label>
            <label>Stage<input value={form.stage} onChange={(e) => setForm({ ...form, stage: e.target.value })} /></label>
            <label>Monthly Revenue<input value={form.monthly_revenue} onChange={(e) => setForm({ ...form, monthly_revenue: e.target.value })} /></label>
            <label>Marketing Budget<input value={form.marketing_budget} onChange={(e) => setForm({ ...form, marketing_budget: e.target.value })} /></label>
            <label>Business Goal<input value={form.goal} onChange={(e) => setForm({ ...form, goal: e.target.value })} /></label>
          </div>
          <label style={{ marginTop: 14 }}>Competitor (optional)<input value={form.competitor} onChange={(e) => setForm({ ...form, competitor: e.target.value })} /></label>
          <button type="submit" style={{ marginTop: 16 }}>Save profile</button>
          {status ? <div className="status-pill">{status}</div> : null}
        </form>

        <div className="response-card">
          <h3>Your business roster</h3>
          {businesses.length === 0 ? (
            <p>No businesses created yet. Save one to start isolating memory and chat context.</p>
          ) : (
            <ul className="business-list">
              {businesses.map((business) => (
                <li key={business.business_id} className={business.business_id === selectedBusinessId ? 'active-business' : ''}>
                  <strong>{business.name}</strong>
                  <p>{business.industry || 'Industry unknown'}</p>
                </li>
              ))}
            </ul>
          )}
          <p>Each business stores its own chat history, timeline entries, and dashboard signals.</p>
        </div>
      </div>
    </section>
  )
}
