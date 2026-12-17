from pathlib import Path
import hashlib,sys,zipfile,tempfile,shutil,subprocess
root=Path.cwd()
assets='''README.md Audit.pdf Audit.typ Sources.md Citations.tsv References.bib Print.bib Search.md Research.md Queries.jsonl Access.jsonl Access-original.log build.py layout.typ requirements.txt collect.py check.py more.py search.py inspect_pages.py replay.py audit_check.py package.py Draft01/Audit.pdf Draft01/Audit.typ Draft01/References.bib Draft01/Sources.md'''.split()
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
manifest='Manifest.sha256'
Path(manifest).write_text(''.join(f'{sha(n)}  {n}\n' for n in assets),encoding='utf8')
archive='GREEN-007-Literature-0.1.zip'
with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_DEFLATED) as z:
    for n in [*assets,manifest]:z.write(n)
with tempfile.TemporaryDirectory(dir=root) as tmp:
    with zipfile.ZipFile(archive) as z:
        assert z.testzip() is None
        assert set(z.namelist())==set(assets+[manifest])
        z.extractall(tmp)
    for n in assets+[manifest]:assert sha(Path(tmp)/n)==sha(n)
    subprocess.run([sys.executable,'audit_check.py'],cwd=tmp,check=True)
    subprocess.run(['uv','run','--no-project','--with','typst==0.15.2','python','build.py'],cwd=tmp,check=True)
    print('Rebuild PDF identical:',sha(Path(tmp)/'Audit.pdf')==sha('Audit.pdf'))
    subprocess.run([sys.executable,'audit_check.py'],cwd=tmp,check=True)
print('Verified extracted files:',len(assets)+1)
print('ZIP SHA-256',sha(archive))
