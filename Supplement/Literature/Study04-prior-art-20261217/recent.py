from discover import *
terms=['creators.name:"Funayama, Shunsuke"','creators.name:"Shostka, Andrei"','titles.title:(Ulam AND (number* OR sequence* OR summand* OR gap* OR densit* OR growth)) AND created:[2026-11-12 TO 2026-12-17]','descriptions.description:"Ulam sequence" AND created:[2026-11-12 TO 2026-12-17]','descriptions.description:"Ulam numbers" AND created:[2026-11-12 TO 2026-12-17]']
jobs={'DCauthor'+str(i):'https://api.datacite.org/dois?'+urlencode({'query':t,'page[size]':100,'sort':'-created'}) for i,t in enumerate(terms)}
with concurrent.futures.ThreadPoolExecutor(3) as pool:
    for obj in pool.map(work,jobs.items()):
        log('Indexes.jsonl',obj)
        print(obj['key'],obj.get('error',obj.get('total')),flush=True)
