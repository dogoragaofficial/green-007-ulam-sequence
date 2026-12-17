from retrieve import *
links={'V21':'https://vixra.org/pdf/2106.0143v1.pdf','Z20':'https://www.vixra.org/pdf/2006.0254v3.pdf','Z25':'https://vixra.org/pdf/2501.0060v1.pdf'}
with concurrent.futures.ThreadPoolExecutor(3) as pool:
    for obj in pool.map(fetch,links.items()):
        log('Access.jsonl',obj)
        print(obj['key'],obj.get('bytes',obj['attempts']),flush=True)
        if 'bytes' in obj:extract(obj['key'])
