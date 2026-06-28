import inspect
from hindsight_client import HindsightClient

print('HindsightClient init sig:', inspect.signature(HindsightClient.__init__))
print('Methods:', [name for name in dir(HindsightClient) if not name.startswith('_')])
print('Source init:')
print(inspect.getsource(HindsightClient.__init__))
