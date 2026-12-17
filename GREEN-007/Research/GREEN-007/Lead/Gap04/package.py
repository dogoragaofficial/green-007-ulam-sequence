"""Study 04 packaging from a live project, a sealed Study 03 ZIP and a fresh destination.
The arguments are the earlier ZIP, the new directory, the reviewed paper SHA and review SHA."""
from pathlib import Path
import hashlib,sys,zipfile,subprocess,shutil,json
here=Path(__file__).resolve().parent
kit=here.parents[2]
g=here.parents[1]
src=Path(sys.argv[1]).resolve(strict=True)
out=Path(sys.argv[2]).resolve()
sha=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
assert __debug__ and sha(src)=='03cb71f25cf17787d162f3b1ab36fdfe05d99d371a4e3a87d19996feb986f7dd'
assert sha(here/'Paper/Paper.pdf')==sys.argv[3] and sha(here/'Paper/Review.md')==sys.argv[4]
assert sys.argv[3] in (here/'Paper/Review.md').read_text('utf8').lower()
out.mkdir(parents=True)
stage=out/'stage'
stage.mkdir()
key=here.relative_to(kit)
def put(rel,data):
    f=stage/rel
    assert f.resolve().is_relative_to(stage) and not f.exists()
    f.parent.mkdir(exist_ok=True,parents=True)
    f.write_bytes(data)
with zipfile.ZipFile(src) as z:
    assert z.testzip() is None
    for name in z.namelist():
        put({'START.md':'Study03-index.md','SHA256SUMS.json':'Study03-manifest.json'}.get(name,name),z.read(name))
for p in ['STANDARD.md','verify.py','integrity.py']:
    assert sha(kit/p)==sha(stage/p)
def add(f):
    assert f.is_file() and not f.is_symlink()
    put(f.relative_to(kit),f.read_bytes())
for r in ['run-he7ii16a','run-qexmls6r','run-ng3nbc7c','run-6q65mvka']:
    for f in (kit/'Runs'/r).rglob('*'):
        if f.is_file(): add(f)
add(here.parent/'Gap03/Decision.md')
for f in here.iterdir():
    if f.is_file() and f.suffix in {'.py','.txt','.md','.log','.json'} and f.name not in ['Start.md','Decision.md']: add(f)
put('START.md',(here/'Start.md').read_bytes())
for name in ['Paper','Graph','Reference','DensityReference','Proof','Density']:
    for f in (here/name).rglob('*'):
        if not f.is_file() or {'.lake','__pycache__'}.intersection(f.parts):continue
        rel=f.relative_to(here/name).as_posix()
        if name in ['Proof','Density']:
            if '/' not in rel:add(f)
            continue
        if f.suffix in ['.md','.typ','.bib','.py','.sh','.cpp','.txt','.log','.json','.pdf','.lean','.toml','.sha256'] or f.name=='lean-toolchain':add(f)
for parent in ['Architect','Experiments']:
    tree=g/parent/'Reuse01'
    for f in tree.rglob('*'):
        if f.is_file() and (f.suffix in ['.md','.cpp','.txt','.sh','.py','.tsv','.json','.log','.sha256','.bib'] or f.name=='SHA256SUMS'):add(f)
    t=stage/tree.relative_to(kit)
    manifest='SHA256SUMS'
    if parent=='Experiments':
        with zipfile.ZipFile(tree/'GREEN-007-Reuse01.zip') as e:
            put(tree.relative_to(kit)/'standalone.sha256',e.read(manifest))
            manifest='standalone.sha256'
    for line in (t/manifest).read_text('utf8').splitlines():
        h,f=line.split(maxsplit=1)
        p=t/f
        if f.startswith('inputs/'):
            p=t/next(a.split()[1] for a in (t/'inputs.sha256').read_text('utf8').splitlines() if a.startswith(h))
        assert p.resolve().is_relative_to(stage) and sha(p)==h,(p,h)
assert sha(stage/key/'Paper/Paper.pdf')==sys.argv[3] and sha(stage/key/'Paper/Review.md')==sys.argv[4]
draft=stage/key/'Paper/Draft01'
assert sha(draft/'Paper.pdf')=='d017ef744e3cfe550b874f67507f09f5954299e00e469fba11032917d9ac352f'
assert {f.name for f in draft.iterdir()}=={'Paper.pdf','Paper.typ','References.bib','layout.typ','build.py','requirements.txt'}
py=[sys.executable,'-X','utf8','-B']
def run(cmd,cwd):subprocess.run(cmd,cwd=cwd,check=True)
run(py+['check.py'],stage/key)
run(py+['integrity.py','create','.'],stage)
zpath=out/'GREEN-007-offsets-evidence.zip'
with zipfile.ZipFile(zpath,'x',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
    for f in sorted(stage.rglob('*')):
        if f.is_file():z.write(f,f.relative_to(stage).as_posix())
fresh=out/'extract'
fresh.mkdir()
with zipfile.ZipFile(zpath) as z:
    assert z.testzip() is None and len(z.namelist())==len(set(z.namelist()))
    for name in z.namelist(): assert (fresh/name).resolve().is_relative_to(fresh) and not Path(name).is_absolute()
    z.extractall(fresh)
    print('ZIP entries',len(z.namelist()),flush=True)
run(py+['integrity.py','check','.'],fresh)
run(py+['check.py'],fresh/key)
run(py+['check.py'],fresh/key.parent/'Gap03')
run(py+['check.py'],fresh/key.parent/'Gap02')
run(['uv','run','--offline','--python','3.12','--with','typst==0.15.2','python','build.py'],fresh/key/'Paper')
assert sha(fresh/key/'Paper/Paper.pdf')==sys.argv[3]
run(['uv','run','--offline','--python','3.12','--with','typst==0.15.2','python','build.py'],fresh/key/'Paper/Draft01')
assert sha(fresh/key/'Paper/Draft01/Paper.pdf')==sha(draft/'Paper.pdf')
draft2=stage/key/'Paper/Draft02'
assert {f.name for f in draft.iterdir()}=={f.name for f in draft2.iterdir()}
assert sha(draft2/'Paper.pdf')=='aeddb271d93b74f695b342e283de3c61d298fa9e226140273d239e101ed12ecd'
run(['uv','run','--offline','--python','3.12','--with','typst==0.15.2','python','build.py'],fresh/key/'Paper/Draft02')
assert sha(fresh/key/'Paper/Draft02/Paper.pdf')==sha(draft2/'Paper.pdf')
run(py+['integrity.py','check','.'],fresh)
for f in [zpath,fresh/'SHA256SUMS.json',fresh/key/'Paper/Paper.pdf',fresh/key/'Paper/Paper.typ',fresh/key/'Paper/References.bib',fresh/key/'Paper/Review.md']:
    print(f.name,sha(f),f.stat().st_size,flush=True)
shutil.copyfile(fresh/key/'Paper/Paper.pdf',out/'What-long-Ulam-gaps-force.pdf')
work=out/'replay'
shutil.copytree(fresh,work)
run(py+['restore.py'],work/key.parent/'Gap02')
run(py+['GREEN-007/Correspondence01/check_results.py'],work)
data=work/key.parent/'Gap03/Data'
run(py+['check_stats.py'],data)
run(py+['correction.py','recheck.json'],data)
assert sha(data/'recheck.json')==sha(data/'run01/corrected.json')
print('Recorded inputs, extracted checks, paper rebuilds and earlier corrected diagnostics matched.')
