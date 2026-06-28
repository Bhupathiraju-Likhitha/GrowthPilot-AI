import React, { useEffect, useState } from 'react'
import { getTimeline } from '../api'

export default function Timeline({ businessId }: { businessId?: string | null }) {
  const [items, setItems] = useState<any[]>([])

  useEffect(() => {
    if (!businessId) {
      setItems([])
      return
    }
    getTimeline(businessId).then(setItems).catch(() => setItems([]))
  }, [businessId])

  return (
    <section className="page-card">
      <div className="page-head">
        <div>
          <h2>Memory timeline</h2>
          <p>Every important signal, preserved in a flowing history.</p>
        </div>
      </div>

      {items.length === 0 ? (
        <div className="empty-state">No timeline entries yet. Start by saving a profile and asking the assistant a question.</div>
      ) : (
        items.map((it) => (
          <div key={it.id} className="timeline-card">
            <strong>{it.title}</strong>
            <div style={{ marginTop: 8 }}>{it.description}</div>
            <div className="memory-meta">{it.timestamp}</div>
          </div>
        ))
      )}
    </section>
  )
}
