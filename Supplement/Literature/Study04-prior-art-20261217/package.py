"""Build the literature archive in this directory and test a clean extraction."""
from pathlib import Path as P
import tempfile,hashlib,zipfile,sys,subprocess
from audit import audit,sha
assert __debug__
audit()
name='GREEN-007-Study04-Prior-Art.zip'
manifest='Manifest.sha256'
items=sorted(p.as_posix() for p in P('.').rglob('*') if p.is_file() and p.parts[0] in ('Draft01','Draft02') or p.is_file() and len(p.parts)==1 and p.name not in (manifest,name) and p.suffix in ('.md','.pdf','.py','.tsv','.typ','.json','.jsonl','.sha256','.bib','.txt'))
assert all(P(f).is_file() and not P(f).is_symlink() for f in items)
assert all(f in items for f in ['Review.pdf','Review.typ','References.bib','Sources.md','README.md','Search.md','Research.md','Targets.tsv','Review.md'])
P(manifest).write_bytes(''.join(sha(f)+'  '+f+'\n' for f in items).encode())
with zipfile.ZipFile(name,'w') as archive:
    for f in items+[manifest]:
        z=zipfile.ZipInfo(f,(2026,12,17,0,0,0))
        archive.writestr(z,P(f).read_bytes(),compress_type=zipfile.ZIP_DEFLATED,compresslevel=9)
with tempfile.TemporaryDirectory(dir='.') as td:
    dest=P(td).resolve()
    assert dest.parent==P.cwd().resolve()
    with zipfile.ZipFile(name) as a:
        assert a.namelist()==items+[manifest] and a.testzip() is None
        a.extractall(dest)
    for f in items+[manifest]:assert sha(f)==sha(dest/f),f
    for script in ('audit.py','build.py'):
        subprocess.run([sys.executable,'-B','-X','utf8',script],cwd=dest,check=True)
    for f in items+[manifest]:assert sha(f)==sha(dest/f),f
print('Full extraction OK. Recompiled report identical.',len(items),'payload files')
print(name,sha(name))
