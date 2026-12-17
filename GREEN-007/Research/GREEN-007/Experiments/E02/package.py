"""Package the frozen E02 run or check an already unpacked copy. No external tools."""
import sys
import hashlib
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
manifest=Path('SHA256SUMS')
archive=Path('GREEN-007-E02.zip')
rootnames="""README.md Findings.md Protocol.md Protocol.sha256 Log.md Sources.md References.bib
freeze.log preflight.log initial-prefix.log E01-SHA256SUMS whole.log provenance.py provenance.json
generate.cpp convolution.cpp reselect.cpp score.py selftest.py audit.py extend.sh analyse.sh
smoke.log package.py postflight.log check_report.py"""
runnames="""extend.log terms.tsv prefix.sha256 selection.tsv recount.log triples.tsv summary.json
components.tsv audit.log analysis.log"""
files=sorted(rootnames.split()+['run/'+s for s in runnames.split()])
def sha(name):
    with open(name,'rb') as f: return hashlib.file_digest(f,'sha256').hexdigest()
def check():
    expected=''.join(sha(name)+'  '+name+'\n' for name in files)
    if manifest.read_text()!=expected: raise ValueError('manifest mismatch')
    print('All',len(files),'payload hashes checked.')
if sys.argv[1:]==['check']:
    check()
elif sys.argv[1:]==['create']:
    for name in ('run/extend.log','run/analysis.log'):
        if not Path(name).read_text().splitlines()[-1].endswith('PASS'):
            raise RuntimeError('missing final check '+name)
    with manifest.open('x') as out:
        for name in files: print(sha(name),name,sep='  ',file=out)
    check()
    names=files+['SHA256SUMS']
    with ZipFile(archive,'x',compression=ZIP_DEFLATED,compresslevel=5) as z:
        for name in names: z.write(name,name)
    with ZipFile(archive) as z:
        if names!=z.namelist(): raise ValueError('inventory')
        for name in names:
            with z.open(name) as f:
                if hashlib.file_digest(f,'sha256').hexdigest()!=sha(name): raise ValueError(name)
    print('Archive entries checked',len(names),'bytes',archive.stat().st_size)
    print('SHA256',sha(archive),str(archive))
else: raise SystemExit('package.py create|check')
