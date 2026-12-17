"""Package and re-read Weighted01 in its own directory, no overwrite.
Usage: python -B -X utf8 package_check.py Weighted01-2026-12-17
Archive includes the two local research inputs. No paths or links are
accepted from another archive. Scope is fixed by the names below.
"""
import hashlib,sys,subprocess,zipfile
from pathlib import Path
if not __debug__:
    raise RuntimeError('Assertions required')
stem=sys.argv[1]
assert stem.replace('-','').isalnum() and len(stem)<64
zip_path=Path(stem+'.zip')
receipt=Path(stem+'-receipt.txt')
staging=Path(stem+'-check')
assert not any(f.exists() for f in [zip_path,receipt,staging])
prefix='GREEN-007/Challenges/Weighted01/'
files={prefix+p:Path(p) for p in ['Weighted01.md','Work.md','Protocol.md','Sources.md',
    'layers.py','check_layers.py','models.py','replay.py','package_check.py',
    'pilot/rows.tsv','pilot/summary.tsv','retest/rows.tsv','retest/summary.tsv',
    'retest/check.log','retest/layers.log','retest/models.log']}
for p in ['Experiments/run01/terms.tsv','Experiments/E02/run/terms.tsv']:
    files['GREEN-007/'+p]=Path('../..')/p
def digest(b):
    return hashlib.sha256(b).hexdigest()
def original_ok():
    assert digest(Path('../SHA256-2026-12-17.txt').read_bytes())=='7e593d9423ce5db42e7d5c61ccdbcd0eba8bedd15f4fd8dde27e81736a442dac'
    for l in Path('../SHA256-2026-12-17.txt').read_text('ascii').splitlines():
        assert digest((Path('..')/l[66:]).read_bytes())==l[:64]
original_ok()
hashes={}
with zipfile.ZipFile(zip_path,'x',compression=zipfile.ZIP_DEFLATED,compresslevel=5) as z:
    for name,p in sorted(files.items()):
        blob=p.read_bytes()
        hashes[name]=digest(blob)
        z.writestr(name,blob)
    manifest=''.join(hashes[n]+'  '+n+'\n' for n in sorted(hashes))
    z.writestr('SHA256SUMS',manifest.encode())
staging.mkdir()
with zipfile.ZipFile(zip_path) as z:
    assert z.testzip() is None
    assert sorted(z.namelist())==sorted([*files,'SHA256SUMS'])
    for name in [*files,'SHA256SUMS']:
        f=staging/name
        f.parent.mkdir(parents=True,exist_ok=True)
        with f.open('xb') as h:
            h.write(z.read(name))
    assert (staging/'SHA256SUMS').read_bytes()==manifest.encode()
    for name,p in files.items():
        assert digest((staging/name).read_bytes())==hashes[name]==digest(p.read_bytes())
proc=subprocess.run([sys.executable,'-B','-X','utf8','replay.py','fresh'],cwd=staging/prefix,
                    capture_output=True,text=True,encoding='utf-8')
if proc.returncode or proc.stderr:
    print(proc.stdout,proc.stderr)
    raise RuntimeError('extracted replay error')
for p in ('layers.log','models.log','check.log','rows.tsv','summary.tsv'):
    assert (staging/prefix/'fresh'/p).read_bytes()==(Path('retest')/p).read_bytes()
original_ok()
result='\n'.join(['17 December 2026 | Weighted01 | exploratory. No Lean certificate or independent review.',
    'Archive '+str(zip_path),'Archive SHA-256 '+digest(zip_path.read_bytes()),
    'Manifest SHA-256 '+digest(manifest.encode()),
    'Files matched after unpacking '+str(len(hashes)),
    'Replay in extracted directory matched the two tables and three logs.',
    'All nine earlier challenge files still match their original inventory.',proc.stdout])
with receipt.open('x',encoding='utf-8',newline='\n') as f:
    f.write(result)
print(result)
