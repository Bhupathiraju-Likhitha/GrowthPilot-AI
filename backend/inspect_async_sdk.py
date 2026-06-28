import inspect
from hindsight_client.hindsight_client import Hindsight

for name in ['aretain', 'arecall', 'areflect', 'alist_memories']:
    method = getattr(Hindsight, name, None)
    print(name, '->', method)
    if method:
        print(inspect.signature(method))
