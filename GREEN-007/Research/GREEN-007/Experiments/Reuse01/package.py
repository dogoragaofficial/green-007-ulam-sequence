"""Package an unmodified Reuse01 pass. Use only in the original project tree."""
from pathlib import Path
import hashlib, csv, re
from zipfile import ZipFile, ZIP_DEFLATED
def sha(f):
    with open(f,'rb') as stream:return hashlib.file_digest(stream,'sha256').hexdigest()
def check(ok,why):
    if not ok: raise ValueError(why)
text=Path('Findings.md').read_text()
for p in re.findall(r'\]\(([^)]+)\)',text):
    check(Path(p).is_file(),p)
with Path('run/exceptions.tsv').open() as f:
    rows=list(csv.DictReader(f,delimiter='\t'))
    for r in rows:
        key='| '+r['side']+' | '+' | '.join(format(int(r[k]),',') for k in ('j','p','z','g','s','t','x','y'))+' |'
        check(key in text,key)
with Path('run/blocks.tsv').open() as f:
    B={(r['side'],r['rule']):r for r in csv.DictReader(f,delimiter='\t') if r['scope']=='all'}
    for policy in ['first','nearest_first','nearest']:
        n=[int(B[s,policy][k]) for k in ('distinct_in_scope','rmax') for s in 'xy']
        key='| '+' | '.join(format(t,',') for t in n)+' |'
        check(key in text,key)
print('Relative links and both displayed result tables agree with the files.')
sources=('Protocol.md README.md Findings.md References.bib Sources.md Log.md inputs.sha256 preflight.log '
         'pilot.txt readback.txt extract.sh extract.cpp compare.sh compare.py audit.sh audit.py inspect_cases.py package.py')
files={p:Path(p) for p in sources.split()}
for p in Path('run').iterdir():
    if p.suffix in ('.log','.tsv','.json'):files[p.as_posix()]=p
for entry in Path('inputs.sha256').read_text().splitlines():
    digest,name=entry.split()
    p=Path(name)
    check(sha(p)==digest,name)
    files['inputs/'+p.name]=p
check('AUDIT PASS' in Path('run/audit.log').read_text(),'audit')
manifest=''.join(sha(files[k])+'  '+k+'\n' for k in sorted(files))
archive=Path('GREEN-007-Reuse01.zip')
with ZipFile(archive,'x',compression=ZIP_DEFLATED,compresslevel=3) as z:
    for key in sorted(files): z.write(files[key],key)
    z.writestr('SHA256SUMS',manifest)
with ZipFile(archive) as z:
    check(z.namelist()==sorted(files)+['SHA256SUMS'],'file list')
    check(z.read('SHA256SUMS').decode()==manifest,'manifest')
    for line in manifest.splitlines():
        digest,name=line.split()
        with z.open(name) as f:check(hashlib.file_digest(f,'sha256').hexdigest()==digest,name)
print('ZIP readback verified all',len(files)+1,'entries including the two raw input copies.')
print('bytes',archive.stat().st_size,'SHA256',sha(archive))
