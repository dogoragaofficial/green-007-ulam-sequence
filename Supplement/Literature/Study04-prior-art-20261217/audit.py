"""Editorial integrity checks, not mathematical verification."""
from pathlib import Path as P
import hashlib,json,csv,re,sys
def sha(f):return hashlib.sha256(P(f).read_bytes()).hexdigest()
def txt(f):return P(f).read_text('utf8')
def lines(f):return list(map(json.loads,txt(f).splitlines()))
def keys(f):return set(re.findall(r'@misc\{(\w+),',txt(f)))
def tsv(f):return list(csv.reader(txt(f).splitlines(),delimiter='\t'))[1:]
def audit(local=False):
    a=lines('Access.jsonl')
    ext={x['key'] for x in a}
    reg={k for k,where,why in tsv('SourceData.tsv') if where and why}
    assert reg==keys('References.bib')==ext|{'Gaps','Pairs','Study04'}
    assert len(reg)==38 and len(a)==len(ext)==35
    assert reg==set(re.findall('^## ([a-zA-Z0-9]+)$',txt('Sources.md'),re.M))
    refs=set(re.findall(r'@(\w+)',txt('Review.typ')))
    assert refs==keys('Selected.bib') and refs<=reg and len(refs)==19
    assert 'For each such gap' in txt('Review.typ') and 'Inside each such gap' not in txt('Review.typ')
    assert all(x['url'] in txt('Sources.md') and x['url'] in txt('References.bib') for x in a)
    assert [r['group'] for r in lines('Queries.jsonl')]==list(range(1,26))
    assert len(lines('Indexes.jsonl'))==14
    assert all(not x.get('error') for x in lines('Versions.jsonl'))
    assert [r[0] for r in tsv('Targets.tsv')]==['S'+str(i) for i in [1,2,3,4,5,6,7,8,13,14]]
    assert len(txt('Internal.sha256').splitlines())==28
    if local:
        for x in a:assert sha('tmp/pdfs/'+x['key']+'.pdf')==x['sha256']
        for l in txt('Internal.sha256').splitlines():
            h,f=l.split('  ',1)
            assert sha(f)==h
        for r in tsv('Targets.tsv'):
            src,number=r[3].split('#L')
            assert txt('../../Lead/Gap04/'+src).splitlines()[int(number)-1].startswith('theorem '+r[1].split('.')[-1]+' :')
        print('Local context: verified 35 PDF hashes, 28 local inputs and 10 theorem names at recorded lines')
    print('Checked 10 targets, 19 print entries, 38 register entries, 25 lookup groups and 14 index requests')
    print('Review.pdf',sha('Review.pdf'))
if __name__=='__main__':audit('--local' in sys.argv)
