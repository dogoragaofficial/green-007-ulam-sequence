from collect import get,log,work
import sys,re,html,json,concurrent.futures
def check(s):
    k,_,n=s.partition('=')
    url='https://zenodo.org/records/'+n
    try:
        page=get(url).decode('utf8')
        files=sorted(set(re.findall(r'files/([^/"? ]+\.pdf)',page)))
        text=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',page)))
        print(k,files,text[:260],re.findall(r'.{0,55}(?:newer version|correction|erratum|withdrawn|corrected|fixes).{0,130}',text,re.I)[:3],flush=True)
        log(dict(key=k,url=url,files=files,versions=re.findall(r'.{0,55}(?:newer version|correction|erratum|withdrawn|corrected|fixes).{0,130}',text,re.I)[:3]))
    except Exception as e:
        print(k,str(e),flush=True)
        log(dict(key=k,url=url,error=str(e)))
with concurrent.futures.ThreadPoolExecutor(4) as pool:list(pool.map(check,sys.argv[1:]))
