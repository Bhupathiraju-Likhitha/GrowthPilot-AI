import React, { useEffect, useState } from 'react'
import { getDashboard } from '../api'

const money = (value: number | null | undefined) =>
  typeof value === 'number'
    ? new Intl.NumberFormat('en-US', { style: 'currency', currency: 'USD', maximumFractionDigits: 0 }).format(value)
    : '—'

export default function Dashboard({ businessId, businessName }: { businessId?: string | null; businessName?: string | null }) {
  const [data, setData] = useState<any>(null)

  useEffect(() => {
    if (!businessId) {
      setData(null)
      return
    }
    getDashboard(businessId).then(setData).catch(() => setData(null))
  }, [businessId])

  if (!businessId) {
    return (
      <section className="page-card">
        <div className="page-head">
          <div>
            <h2>Strategic command center</h2>
            <p>Select a business to see identified growth signals.</p>
          </div>
        </div>
        <div className="empty-state">No business selected yet. Create one on the business setup page.</div>
      </section>
    )
  }

  if (!data) {
    return (
      <section className="page-card">
        <div className="page-head">
          <div>
            <h2>Strategic command center</h2>
            <p>Loading your growth signals...</p>
          </div>
        </div>
        <div className="loading">Preparing your dashboard experience.</div>
      </section>
    )
  }

  return (
    <section className="page-card">
      <div className="page-head">
        <div>
          <h2>Strategic command center</h2>
          <p>Your growth story, distilled into a live view.</p>
        </div>
        <div className="status-pill">● Live insights</div>
      </div>

      <div className="grid-2">
        <div className="response-card">
          <h3>{data.business_name || 'No business profile yet'}</h3>
          <p>{data.goal || 'Set a goal to unlock sharper guidance.'}</p>
          <div className="stat-grid">
            <div className="stat-card">
              <strong>{money(data.monthly_revenue)}</strong>
              <span>Monthly revenue</span>
            </div>
            <div className="stat-card">
              <strong>{money(data.marketing_budget)}</strong>
              <span>Marketing budget</span>
            </div>
            <div className="stat-card">
              <strong>{data.memory_count ?? 0}</strong>
              <span>Stored memories</span>
            </div>
            <div className="stat-card">
              <strong>{data.last_recommendation ? 'Ready' : 'Pending'}</strong>
              <span>Latest recommendation</span>
            </div>
          </div>
        </div>

        <div className="response-card">
          <h3>Momentum snapshot</h3>
          <p>{data.last_recommendation || 'Ask the assistant for a fresh recommendation and it will appear here.'}</p>
        </div>
      </div>
    </section>
  )
}
