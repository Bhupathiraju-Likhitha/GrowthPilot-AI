import axios from 'axios'

const API = axios.create({ baseURL: 'http://127.0.0.1:8000' })

export const postBusiness = (data: any) => API.post('/business', data).then(r => r.data)
export const getBusinesses = () => API.get('/businesses').then(r => r.data)
export const getDashboard = (businessId?: string) => API.get('/dashboard', { params: { business_id: businessId } }).then(r => r.data)
export const postChat = (payload: any) => API.post('/chat', payload).then(r => r.data)
export const getTimeline = (businessId?: string) => API.get('/timeline', { params: { business_id: businessId } }).then(r => r.data)
