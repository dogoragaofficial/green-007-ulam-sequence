from retrieve import *
ids=[24475186,23865007,24475395,24922938,24785294,19027707,24798750,24763794,24740667,24475445]
def version(i):
    url='https://api.datacite.org/dois/10.5281/zenodo.'+str(i)
    o=dict(key=str(i),url=url,start=now())
    try:
        data=get(url)
        a=json.loads(data)['data']['attributes']
        o.update(sha256=hashlib.sha256(data).hexdigest(),title=a['titles'][0]['title'],dates=a.get('dates'),version=a.get('version'),relationships=[r for r in a.get('relatedIdentifiers',[]) if 'Version' in r.get('relationType','') or 'Obsolete' in r.get('relationType','')],lead=(a['descriptions'][0]['description'][:495] if a.get('descriptions') else ''))
    except Exception as e:o.update(error=str(e))
    return o
if __name__=='__main__':
    with concurrent.futures.ThreadPoolExecutor(4) as pool:
        for obj in pool.map(version,ids):
            log('Versions.jsonl',obj)
            print(obj['key'],obj.get('error',obj.get('title')),flush=True)
    obj=fetch(('Gibbs','https://vixra.org/pdf/1711.0134v2.pdf'))
    log('Access.jsonl',obj)
    if 'bytes' in obj:extract('Gibbs')
