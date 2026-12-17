"""Read public records without executing any deposited code. Use in a fresh directory."""
import sys, json, os, re, subprocess, hashlib, concurrent.futures, datetime, html
from pathlib import Path
import pypdfium2 as pdf
cache=Path('tmp/pdfs')
cache.mkdir(parents=True,exist_ok=True)
def get(url):
    out=subprocess.run(['curl.exe','-fLsS','--max-time','60',url],capture_output=True)
    if out.returncode:raise ValueError(out.stderr.decode('utf-8','replace')[:130])
    return out.stdout
def log(v):
    v['utc']=datetime.datetime.now(datetime.timezone.utc).isoformat()
    with Path('Access.jsonl').open('a',encoding='utf8') as f:f.write(json.dumps(v,ensure_ascii=False)+'\n')
def work(s):
    k,_,link=s.partition('=')
    try:
        if link.isdigit():
            url='https://zenodo.org/api/records/'+link
            meta=json.loads(get(url))
            row=meta['metadata']
            fs=[f for f in meta['files'] if f['key'].lower().endswith('.pdf')]
            log(dict(key=k,url=url,date=row['publication_date'],title=row['title'],version=row.get('version'),latest=meta['links'].get('latest'),license=row.get('license'),files=[f['key'] for f in fs]))
            print(k,row['title'],row.get('version'),meta['links'].get('latest'),[f['key'] for f in fs],flush=True)
            for i,f in enumerate(fs):
                url='https://zenodo.org/records/'+link+'/files/'+f['key'] 
                fn=k+(str(i) if i else '')
                for addr in [url+'?download=1',url,f['links']['self']]:
                    try:
                        data=get(addr)
                        if 'md5:'+hashlib.md5(data).hexdigest()!=f['checksum']:raise ValueError('checksum mismatch')
                        save(fn,addr,data)
                        break
                    except Exception as e:
                        log(dict(key=fn,url=addr,error=str(e)))
                        if 'checksum mismatch' in str(e):break
        else:
            url=link
            save(k,url,get(url))
    except Exception as e:
        print(k,str(e),flush=True)
        log(dict(key=k,url=url,error=str(e)))
def save(k,url,data):
    if not data.startswith(b'%PDF'):raise ValueError('No PDF')
    (cache/(k+'.pdf')).write_bytes(data)
    log(dict(key=k,url=url,sha256=hashlib.sha256(data).hexdigest(),bytes=len(data)))
    print('Got',k,len(data),flush=True)
def extract(k):
    doc=pdf.PdfDocument(cache/(k+'.pdf'))
    with (cache/(k+'.txt')).open('w',encoding='utf8') as out:
        for i,p in enumerate(doc):
            t=p.get_textpage().get_text_bounded()
            for l in t.splitlines():print(str(i+1)+'|'+l,file=out)
    print(k,len(doc),'pages')
if __name__=='__main__':
    if sys.argv[1]=='extract':
        for k in cache.glob('*.pdf'):
            if not k.with_suffix('.txt').exists():extract(k.stem)
    else:
        with concurrent.futures.ThreadPoolExecutor(4) as pool:list(pool.map(work,sys.argv[1:]))
