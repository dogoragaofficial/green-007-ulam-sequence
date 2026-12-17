from pathlib import Path
import hashlib,json
root=Path(__file__).resolve().parent
proj=root.parent
def sha(f): return hashlib.sha256(f.read_bytes()).hexdigest()
def js(f): return json.loads(f.read_text(encoding="utf-8"))
def save(f,data):
    if f.exists(): assert f.read_bytes()==data, f
    else:f.write_bytes(data)
def obj(f,val):save(f,(json.dumps(val,indent=2)+'\n').encode())
en=root/'Enumeration'
author=en/'Author'
idx=root/'Indexing'/'Compare01'
stock=proj/'Construction01'/'Compare01'
assert sha(author/'Construction.lean')==sha(stock/'Solution.lean')
assert sha(author/'Green007.lean')==sha(stock/'Green007.lean')
assert sha(author/'claims.json')==sha(en/'claims.json')
assert sha(author/'lean-toolchain')==sha(stock/'lean-toolchain')
assert not js(author/'lake-manifest.json')['packages']
for group in ('Enumeration','Counting'):
    folder=root/group
    dest=folder/'Compare01'
    dest.mkdir(exist_ok=True)
    ref=folder/'Reference'
    review=proj/'Independent'/'2026-12-17-Enumeration-01'/'Approval.md' if group=='Enumeration' else ref/'Assessment.md'
    if review.exists():
        r=review.read_text(encoding='utf-8').lower()
        for f in [ref/'Challenge.lean',stock/'Green007.lean',folder/'claims.json']:assert sha(f) in r,f
        save(dest/'Challenge.lean',(ref/'Challenge.lean').read_bytes())
        print('Matched approved reference inputs for',group)
    for f in [folder/'claims.json',stock/'Green007.lean',stock/'lean-toolchain',author/'Construction.lean']:save(dest/f.name,f.read_bytes())
    if group=='Enumeration':save(dest/'Solution.lean',(author/'Solution.lean').read_bytes())
    else:
        for name,f in [('Enumeration',author/'Solution.lean'),('IndependentRule',idx/'IndependentRule.lean'),('Indexing',idx/'Solution.lean')]:save(dest/(name+'.lean'),f.read_bytes())
    conf=js(stock/'comparator.json')
    conf['theorem_names']=list(js(dest/'claims.json'))
    obj(dest/'comparator.json',conf)
    mf=js(author/'lake-manifest.json')
    mf['name']=group.lower()+'01'
    obj(dest/'lake-manifest.json',mf)
    toml=(author/'lakefile.toml').read_text().replace('enumeration01',mf['name'])+'\n[[lean_lib]]\nname = "Challenge"\n'
    if group=='Counting':
        for name in ['Enumeration','Indexing','IndependentRule']:toml+=f'\n[[lean_lib]]\nname = "{name}"\nleanOptions = {{ warningAsError = true }}\n'
    save(dest/'lakefile.toml',toml.encode())
