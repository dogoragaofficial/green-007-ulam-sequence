"""Package E01 from this directory. Exclude host executables and any replays."""
import hashlib
from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED,ZIP_STORED
files=[Path(f) for f in ('README.md Findings.md Log.md References.bib Sources.md generate.cpp generate.sh check.sh small.py convolution.cpp paths.py analyse.sh phasecheck.py phase.sh audit.py package.py').split()]
files+=[p for d in ('run01','pilot') for p in Path(d).iterdir() if p.suffix in {'.tsv','.gz','.log','.txt','.py'}]
files.sort()
digest=lambda b:hashlib.sha256(b).hexdigest()
manifest=Path('SHA256SUMS')
with manifest.open('x',encoding='utf-8',newline='\n') as f:
    for p in files: f.write(digest(p.read_bytes())+'  '+p.as_posix()+'\n')
files.append(manifest)
name=Path("GREEN-007-E01.zip")
with ZipFile(name,'x',compression=ZIP_DEFLATED,compresslevel=5) as z:
    for p in files:
        z.write(p,p.as_posix(),compress_type=ZIP_STORED if p.suffix=='.gz' else ZIP_DEFLATED)
with ZipFile(name) as z:
    if z.namelist()!=[p.as_posix() for p in files]: raise ValueError("names")
    for p in files:
        if z.read(p.as_posix())!=p.read_bytes(): raise ValueError(str(p))
print("All",len(files),"archive entries matched. ZIP bytes",name.stat().st_size,"SHA256",digest(name.read_bytes()))
