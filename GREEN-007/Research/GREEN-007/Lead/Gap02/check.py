"""Audit existing comparator evidence and reference identity. This does not run Lean."""
from pathlib import Path
import sys, hashlib
here=Path(__file__).resolve().parent
kit=here.parents[2]
sys.path.insert(0,str(kit))
import verify
assert __debug__
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
prior=verify.read(kit/'Runs/run-t_f6uqcn/source-sha256.json')
p=here/'Proof'
assert sha(kit/'verify.py')=='0df26a66bba41f2632d31566ff9fb2d075eaaa4b1f6761ffdc129b0075eca2bc'
for f in ['Solution','Construction','Indexing','Enumeration','IndependentRule','Green007']:
    assert sha(p/(('Counting' if f=='Solution' else f)+'.lean'))==prior[f+'.lean']
approval=(here/'Reference/Approval.md').read_text('utf8').lower()
assert (here/'Reference/Challenge.lean').read_bytes()==(p/'Challenge.lean').read_bytes()
for path in [p/name for name in ['Green007.lean','GapDefs.lean','claims.json','Challenge.lean','comparator.json','lean-toolchain']]+[here/'BriefAtApproval.md',here.parents[1]/'Challenges/Weighted01/Weighted01.md']:
    assert sha(path) in approval, path
ids=['run-mp84we_y','run-l34c4pmf']
for i,r in enumerate(ids):
    d=kit/'Runs'/r
    files=verify.read(d/'source-sha256.json')
    assert set(files)=={a.name for a in (d/'Sources').iterdir()}=={a.name for a in p.iterdir() if a.is_file()}
    assert len(files)==14
    for name,value in files.items(): assert value==sha(p/name)==sha(d/'Sources'/name)
    if i: assert initial==files
    else: initial=files
    cfg=verify.check_inputs(d/'Sources')
    data=verify.read(d/'report.json')
    text=verify.check_report(data,cfg)
    assert len(cfg['theorem_names'])==5 and verify.COMMIT in (d/'lean-version.txt').read_text()
    assert set(data['report']['kernel_reports'])==verify.KERNELS
    assert (d/'stderr.txt').stat().st_size==0
    assert not verify.read(d/'Sources/lake-manifest.json')['packages']
    print(r,sha(d/'report.json'),len(files),'inputs, six checkers OK')
    for n in cfg['theorem_names']:
        assert text.count("'"+n+"' depends on axioms: [propext, Classical.choice, Quot.sound]")==1
        print(n,'propext, Classical.choice, Quot.sound')
print('Both reports and approved target hashes agree. No verified claim about finite data or fulfillment of either premise.')
