"""Study 03 packaging from a live project, a sealed Study 02 ZIP and a fresh destination.
The arguments are the earlier ZIP, the new directory, the reviewed paper SHA and review SHA."""
from pathlib import Path
import hashlib,sys,zipfile,subprocess,shutil,json
here=Path(__file__).resolve().parent
kit=here.parents[2]
g=here.parents[1]
src=Path(sys.argv[1]).resolve(strict=True)
out=Path(sys.argv[2]).resolve()
sha=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
assert __debug__ and sha(src)=='ea6cd2844f201c14c557a4ded97643160448273c1ab4128109288e7f0f03caf4'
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
        put({'START.md':'Study02-index.md','SHA256SUMS.json':'Study02-manifest.json'}.get(name,name),z.read(name))
for p in ['STANDARD.md','verify.py','integrity.py']:
    assert sha(kit/p)==sha(stage/p)
def add(f):
    assert f.is_file() and not f.is_symlink()
    put(f.relative_to(kit),f.read_bytes())
for r in ['run-jeurv77l','run-0e15k81g','run-z_syrydx','run-lvx4mkxr']:
    for f in (kit/'Runs'/r).rglob('*'):
        if f.is_file(): add(f)
add(here.parent/'Gap02/Decision.md')
for f in here.iterdir():
    if f.is_file() and f.suffix in {'.py','.txt','.md','.log','.json'} and f.name not in ['Start.md','Decision.md']: add(f)
put('START.md',(here/'Start.md').read_bytes())
for name in ['Paper','Data','Math','Reference','BoundReference','TwoWork','FourWork','Proof','Bounds']:
    for f in (here/name).rglob('*'):
        if not f.is_file() or {'.lake','__pycache__'}.intersection(f.parts):continue
        rel=f.relative_to(here/name).as_posix()
        if name in ['Proof','Bounds']:
            if '/' not in rel:add(f)
            continue
        if name in ['TwoWork','FourWork'] and f.suffix=='.lean' and rel not in ['Four.lean','Two.lean','Inspect.lean','GapDefs.lean','Green007.lean','ForceDefs.lean','Construction.lean','Check01/Check.lean','Prefix.lean']:continue
        if f.name=='Prefix.lean' and name in ['TwoWork','FourWork']:
            assert sha(f)==sha(here/('prefix02.lean.txt' if name=='TwoWork' else 'Proof/Prefix.lean'))
            add(f)
        elif f.suffix in ['.md','.typ','.bib','.py','.sh','.cpp','.txt','.log','.json','.pdf','.lean','.toml'] or f.name=='lean-toolchain':add(f)
for f in (g/'Architect/GapForcing01').iterdir():
    if f.is_file() and f.suffix in ['.md','.cpp','.sh','.py','.tsv','.json']: add(f)
assert sha(stage/key/'Paper/Paper.pdf')==sys.argv[3] and sha(stage/key/'Paper/Review.md')==sys.argv[4]
draft=stage/key/'Paper/Draft01'
assert sha(draft/'Paper.pdf')=='8daac4546af50179a54da92bf28267f90bac447de11aa5970eb8c78c49a1a466'
assert {f.name for f in draft.iterdir()}=={'Paper.pdf','Paper.typ','References.bib','layout.typ','build.py','requirements.txt'}
py=[sys.executable,'-X','utf8','-B']
def run(cmd,cwd):subprocess.run(cmd,cwd=cwd,check=True)
run(py+['check.py'],stage/key)
run(py+['integrity.py','create','.'],stage)
zpath=out/'GREEN-007-pairs-evidence.zip'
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
run(py+['check.py'],fresh/key.parent/'Gap02')
run(['uv','run','--offline','--python','3.12','--with','typst==0.15.2','python','build.py'],fresh/key/'Paper')
assert sha(fresh/key/'Paper/Paper.pdf')==sys.argv[3]
run(['uv','run','--offline','--python','3.12','--with','typst==0.15.2','python','build.py'],fresh/key/'Paper/Draft01')
assert sha(fresh/key/'Paper/Draft01/Paper.pdf')==sha(draft/'Paper.pdf')
run(py+['integrity.py','check','.'],fresh)
for f in [zpath,fresh/'SHA256SUMS.json',fresh/key/'Paper/Paper.pdf',fresh/key/'Paper/Paper.typ',fresh/key/'Paper/References.bib',fresh/key/'Paper/Review.md']:
    print(f.name,sha(f),f.stat().st_size,flush=True)
shutil.copyfile(fresh/key/'Paper/Paper.pdf',out/'Pairs-missing-from-the-Ulam-sequence.pdf')
work=out/'replay'
shutil.copytree(fresh,work)
run(py+['restore.py'],work/key.parent/'Gap02')
run(py+['GREEN-007/Correspondence01/check_results.py'],work)
data=work/key/'Data'
run(py+['check_stats.py'],data)
run(py+['correction.py','recheck.json'],data)
assert sha(data/'recheck.json')==sha(data/'run01/corrected.json')
print('Recorded inputs, extracted checks, paper rebuild and corrected diagnostics matched.')
