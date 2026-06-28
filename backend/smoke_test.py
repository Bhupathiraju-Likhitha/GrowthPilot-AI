import json
import urllib.request

base = 'http://127.0.0.1:8000'


def call(path, method='GET', payload=None):
    data = None
    headers = {}
    if payload is not None:
        data = json.dumps(payload).encode('utf-8')
        headers['Content-Type'] = 'application/json'
    req = urllib.request.Request(base + path, data=data, headers=headers, method=method)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return resp.read().decode('utf-8')


print('BUSINESS_OK', call('/business', 'POST', {
    'name': 'Acme Inc',
    'industry': 'SaaS',
    'stage': 'Growth',
    'monthly_revenue': 100000,
    'marketing_budget': 10000,
    'goal': 'Increase MRR'
}))
print('DASHBOARD_OK', call('/dashboard'))
print('CHAT_OK', call('/chat', 'POST', {'question': 'How to grow MRR by 20% next quarter?'}))
print('TIMELINE_OK', call('/timeline'))
