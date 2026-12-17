"""Verify saved records or reconstruct a dated extraction. Python 3.11+ with assertions."""
from pathlib import Path
import json, csv, sys, hashlib, collections, re, shutil
import importlib.util
from html.parser import HTMLParser
from urllib.parse import unquote
if not __debug__:raise SystemExit('Run without -O')
sys.dont_write_bytecode=True
home=Path(__file__).resolve().parents[1]
research=home/'Research'
catalog=json.loads((home/'Edition/Snapshots.json').read_bytes())
def sha(f):
    with f.open('rb') as u:return hashlib.file_digest(u,'sha256').hexdigest()
def local(base,k):
    assert '\\' not in k and ':' not in k and '..' not in Path(k).parts,k
    q=base/k
    assert q.resolve().is_relative_to(base) and q.is_file() and not q.is_symlink(),q
    return q
def recover(key,dest):
    record=catalog[key]
    dest=Path(dest).resolve()
    assert not dest.is_relative_to(home) and not dest.exists(),'Use a new folder outside the archive'
    dest.mkdir()
    for name,(src,h) in record['files'].items():
        f=local(home,src)
        assert sha(f)==h
        q=dest/name
        assert q.resolve().is_relative_to(dest) and ':' not in name and '\\' not in name and not q.exists()
        q.parent.mkdir(exist_ok=True,parents=True)
        with f.open('rb') as a,q.open('xb') as b:shutil.copyfileobj(a,b)
        assert sha(q)==h
    print(key,len(record['files']),'original member paths and contents restored to',dest)
def audit():
    root=json.loads((home/'SHA256SUMS.json').read_bytes())
    allnames={f.relative_to(home).as_posix() for f in home.rglob('*') if f.is_file()}
    assert allnames==set(root)|{'SHA256SUMS.json'},'Unexpected or missing files. Check a fresh extraction.'
    for k,h in root.items():
        assert sha(local(home,k))==h,k
    print(len(root),'file hashes match the outer inventory')
    inner=json.loads((research/'SHA256SUMS.json').read_bytes())
    assert inner=={k[9:]:h for k,h in root.items() if k.startswith('Research/') and k!='Research/SHA256SUMS.json'}
    for key,row in catalog.items():
        for name,(k,h) in row['files'].items():assert root[k]==h,(key,name)
        if key.startswith('study-') or key=='note':
            m=json.loads((home/row['files']['SHA256SUMS.json'][0]).read_bytes())
            assert m=={k:h for k,(p,h) in row['files'].items() if k!='SHA256SUMS.json'},key
    print(len(catalog),'archived file sets accounted for')
    assert root['Research/verify.py']=='0df26a66bba41f2632d31566ff9fb2d075eaaa4b1f6761ffdc129b0075eca2bc'
    spec=importlib.util.spec_from_file_location('records',research/'verify.py')
    v=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(v)
    byname=collections.defaultdict(list)
    for d in sorted((research/'Runs').iterdir()):
        cfg=v.check_inputs(d/'Sources')
        files=v.read(d/'source-sha256.json')
        assert {k.name:sha(k) for k in (d/'Sources').iterdir()}==files
        report=v.read(d/'report.json')
        v.check_report(report,cfg)
        assert set(report['report']['kernel_reports'])==v.KERNELS
        assert v.COMMIT in (d/'lean-version.txt').read_text('utf8')
        for n in cfg['theorem_names']:byname[n].append((d,files))
    with (home/'Edition/Claim-register.tsv').open(encoding='utf8',newline='') as fp:
        rows=list(csv.DictReader(fp,delimiter='\t'))
    assert len(rows)==len(byname)==50 and {r['Lean name'] for r in rows}==set(byname)
    assert collections.Counter(r['Scope'] for r in rows)=={'Study 01':15,'Study 02':5,'Study 03':14,'Study 04':14,'Working note':2}
    for r in rows:
        n=r['Lean name']
        (a,f),(b,h)=byname[n]
        assert f==h and a!=b
        assert {a,b}=={local(home,r[q]).parent for q in ['Original','Repeat']}
        for q in ['Target','Source','Inventory','Reproduction']:local(home,r[q])
        src=home/r['Source']
        assert n.split('.')[-1] in src.read_text('utf8').splitlines()[int(r['Line'])-1]
        assert n in v.read(home/r['Inventory'])
        for filename,digest in f.items():assert sha(local(src.parent,filename))==digest
    print('20 saved reports with all six checker results. Matching snapshots for 48 study declarations and 2 working-note targets.')
    class Inspect(HTMLParser):
        def __init__(self):
            super().__init__();self.ids=set();self.urls=[]
        def handle_starttag(self,tag,attrs):
            args=dict(attrs)
            if 'id' in args:
                assert args['id'] not in self.ids
                self.ids.add(args['id'])
            if tag=='a':self.urls.append(args['href'])
    html=Inspect()
    html.feed((home/'02 - Research index.html').read_text('utf8'))
    for ref in html.urls:
        if ref.startswith('#'):assert ref[1:] in html.ids,ref
        else: local(home,unquote(ref))
    print(len(html.urls),'local index links checked.')
    for line in (home/'Edition/Guide-review.md').read_text('utf8').splitlines():
        m=re.fullmatch(r'([a-f0-9]{64})  (.+)',line)
        if m:assert root[m.group(2)]==m.group(1)
    print('This reads recorded evidence. It does not rerun Lean, establish novelty or resolve the open questions.')
if __name__=='__main__':
    if len(sys.argv)==1:audit()
    elif sys.argv[1:]==['list']:
        for k,r in catalog.items():print(k,len(r['files']),r['filename'])
    elif len(sys.argv)==4 and sys.argv[1]=='restore':recover(sys.argv[2],sys.argv[3])
    else:raise SystemExit('Usage: python -B -X utf8 Edition/check.py [list | restore KEY NEW_FOLDER]')
