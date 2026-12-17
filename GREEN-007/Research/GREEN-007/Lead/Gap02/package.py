"""Study 02 release script. Run from the live project with sealed Study 01 ZIP, fresh destination."""
from pathlib import Path
import hashlib,sys,zipfile,subprocess,shutil,tempfile,json
here=Path(__file__).resolve().parent
kit=here.parents[2]
g=here.parents[1]
src=Path(sys.argv[1]).resolve(strict=True)
out=Path(sys.argv[2]).resolve()
sha=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
assert __debug__ and sha(src)=='f53e38f14f7d29e4a9277b6177b8198b0c7d785bbef808dc98370bc19fb7d58d'
out.mkdir(parents=True)
stage=out/'stage'
stage.mkdir()
key=here.relative_to(kit)
alt=Path('GREEN-007/Experiments/E02/run/terms.tsv')
def put(rel,data):
    f=stage/rel
    assert f.resolve().is_relative_to(stage) and not f.exists()
    f.parent.mkdir(exist_ok=True,parents=True)
    f.write_bytes(data)
with zipfile.ZipFile(src) as z:
    assert z.testzip() is None
    for name in z.namelist():
        if Path(name)==alt:
            assert z.read(name)==(here/'Extend/run01/terms.tsv').read_bytes()[:49731482]
            continue
        put({'START.md':'Study01-index.md','SHA256SUMS.json':'Study01-manifest.json'}.get(name,name),z.read(name))
for p in ['STANDARD.md','verify.py','integrity.py']:
    assert sha(kit/p)==sha(stage/p)
def add(f):
    assert f.is_file() and not f.is_symlink()
    put(f.relative_to(kit),f.read_bytes())
for r in ['run-mp84we_y','run-l34c4pmf']:
    for f in (kit/'Runs'/r).rglob('*'):
        if f.is_file(): add(f)
for f in here.iterdir():
    if f.is_file() and f.suffix in {'.py','.txt','.md','.log','.json','.pdf'} and f.name!='Start.md': add(f)
put('START.md',(here/'Start.md').read_bytes())
for name in ['Paper','IndependentData','Proof','Reference','Extend']:
    for f in (here/name).rglob('*'):
        if f.is_file() and not {'.lake','__pycache__'}.intersection(f.parts):
            rel=f.relative_to(here/name).as_posix()
            if name=='Extend' and '/' in rel and rel not in ['run01/terms.tsv','run01/log.txt']:continue
            if name=='Reference' and '/' in rel and rel!='Run01/check.log':continue
            if f.suffix not in {'.png','.pyc','.exe','.ilean','.olean'}:add(f)
w=g/'Challenges/Weighted01'
for f in w.rglob('*'):
    if f.is_file() and (f.parent==w and f.suffix in ['.md','.py','.txt'] or f.parent.name in ['pilot','retest'] and f.parent.parent==w):add(f)
assert sha(stage/key/'Paper/Paper.pdf')=='c0c89dd1e297905d73bd9ebe5b5ad5e13540c3fac74d0d3c637bffea2b1c032b'
assert sha(stage/key/'Paper/Review.md')=='4b015d913ec0575d2063acef67f8729ef707182ac9ed96d107b493fb6727746e'
py=[sys.executable,'-X','utf8','-B']
def run(cmd,cwd):subprocess.run(cmd,cwd=cwd,check=True)
run(py+['check.py'],stage/key)
run(py+['integrity.py','create','.'],stage)
zpath=out/'GREEN-007-gap-evidence.zip'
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
for place,pkg,script,pdf in [('Paper','typst==0.15.2','build.py','Paper.pdf'),('.','reportlab==4.4.9','chart.py','Observed-gaps.pdf')]:
    run(['uv','run','--offline','--python','3.12','--with',pkg,'python',script],fresh/key/place)
    assert sha(fresh/key/place/pdf)==sha(stage/key/place/pdf)
run(py+['integrity.py','check','.'],fresh)
for f in [zpath,fresh/'SHA256SUMS.json',fresh/key/'Paper/Paper.pdf',fresh/key/'Paper/Paper.typ',fresh/key/'Paper/References.bib',fresh/key/'Observed-gaps.pdf']:
    print(f.name,sha(f),f.stat().st_size,flush=True)
shutil.copyfile(fresh/key/'Paper/Paper.pdf',out/'Long-gaps-in-the-Ulam-sequence.pdf')
shutil.copyfile(fresh/key/'Observed-gaps.pdf',out/'Observed-gaps.pdf')
work=out/'replay'
shutil.copytree(fresh,work)
run(py+['restore.py'],work/key)
run(py+['GREEN-007/Correspondence01/check_results.py'],work)
for args,filename in [([],'pilot.json'),(['Extend/run01/terms.tsv'],'results.json')]:
    b=subprocess.check_output(py+['recount.py']+args,cwd=work/key)
    assert json.loads(b)==json.loads((work/key/filename).read_bytes())
    print('Matching',filename,flush=True)
r=subprocess.check_output(py+['IndependentData/check.py'],cwd=work/key)
assert b'PASS for these exact inputs only' in r
print('Independent data recount passed on extracted copy, both PDFs rebuilt identically.')
