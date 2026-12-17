"""Replay a Weighted01 check in a new direct subdirectory. Exploration only.
Outputs are preserved. No edits to previous records. Call from Weighted01.
"""
import hashlib,sys,subprocess
from pathlib import Path
if not __debug__:
    raise RuntimeError('Assertions required')
directory=Path(sys.argv[1])
assert directory.parent==Path('.') and not directory.exists()
def execute(script,*args):
    run=subprocess.run([sys.executable,'-B','-X','utf8',script,*args],capture_output=True,check=True)
    assert not run.stderr
    return run.stdout.decode('utf-8').replace('\r\n','\n')
def store(name,result):
    with (directory/name).open('x',encoding='utf-8',newline='\n') as f:
        f.write(result)
    print(result,end='')
res=execute('layers.py',str(directory))
store('layers.log',res)
for name in ['rows.tsv','summary.tsv']:
    body=(directory/name).read_bytes()
    assert body==(Path('pilot')/name).read_bytes()
    print(name,'identical',hashlib.sha256(body).hexdigest())
store('check.log',execute('check_layers.py',str(directory)))
store('models.log',execute('models.py'))
print('archived finite checks reproduced internally, no Lean check')
