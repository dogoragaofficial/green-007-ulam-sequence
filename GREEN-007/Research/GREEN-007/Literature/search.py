import sys, json, urllib.parse
from collect import get,log
def search(url):
    try:
        r=json.loads(get(url))
        if 'data' in r:
            results=[[x['id'],x['attributes']['titles'][0]['title']] for x in r['data']]
        else:results=[[x['id'],x['metadata']['title']] for x in r['hits']['hits']]
        log(dict(url=url,results=results))
        print(results,flush=True)
    except Exception as e:
        print(str(e),flush=True)
        log(dict(url=url,error=str(e)))
if __name__=='__main__':
    with __import__('concurrent.futures').futures.ThreadPoolExecutor(3) as pool:
        list(pool.map(search,sys.argv[1:]))
