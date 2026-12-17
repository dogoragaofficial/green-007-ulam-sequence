"""Assemble from the archived workspace layout. Use a new destination on each run."""
import sys, shutil, hashlib, subprocess, zipfile, json
from pathlib import Path
assert __debug__
g=Path(__file__).resolve().parents[1]
base=g.parent
dest=Path(sys.argv[1]).resolve()
dest.mkdir(exist_ok=False,parents=True)
stage=dest/'stage'
stage.mkdir()
def sha(f): return hashlib.sha256(f.read_bytes()).hexdigest()
def cp(f,rel=None):
    assert f.is_file() and not f.is_symlink()
    tgt=stage/(rel if rel else f.relative_to(base))
    tgt.parent.mkdir(parents=True,exist_ok=True)
    shutil.copyfile(f,tgt)
def manifest(d,file):
    cp(d/file)
    for line in (d/file).read_text(encoding="utf-8-sig").splitlines():
        if line.strip():
            h,n=line.split(None,1)
            assert sha(d/n)==h
            cp(d/n)
def project(dir):
    for f in dir.rglob('*'):
        if f.is_file() and not {'.lake','__pycache__','.git'}.intersection(f.parts) and f.suffix not in ('.zip','.png','.pyc','.olean','.ilean','.exe'):
            cp(f)
def run(args,cwd=stage):
    subprocess.run(args,cwd=cwd,check=True)
py=[sys.executable,'-X','utf8','-B']
for f in ['STANDARD.md','verify.py','integrity.py','PaperTemplate/Review.md','PaperTemplate/README.md']:cp(base/f)
for f in ['Research.md','Sources.md','References.bib','Independent/01-Independent-reading.md','Independent/Initial-Audit.md','Independent/IndependentRule.lean','Independent/Process.md','Lead/Proof/claims.json','Lead/Proof/Solution.lean','Lead/Protocol.md','Lead/whole.py','Lead/whole.log','Lead/extend.py','Lead/probe.py','Lead/extension.json','Lead/Extension.md']:cp(g/f)
for f in (g/'Lead'/'Gap01').iterdir():
    if f.is_file():cp(f)
for name in ['Construction01','Correspondence01','Formal','Architect']:
    project(g/name)
for name,fn in [('Independent/2026-12-17-Spec-01','Manifest.sha256'),('Independent/2026-12-17-Enumeration-01','Manifest.sha256'),('Literature','Manifest.sha256'),('Experiments/E02','SHA256SUMS'),('Challenges','SHA256-2026-12-17.txt')]:
    manifest(g/name,fn)
for name in ['24g633o0','g4fxot4c','6qg8grkk','yt6m80ga','jwor1vpk','qx1pk45c','t_f6uqcn','hajp18wy']:
    project(base/'Runs'/('run-'+name))
cp(g/'Correspondence01'/'START.md','START.md')
paper=Path('GREEN-007/Correspondence01/Paper01')
assert (stage/paper/'ManuscriptReview.md').stat().st_size>100
assert sha(stage/paper/'Paper.pdf')=='7e11f5848e271082731b0c86a321ad87390947bd47d3eb1d44ab47e6a506d60c'
for folder in ['Construction01','Correspondence01/Indexing','Correspondence01/Enumeration','Correspondence01/Counting']:
    assert (stage/'GREEN-007'/folder/'Reproduction01.md').stat().st_size>100
run(py+['GREEN-007/Correspondence01/check_results.py'])
run(py+['integrity.py','create','.'])
archive=dest/'GREEN-007-foundations-evidence.zip'
with zipfile.ZipFile(archive,'x',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
    for f in sorted(stage.rglob('*')):
        if f.is_file():z.write(f,f.relative_to(stage).as_posix())
fresh=dest/'extract'
fresh.mkdir()
with zipfile.ZipFile(archive) as z:
    assert z.testzip() is None
    assert len(set(z.namelist()))==len(z.namelist())
    for name in z.namelist():
        assert (fresh/name).resolve().is_relative_to(fresh) and not Path(name).is_absolute()
    z.extractall(fresh)
run(py+['integrity.py','check','.'],fresh)
run(py+['GREEN-007/Correspondence01/check_results.py'],fresh)
run(['uv','run','--offline','--python','3.12','--with','typst==0.15.2','python','build.py'],fresh/paper)
assert sha(stage/paper/'Paper.pdf')==sha(fresh/paper/'Paper.pdf')
run(py+['integrity.py','check','.'],fresh)
shutil.copyfile(fresh/paper/'Paper.pdf',dest/'Counting-the-classical-Ulam-sequence.pdf')
print('Byte-identical rebuild and clean extraction. Digests for receipt:')
for f in [archive,stage/'SHA256SUMS.json',stage/paper/'Paper.pdf',stage/paper/'Paper.typ',stage/paper/'References.bib']:
    print(f.name,sha(f),f.stat().st_size)
