"""Download selected public PDFs to a new scratch directory and compare historical hashes."""
from pathlib import Path
import sys,json,urllib.request,hashlib,shutil,subprocess
records=[r for r in map(json.loads,Path('Access.jsonl').read_text(encoding='utf8').splitlines()) if 'sha256' in r]
dest=Path('tmp/pdfs')
dest.mkdir(parents=True,exist_ok=True)
for record in records:
    if sys.argv[1:] and record['key'] not in sys.argv[1:]:continue
    url=record['url']
    assert url.startswith('https://') and record['key'].isalnum()
    file=dest/(record['key']+'.pdf')
    if file.exists():data=file.read_bytes()
    else:data=subprocess.check_output([shutil.which('curl.exe') or 'curl','-fsSL','--max-time','90',url])
    if hashlib.sha256(data).hexdigest()!=record['sha256']:raise SystemExit('Mismatch: '+record['key'])
    if not file.exists():
        with file.open('xb') as f:f.write(data)
    print(record['key'],'matches')
