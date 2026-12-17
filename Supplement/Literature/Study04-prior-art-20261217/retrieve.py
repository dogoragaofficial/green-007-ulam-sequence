from discover import *
import pypdfium2 as pdf
cache=Path('tmp/pdfs')
def fetch(pair):
    k,src=pair
    obj=dict(key=k,start=now(),attempts=[])
    for u in list(dict.fromkeys([src,src.split('?')[0],src+'?download=1' if 'zenodo' in src and '?' not in src else src])):
        try:
            data=get(u)
            if not data.startswith(b'%PDF'):raise ValueError('not a PDF')
            (cache/(k+'.pdf')).write_bytes(data)
            obj.update(url=u,sha256=hashlib.sha256(data).hexdigest(),bytes=len(data))
            break
        except Exception as e:obj['attempts'].append([u,str(e)])
    return obj
def extract(k):
    doc=pdf.PdfDocument(cache/(k+'.pdf'))
    with (cache/(k+'.txt')).open('w',encoding='utf8') as out:
        for i,p in enumerate(doc):
            t=p.get_textpage().get_text_bounded()
            for l in t.splitlines():print(str(i+1)+'|'+l,file=out)
    doc.close()
if __name__=='__main__':
    cache.mkdir(parents=True,exist_ok=True)
    links=json.loads(Path('targets.json').read_text('utf8'))
    with concurrent.futures.ThreadPoolExecutor(5) as pool:
        for obj in pool.map(fetch,links.items()):
            log('Access.jsonl',obj)
            print(obj['key'],obj.get('bytes',obj['attempts']),flush=True)
            if 'bytes' in obj:extract(obj['key'])
