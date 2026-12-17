"""Audit recorded proof evidence. This reads reports and never runs a proof assistant."""
from pathlib import Path
import hashlib,sys,re
here=Path(__file__).resolve().parent
kit=here.parents[2]
def sha(f): return hashlib.sha256(f.read_bytes()).hexdigest()
assert __debug__
assert sha(kit/'verify.py')=='0df26a66bba41f2632d31566ff9fb2d075eaaa4b1f6761ffdc129b0075eca2bc'
sys.path.insert(0,str(kit))
import verify
prior=verify.read(kit/'Runs/run-jeurv77l/source-sha256.json')
p=here/'Proof'
for f,digest in prior.items():
    if f.endswith('.lean') and f!='Challenge.lean':
        assert sha(p/('Structure.lean' if f=='Solution.lean' else f))==digest
for f in p.glob('*.lean'):
    if f.name!='Challenge.lean':
        assert sha(f)==sha(here/'Density'/('ProbesTail.lean' if f.name=='Solution.lean' else f.name))
for x,y in [('Graph/LocalGraph.lean','LocalGraph.lean'),('cover02.lean.txt','Cover.lean'),('esc02.lean.txt','Escape.lean'),('sol02.lean.txt','Solution.lean')]:
    assert sha(here/x)==sha(p/y),x
for x,y in [('Graph/Splitting.lean','Splitting.lean'),('density04.lean.txt','Solution.lean')]:
    assert sha(here/x)==sha(here/'Density'/y),x
groups=[
('Proof','Reference','Reproduction.md',24,8,'run-he7ii16a','run-qexmls6r'),
('Density','DensityReference','DensityReproduction.md',27,6,'run-ng3nbc7c','run-6q65mvka')]
decls=set()
for project,ref,review,n,k,a,b in groups:
    pkg=here/project
    approval=(here/ref/'Approval.md').read_text('utf8').lower()
    signed=(here/review).read_text('utf8').lower()
    assert sha(here/ref/'Challenge.lean')==sha(pkg/'Challenge.lean')
    for f in [pkg/i for i in ['Green007.lean','GapDefs.lean','ForceDefs.lean','ShiftDefs.lean','Challenge.lean','claims.json','comparator.json','lean-toolchain']]+[here/'Brief.md',here/ref/'Run01/Names.lean']+([pkg/'MassDefs.lean'] if project=='Density' else []):
        assert sha(f) in approval,f
    for f in pkg.glob('*.lean'):
        if f.name=='Challenge.lean':continue
        assert not re.search(r'\b(axiom|admit|sorry|native_decide|unsafe|Challenge)\b',f.read_text('utf8')), f
    for r in [a,b]:
        d=kit/'Runs'/r
        files=verify.read(d/'source-sha256.json')
        assert set(files)=={a.name for a in (d/'Sources').iterdir()}=={a.name for a in pkg.iterdir() if a.is_file()}
        assert len(files)==n
        for name,value in files.items(): assert value==sha(pkg/name)==sha(d/'Sources'/name),name
        if r==b: assert initial==files
        else: initial=files
        cfg=verify.check_inputs(d/'Sources')
        report=d/'report.json'
        data=verify.read(report)
        text=verify.check_report(data,cfg)
        assert r in signed and sha(report) in signed,r
        assert len(cfg['theorem_names'])==k and verify.COMMIT in (d/'lean-version.txt').read_text()
        assert set(data['report']['kernel_reports'])==verify.KERNELS and (d/'stderr.txt').stat().st_size==0
        assert not verify.read(d/'Sources/lake-manifest.json')['packages']
        print(r,sha(report),len(files),'inputs, six checkers OK')
        for name in cfg['theorem_names']:
            assert text.count("'"+name+"' depends on axioms: [propext, Classical.choice, Quot.sound]")==1
            decls.add(name)
            print(name,'propext, Classical.choice, Quot.sound')
assert len(decls)==14
print("Four reports for fourteen declarations match the intended source and reference snapshots. No certification of the density or Fourier questions.")
