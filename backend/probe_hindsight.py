import os
import httpx
from dotenv import load_dotenv

load_dotenv()

url = os.getenv('HINDSIGHT_URL', 'https://api.hindsight.vectorize.io')
bank = os.getenv('HINDSIGHT_BANK_ID')
headers = {'Authorization': 'Bearer ' + os.getenv('HINDSIGHT_API_KEY', '')}
if bank:
    headers['X-Bank-Id'] = bank
    headers['Bank-Id'] = bank
    headers['X-Hindsight-Bank-Id'] = bank

try:
    r = httpx.get(url + '/business', headers=headers, verify=False, timeout=20.0)
    print('STATUS', r.status_code)
    print(r.text[:1000])
except Exception as e:
    print('ERROR', repr(e))
