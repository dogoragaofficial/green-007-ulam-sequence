"""Audit the four pairs of saved reports. Does not rebuild the proofs."""
from pathlib import Path
import hashlib, json,sys, re
here=Path(__file__).resolve().parent
proj=here.parent
root=proj.parent
sys.path.insert(0,str(root))
import verify
assert __debug__
def sha(f): return hashlib.sha256(f.read_bytes()).hexdigest()
def manifest(path):
    n=0
    for row in path.read_text(encoding="utf-8-sig").splitlines():
        if not row.strip(): continue
        key,name=row.split(None,1)
        assert sha(path.parent/name.strip())==key,(path,name)
        n+=1
    print(path.parent.name, n, 'digest entries checked')
for f in ['Independent/2026-12-17-Spec-01/Manifest.sha256','Independent/2026-12-17-Enumeration-01/Manifest.sha256','Literature/Manifest.sha256','Challenges/SHA256-2026-12-17.txt','Experiments/E02/SHA256SUMS']:
    manifest(proj/f)
pairs=[(proj/'Construction01','24g633o0','g4fxot4c','2.1'),(here/'Indexing','6qg8grkk','yt6m80ga','3.2'),(here/'Enumeration','jwor1vpk','qx1pk45c','2.2, 2.3, 3.1'),(here/'Counting','t_f6uqcn','hajp18wy','3.3')]
inventory=verify.read(here/'Inventory.json')
mapid={v['theorem']:k for k,v in inventory.items()}
found=set()
for folder,a,b,sections in pairs:
    disk=folder/'Compare01'
    review=folder/'Reference'/'Assessment.md'
    if folder.name=='Enumeration':review=proj/'Independent'/'2026-12-17-Enumeration-01'/'Approval.md'
    text=review.read_text(encoding='utf-8').lower()
    for f in ['Challenge.lean','Green007.lean','claims.json']:
        assert sha(disk/f) in text, f
    assert (disk/'Challenge.lean').read_bytes()==(folder/'Reference'/'Challenge.lean').read_bytes()
    reports=[]
    for run in (a,b):
        r=root/'Runs'/('run-'+run)
        live=r/'Sources'
        config=verify.check_inputs(live)
        inp=verify.read(r/'source-sha256.json')
        assert set(inp)=={f.name for f in live.iterdir()}
        for name,value in inp.items():
            assert value==sha(disk/name)==sha(live/name)
        assert verify.COMMIT in (r/'lean-version.txt').read_text()
        assert (r/'stderr.txt').stat().st_size==0
        record=verify.read(r/'report.json')
        build=verify.check_report(record,config)
        assert not verify.read(live/'lake-manifest.json')['packages']
        ax={}
        for name in config['theorem_names']:
            expected=['propext'] if name.endswith('.tableSize') else ['propext','Classical.choice','Quot.sound']
            assert "'"+name+"' depends on axioms: ["+', '.join(expected)+"]" in build
            assert verify.read(live/'claims.json')[name]==inventory[mapid[name]]['scope']
            assert (live/'Solution.lean').read_text(encoding='utf-8').count('#print axioms '+name)==1
            ax[name]=expected
        reports.append((inp,ax))
    assert reports[0]==reports[1]
    print(folder.name,'sections',sections,'runs',a,b,'files',len(inp),'six checkers accepted in both')
    for name,deps in ax.items():
        assert name not in found
        found.add(name)
        print(mapid[name],name,','.join(deps))
expected=set(inventory)-{'G1','G2','G3','D1','D2'}
assert {mapid[t] for t in found}==expected and len(found)==15
for folder,name in [(proj/'Construction01','Construction'),(here/'Enumeration','Enumeration'),(here/'Indexing','Indexing')]:
    assert sha(folder/'Compare01'/'Solution.lean')==sha(here/'Counting'/'Compare01'/(name+'.lean'))
print('All 15 targets matched. No numerical experiment, asymptotic statement or human verdict is certified by this script.')
