from versions import *
with concurrent.futures.ThreadPoolExecutor(4) as pool:
    for obj in pool.map(version,[19027789,15721560,24740666,24985500,24740667,24798751,24763795]):
        log('Versions.jsonl',obj)
        print(obj['key'],obj.get('error',obj.get('relationships')),flush=True)
for record in [24740667]:
    u='https://zenodo.org/api/records/'+str(record)
    try:
        o=json.loads(get(u))
        log('Versions.jsonl',dict(key='reg',url=u,start=now(),title=o['metadata']['title'],authors=[c['name'] for c in o['metadata']['creators']],files=[v['key'] for v in o['files']]))
        for v in o['files']:
            if v['key'].lower().endswith('.pdf'):
                q=fetch(('Reg','https://zenodo.org/records/'+str(record)+'/files/'+v['key'].replace(' ','%20')))
                log('Access.jsonl',q)
                if q.get('bytes'):extract('Reg')
                print(q['key'],q.get('bytes'))
                break
    except Exception as e:log('Versions.jsonl',dict(key='reg',url=u,start=now(),error=str(e)))
