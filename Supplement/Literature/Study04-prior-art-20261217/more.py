from retrieve import *
links={
'HS12':'https://people.dm.unipi.it/dinasso/ULTRABIBLIO/Hindman_Strauss%20-%20Algebra%20in%20the%20Stone-Cech%20compactification%20%282012%20-%202nd%20ed%29.pdf',
'Purple':'https://math.uchicago.edu/~may/REU2019/REUPapers/Purple.pdf',
'Agaps':'https://www.rxiv.org/pdf/2506.0143v1.pdf',
'Finch':'https://www.fq.math.ca/Scanned/29-3/finch.pdf',
'Cho':'https://www.ulam.ai/research/erdos342-new.pdf',
'ChoJan':'https://www.ulam.ai/research/erdos342.pdf',
'Finch2':'https://oeis.org/A003668/a003668.pdf'}
with concurrent.futures.ThreadPoolExecutor(4) as pool:
    for obj in pool.map(fetch,links.items()):
        log('Access.jsonl',obj)
        print(obj['key'],obj.get('bytes',obj['attempts']),flush=True)
        if 'bytes' in obj:extract(obj['key'])
