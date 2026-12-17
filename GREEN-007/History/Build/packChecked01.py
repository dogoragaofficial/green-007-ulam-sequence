from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
from hashlib import sha256
import shutil,subprocess,sys,json
root=Path.cwd()
dest=Path(__file__).resolve().parent
stage=dest/'GREEN-007-checked01'
stage.mkdir()
g=root/'GREEN-007'
def copy(f):
    tgt=stage/f.relative_to(root)
    tgt.parent.mkdir(parents=True,exist_ok=True)
    shutil.copyfile(f,tgt)
for name in ['STANDARD.md','verify.py','integrity.py']:
    copy(root/name)
for name in ['run-4h6aegax','run-8xq1lfay']:
    shutil.copytree(root/'Runs'/name,stage/'Runs'/name)
for f in g.iterdir():
    if f.is_file() and f.name in ['Paper.pdf','Paper.typ','References.bib','layout.typ','requirements.txt','build.py','Sources.md','README.md','Review.md','Research.md']: copy(f)
for name in ['Lead','Snapshots','Formal','Independent','Challenges']:
    for f in (g/name).rglob('*'):
        if not f.is_file() or f.suffix in ('.zip','.pyc','.png','.pdf') and name!='Snapshots': continue
        if name=='Independent' and f.suffix not in ('.lean','.md','.sha256'):continue
        if name=='Formal' and f.name in ('package.py','package.log'): continue
        if f.is_symlink(): raise ValueError(f)
        copy(f)
for name in ['generate.cpp','generate.sh','small.py','check.sh','convolution.cpp','run01/terms.tsv','run01/generation.log','run01/check.log','run01/small-paths.tsv','Sources.md','References.bib']:
    copy(g/'Experiments'/name)
def hashfile(path):
    return sha256(path.read_bytes()).hexdigest()
for name in ['run-4h6aegax','run-8xq1lfay']:
    run=stage/'Runs'/name
    m=json.loads((run/'source-sha256.json').read_text())
    for k,v in m.items():
        assert hashfile(stage/'GREEN-007'/'Lead'/'Proof'/k)==hashfile(run/'Sources'/k)==v
    rpt=json.loads((run/'report.json').read_text())
    assert rpt['judgement']=='accepted' and rpt['sandboxed'] is True
    assert len(rpt['report']['kernel_reports'])==6
    assert all(v['judgement']=='success' for v in rpt['report']['kernel_reports'].values())
assert hashfile(stage/'GREEN-007'/'Experiments'/'run01'/'terms.tsv')==json.loads((stage/'GREEN-007'/'Lead'/'extension.json').read_text())['input_sha256']
for name in ['Paper.pdf','Paper.typ']:
    digest=hashfile(stage/'GREEN-007'/name)
    assert digest in (g/'Lead'/'InterimRecheck.md').read_text(encoding="utf-8")
    if name.endswith('.pdf'): assert digest in (g/'Review.md').read_text(encoding="utf-8")
for task in ('create','check'):
    subprocess.run([sys.executable,'integrity.py',task,str(stage)],check=True)
z=dest/'GREEN-007-evidence-01.zip'
with ZipFile(z,'x',compression=ZIP_DEFLATED,compresslevel=6) as book:
    for f in sorted(stage.rglob('*')):
        if f.is_file(): book.write(f,f.relative_to(stage))
unpack=dest/'extraction-01'
unpack.mkdir()
with ZipFile(z) as book:
    assert book.testzip() is None
    book.extractall(unpack)
subprocess.run([sys.executable,'integrity.py','check',str(unpack)],check=True)
assert hashfile(stage/'SHA256SUMS.json')==hashfile(unpack/'SHA256SUMS.json')
pdf=dest/'GREEN-007-working-note-01.pdf'
shutil.copyfile(unpack/'GREEN-007'/'Paper.pdf',pdf)
print('zip',z.stat().st_size)
for f in [z,pdf,stage/'SHA256SUMS.json']:print(hashfile(f),f.name)
