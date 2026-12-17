from pathlib import Path
import hashlib,json
root=Path(__file__).resolve().parent
proj=root.parents[1]
src=proj/'Construction01'/'Compare01'
dest=root/'Compare01'
dest.mkdir(exist_ok=True)
def write(name,data):
    if (dest/name).exists(): assert (dest/name).read_bytes()==data
    else: (dest/name).write_bytes(data)
def js(name,obj): write(name,(json.dumps(obj,indent=2)+'\n').encode())
for f in [src/'Green007.lean',proj/'Independent'/'IndependentRule.lean',root/'claims.json',src/'lean-toolchain']:write(f.name,f.read_bytes())
lake=json.loads((src/'lake-manifest.json').read_text())
lake['name']='indexing01'
js('lake-manifest.json',lake)
write('lakefile.toml',((src/'lakefile.toml').read_text().replace('construction01','indexing01')+'\n[[lean_lib]]\nname = "IndependentRule"\nleanOptions = { warningAsError = true }\n').encode())
c=json.loads((src/'comparator.json').read_text())
c['theorem_names']=list(json.loads((root/'claims.json').read_text()))
js('comparator.json',c)
if (root/'Reference'/'Assessment.md').exists():
    review=(root/'Reference'/'Assessment.md').read_text(encoding="utf-8").lower()
    files=[root/'Reference'/'Challenge.lean',root/'claims.json',src/'Green007.lean',proj/'Independent'/'IndependentRule.lean']
    for f in files: assert hashlib.sha256(f.read_bytes()).hexdigest() in review,f
    write('Challenge.lean',files[0].read_bytes())
    print('Reference and inputs match recorded hashes')
