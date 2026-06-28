import React, { useState } from 'react'
import { postChat } from '../api'

export default function Chat({ businessId }: { businessId?: string | null }) {
  const [q, setQ] = useState('')
  const [res, setRes] = useState<any>(null)
  const [loading, setLoading] = useState(false)
  const [status, setStatus] = useState('')

  const submit = async (e: React.FormEvent) => {
    e.preventDefault()
    if (!q.trim()) {
      setStatus('Enter a question before asking the assistant.')
      return
    }
    if (!businessId) {
      setRes({ error: 'Create or select a business before asking for strategy help.' })
      setStatus('Create or select a business first so the assistant can use the right context.')
      return
    }

    setLoading(true)
    setStatus('')
    setRes(null)
    try {
      const r = await postChat({ question: q, business_id: businessId })
      setRes(r)
    } catch (err) {
      setRes({ error: 'Request failed' })
      setStatus('The assistant could not answer right now. Please try again.')
    } finally {
      setLoading(false)
    }
  }

  return (
    <section className="page-card">
      <div className="page-head">
        <div>
          <h2>AI Copilot conversation</h2>
          <p>Ask for strategy guidance, experiments, or growth ideas.</p>
        </div>
      </div>

      <form onSubmit={submit}>
        <label>What do you want to explore?</label>
        <textarea value={q} onChange={(e) => setQ(e.target.value)} rows={5} placeholder="Ask about pricing, churn, onboarding, retention, or MRR growth..." />
        <div className="chat-actions">
          <button type="submit" disabled={loading}>{loading ? 'Thinking…' : 'Ask assistant'}</button>
          {status ? <div className="status-pill compact">{status}</div> : null}
        </div>
      </form>

      <div className="response-card">
        {!businessId ? (
          <div className="empty-state">Select or create a business before asking a question.</div>
        ) : loading ? (
          <div className="loading">Crafting your response with the latest context…</div>
        ) : res ? (
          <div>
            <h3>Recommendations</h3>
            <pre>{res.recommendations || res.error || 'No response available.'}</pre>
            {res.analysis ? <><h3 style={{ marginTop: 12 }}>Analysis</h3><pre>{res.analysis}</pre></> : null}
            {res.next_action ? <><h3 style={{ marginTop: 12 }}>Next action</h3><pre>{res.next_action}</pre></> : null}
          </div>
        ) : (
          <div className="empty-state">Your answer will appear here after the assistant responds.</div>
        )}
      </div>
    </section>
  )
}
