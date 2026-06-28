import React, { useEffect, useState } from 'react'
import { BrowserRouter, NavLink, Route, Routes } from 'react-router-dom'
import BusinessSetup from './pages/BusinessSetup'
import Dashboard from './pages/Dashboard'
import Chat from './pages/Chat'
import Timeline from './pages/Timeline'
import { getBusinesses } from './api'

const navItems = [
  { to: '/', label: 'Dashboard' },
  { to: '/setup', label: 'Business Setup' },
  { to: '/chat', label: 'AI Chat' },
  { to: '/timeline', label: 'Timeline' },
]

export default function App() {
  const [businesses, setBusinesses] = useState<any[]>([])
  const [selectedBusinessId, setSelectedBusinessId] = useState<string | null>(null)

  useEffect(() => {
    getBusinesses()
      .then((list) => {
        setBusinesses(list)
        if (list.length > 0) {
          setSelectedBusinessId((current) => current || list[0].business_id)
        }
      })
      .catch(() => setBusinesses([]))
  }, [])

  const activeBusiness = businesses.find((item) => item.business_id === selectedBusinessId) || businesses[0] || null

  const handleBusinessCreated = (business: any) => {
    setBusinesses((prev) => [business, ...prev.filter((item) => item.business_id !== business.business_id)])
    setSelectedBusinessId(business.business_id)
  }

  return (
    <BrowserRouter>
      <div className="app-shell">
        <div className="ambient ambient-one" />
        <div className="ambient ambient-two" />
        <header className="hero-bar">
          <div className="brand-block">
            <div className="logo-mark">GP</div>
            <div>
              <p className="eyebrow">GrowthPilot AI</p>
              <h1>Turn strategy into momentum.</h1>
            </div>
          </div>
          <div className="header-actions">
            <div className="header-panel">
              {businesses.length > 0 ? (
                <label className="business-select">
                  <span>Active business</span>
                  <select value={selectedBusinessId ?? ''} onChange={(e) => setSelectedBusinessId(e.target.value)}>
                    {businesses.map((business) => (
                      <option key={business.business_id} value={business.business_id}>
                        {business.name}
                      </option>
                    ))}
                  </select>
                </label>
              ) : (
                <div className="business-hint">Create a business to start isolating memory per brand.</div>
              )}
            </div>
            <nav className="nav">
              {navItems.map((item) => (
                <NavLink key={item.to} to={item.to} className={({ isActive }) => `nav-link${isActive ? ' active' : ''}`}>
                  {item.label}
                </NavLink>
              ))}
            </nav>
          </div>
        </header>
        <main className="main-content">
          <Routes>
            <Route path="/" element={<Dashboard businessId={selectedBusinessId} businessName={activeBusiness?.name} />} />
            <Route path="/setup" element={<BusinessSetup businesses={businesses} selectedBusinessId={selectedBusinessId} onBusinessCreated={handleBusinessCreated} />} />
            <Route path="/chat" element={<Chat businessId={selectedBusinessId} />} />
            <Route path="/timeline" element={<Timeline businessId={selectedBusinessId} />} />
          </Routes>
        </main>
      </div>
    </BrowserRouter>
  )
}
