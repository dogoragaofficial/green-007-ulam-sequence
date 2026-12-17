from collect import get,log,html,re,json,concurrent,sys
def inspect(s):
    k,_,url=s.partition('=')
    try:
        page=get(url).decode('utf8','replace')
        if 'datacite' in url:
            a=json.loads(page)['data']['attributes']
            info={z:a.get(z) for z in ['publicationYear','titles','version','dates','relatedIdentifiers']}
            info['creators']=[e.get('name') for e in a['creators']]
            log(dict(key=k,url=url,info=info))
            print(k,info,flush=True)
        else:
            text=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'(?is)<(script|style).*?</\1>','',page))))
            print(k,text[:1550],re.findall(r'.{0,55}(?:Funayama|Agama|Fradkin|Shostka|toral packet|parent chain|correction|erratum|withdrawn|corrected|fixes).{0,130}',text,re.I)[:6],flush=True)
            log(dict(key=k,url=url,status='read'))
    except Exception as e:
        print(k,str(e),flush=True)
        log(dict(key=k,url=url,error=str(e)))
with concurrent.futures.ThreadPoolExecutor(4) as pool:list(pool.map(inspect,sys.argv[1:]))
