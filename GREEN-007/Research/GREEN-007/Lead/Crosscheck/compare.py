"""Reconcile the independent evidence with working test 01. Exploratory only."""
import csv, json
from hashlib import sha256
from pathlib import Path
from sweep import sweep, okay

def rows(path):
    stream = csv.reader(Path(path).read_text().splitlines())
    next(stream)
    return [tuple(map(int,t)) for t in stream]

def main():
    for path in ('../triples.csv','../probe.py','../probe.json','independent.csv',
                 'independent.json','sweep.py','compare.py'):
        print(sha256(Path(path).read_bytes()).hexdigest(),path)
    ts=rows('independent.csv')
    assert ts==rows('../triples.csv')
    print(len(ts),'ordered rows identical after header removal.')
    ours=json.loads(Path('independent.json').read_text())
    theirs=json.loads(Path('../probe.json').read_text())
    assert theirs['counts']==[ours['train_size'],ours['train_size']+ours['held_size']]
    for a,b in zip(ours['tests'],theirs['results'],strict=True):
        assert (a['K'],a['low'],a['train'],a['terms'],a['validation']) == (
          b['K'],b['low'],b['triples'],b['vertices'],b['later_triples'])
        assert ours['held_size']==b['later_terms']
        for left,right in [('intervals','train'),('combined','combined'),('control','control')]:
            assert a[left]==b[right]['endpoints'] and len(a[left])==b[right]['intervals']
        for m,n in zip(a['midpoints'],b['midpoint_hits'],strict=True):
            assert b['later_terms']-len(m['failed_terms'])==n['holdout_all']
            assert a['validation']-len(m['failed_triples'])==n['holdout_child_triples']
        print('Matched',a['K'],a['low'])
    train=[z for _,_,z in ts if 5000<z<=100000]
    test=[z for _,_,z in ts if z>100000]
    ctrl=[train[(2*i+1)*len(train)//140] for i in range(70)]
    print('Post hoc rank control:',ctrl)
    for a,b in sweep(ctrl,3,10)[0]:
        mid=(a+b)/2
        print(a,b,'mid',mid,'hits',sum(okay(t,mid,3,10) for t in test),'of',len(test))
if __name__=='__main__': main()
