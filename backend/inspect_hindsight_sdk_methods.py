import inspect
import hindsight_client.hindsight_client as hc

for name in ['retain', 'recall', 'reflect', 'list_memories']:
    method = getattr(hc.Hindsight, name)
    print('===', name, '===')
    try:
        print(inspect.signature(method))
    except Exception as exc:
        print(exc)
    try:
        print(inspect.getsource(method)[:3000])
    except Exception as exc:
        print(exc)
    print()
