"""Recover the two exact byte prefixes for optional experiment replays."""
from pathlib import Path
import hashlib
here=Path(__file__).resolve().parent
src=here/'Extend/run01/terms.tsv'
assert __debug__ and hashlib.sha256(src.read_bytes()).hexdigest()=='f22cf2f57902b7cc1894dd04e4d7e88fd33ba54a0ea927ddf2b0d8676da7ecb2'
for name,n,h in [('run01/terms.tsv',24056278,'9e8060b561f778e6c649a1d41fee08f4de3ba80a4b7b4355397c7f8e7a5b4fec'),('E02/run/terms.tsv',49731482,'72e11af23e53542025c1229a9dcf057c24004f426fd7c987443e5f695b450959')]:
    p=here.parents[1]/'Experiments'/name
    with src.open('rb') as f: content=f.read(n)
    assert hashlib.sha256(content).hexdigest()==h
    p.parent.mkdir(parents=True,exist_ok=True)
    if not p.exists():
        with p.open('xb') as f: f.write(content)
    assert p.read_bytes()==content
    print(name,h)
