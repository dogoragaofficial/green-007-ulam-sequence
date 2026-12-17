from inputs import *
from pathlib import PurePosixPath
import sys,subprocess
root=Path('Collection')
dst=out/'GREEN-007-Complete-Research.zip'
fresh=Path('Fresh')
pref='GREEN-007/'
def run(cmd,cwd):subprocess.run(cmd,cwd=cwd,check=True)
py=[sys.executable,'-B','-X','utf8']
def dg(f):
    with open(f,'rb') as s:return hashlib.file_digest(s,'sha256').hexdigest()
files=sorted(p for p in root.rglob('*') if p.is_file())
assert all(not f.is_symlink() and f.resolve().is_relative_to(root.resolve()) for f in files)
with zipfile.ZipFile(dst,'x',zipfile.ZIP_DEFLATED,compresslevel=7) as z:
    for p in files:
        name=pref+p.relative_to(root).as_posix()
        z.write(p,name,compress_type=zipfile.ZIP_STORED if p.suffix=='.gz' else zipfile.ZIP_DEFLATED)
print('ZIP',dg(dst),dst.stat().st_size,flush=True)
fresh.mkdir()
with zipfile.ZipFile(dst) as z:
    ns=z.namelist()
    assert len(set(n.casefold() for n in ns))==len(files)==len(ns) and z.testzip() is None
    assert all(n.startswith(pref) and not PurePosixPath(n).is_absolute() and '..' not in PurePosixPath(n).parts and ':' not in n and '\\' not in n for n in ns)
    print('ZIP',len(ns),'files. Longest name',max(map(len,ns)),flush=True)
    z.extractall(fresh)
f=fresh/'GREEN-007'
for p in files:assert dg(p)==dg(f/p.relative_to(root)),p
run(py+['Edition/check.py'],f)
run(py+['integrity.py','check','.'],f/'Research')
for script in ['Correspondence01/check_results.py','Lead/Gap02/check.py','Lead/Gap03/check.py','Lead/Gap04/check.py']:
    run(py+['GREEN-007/'+script],f/'Research')
run(py+['Edition/check.py','restore','study-04','../recovery'],f)
run(py+['integrity.py','check','.'],fresh/'recovery')
run(py+['Edition/check.py','restore','note','../initial'],f)
run(py+['integrity.py','check','.'],fresh/'initial')
print("Checked all contents, evidence and both snapshot recovery tests.",flush=True)
