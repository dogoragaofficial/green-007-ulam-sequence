"""Run in a fresh directory. Search public title indexes, log failures."""
from urllib.parse import urlencode
from pathlib import Path
import datetime,subprocess,json,concurrent.futures,hashlib
def get(u):
    r=subprocess.run(['curl.exe','-fLsS','--max-time','34',u],capture_output=True)
    if r.returncode:raise ValueError(r.stderr.decode('utf8','replace')[:170])
    return r.stdout
def now():return datetime.datetime.now().astimezone().isoformat()
def log(path,obj):
    with open(path,'a',encoding='utf8') as f:f.write(json.dumps(obj,ensure_ascii=False)+'\n')
def work(arg):
    k,u=arg
    obj=dict(key=k,url=u,start=now())
    try:
        data=get(u)
        obj['sha256']=hashlib.sha256(data).hexdigest()
        b=json.loads(data)
        if k.startswith('DC'):
            obj['total']=b['meta']['total']
            rows=[[z['id'],z['attributes']['published'],z['attributes']['titles'][0]['title']] for z in b['data']]
        elif k.startswith('CR'):
            obj['total']=b['message']['total-results']
            rows=[[z['DOI'],str(z.get('published','')),z.get('title',[''])[0]] for z in b['message']['items']]
        else:
            obj['total']=b['meta']['count']
            rows=[[z.get('doi') or z['id'],z['publication_date'],z['title']] for z in b['results']]
        obj['page']=len(rows)
        obj['screen']=[r for r in rows if any(i in (r[2] or '').lower() for i in ['ulam','greedy','unique representation','additive sequence'])]
    except Exception as e:obj['error']=str(e)
    return obj
if __name__=='__main__':
    jobs={}
    for i,term in enumerate(['Ulam sequence','Ulam numbers','Ulam-type','Ulam sets','Ulam gaps']):
        jobs['DC'+str(i)]='https://api.datacite.org/dois?'+urlencode({'query':'titles.title:"'+term+'"','page[size]':100,'sort':'-created'})
        if i<2:
            jobs['CR'+str(i)]='https://api.crossref.org/works?'+urlencode({'query.title':term,'rows':40,'select':'DOI,title,published'})
            jobs['OA'+str(i)]='https://api.openalex.org/works?'+urlencode({'filter':'title.search:'+term,'per_page':80,'sort':'publication_date:desc'})
    with concurrent.futures.ThreadPoolExecutor(4) as pool:
        for obj in pool.map(work,jobs.items()):
            log('Indexes.jsonl',obj)
            print(obj['key'],obj.get('error',obj.get('total')),flush=True)
