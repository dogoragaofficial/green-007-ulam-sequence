from inputs import *
import sys,re,shutil
root=Path(sys.argv[1]).resolve()
root.mkdir()
research=root/'Research'
def dump(f,obj):
    write(f,(json.dumps(obj,ensure_ascii=False,indent=2,sort_keys=True)+'\n').encode())
def write(f,b):
    assert f.resolve().is_relative_to(root) and not f.is_symlink()
    f.parent.mkdir(exist_ok=True,parents=True)
    if f.is_file(): assert f.read_bytes()==b,f
    else:
        with f.open('xb') as t:t.write(b)
def digest(f):
    with f.open('rb') as u:return hashlib.file_digest(u,'sha256').hexdigest()
def copy(s,t):write(t,s.read_bytes())
def norm(f):return f.relative_to(root).as_posix()
def safe(s):
    assert re.fullmatch(r'[\w+/.()& ,@-]+',s) and not s.startswith('/') and '..' not in s.split('/'),s
# The dated project holds all versions of research files. Exclude software, external full text,
# build products, redundant test extractions and duplicate web caches.
full={'lean-toolchain','SHA256SUMS','E01-SHA256SUMS'}
ext={'.md','.py','.lean','.toml','.tsv','.gz','.log','.csv','.txt','.err','.sha256','.json','.jsonl','.js','.cpp','.sh','.typ','.bib','.pdf'}
for f in sorted(g.rglob('*')):
    if not f.is_file() or {'.lake','__pycache__','.git','Cache','Weighted01-2026-12-17-check'}.intersection(f.parts):continue
    k=f.relative_to(g).as_posix()
    if k in ['Independent/Green-source.pdf','Independent/Steinerberger-v6.pdf','Independent/OEIS-A002858.txt','Independent/Crossref-288.json']:continue
    if f.name in full or f.suffix in ext or k=='Lead/Gap02/observed.png':
        assert not f.is_symlink() and f.resolve().is_relative_to(g)
        copy(f,research/f.relative_to(kit))
for name in ['STANDARD.md','verify.py','integrity.py']:copy(kit/name,research/name)
for f in sorted((kit/'PaperTemplate').glob('*')):
    if f.is_file() and f.suffix in {'.md','.py','.typ','.bib','.txt'}:copy(f,research/'PaperTemplate'/f.name)
for folder in ['01','02','03','03b','04']:
    target='Study'+{'03':'03-superseded','03b':'03'}.get(folder,folder)
    for f in (out/('GREEN-007-study'+folder)).glob('*'):
        if f.is_file() and f.suffix in ['.md','.json']:copy(f,root/'History'/target/f.name)
for f in out.glob('*'):
    if f.is_file() and f.suffix in {'.log','.py'} and (f.name.startswith('GREEN-007-') or f.name in ['pack01.py','packChecked01.py','study01-build.log']):copy(f,root/'History'/'Build'/f.name)
known={}
for p in sorted(root.rglob('*')):
    if p.is_file():known.setdefault(digest(p),norm(p))
sets={}
for label,z in archives.items():
    record={'filename':z.name,'zip_hash':digest(z),'files':{}}
    with zipfile.ZipFile(z) as f:
        assert len(f.namelist())==len(set(f.namelist()))
        for i in f.namelist():
            safe(i)
            data=f.read(i)
            h=sha(data)
            if label in ['study-04','note','study-01','study-02','study-03b','study-03']:
                p=research/i
                if label=='study-04' and i in ['SHA256SUMS.json','START.md']:
                    p=research/('Study04-manifest.json' if i=='SHA256SUMS.json' else 'Study04-index.md')
                if label=='note' and i=='SHA256SUMS.json':p=research/'Working-note-manifest.json'
                if p.exists() and digest(p)!=h:p=root/'History'/'Versions'/label/i
                if not p.exists() and label not in ['study-04','note']:p=None
            else:p=None
            if p is None:
                p=root/known[h] if h in known else root/'History'/'Versions'/label/i
            write(p,data)
            known.setdefault(h,norm(p))
            record['files'][i]=[norm(p),h]
    sets[label]=record
    print(label,len(record['files']),record['zip_hash'],flush=True)
dump(root/'Edition'/'Snapshots.json',sets)
# Check that we have every local version of the papers as delivered.
for n,sub in [('01','Correspondence01/Paper01'),('02','Lead/Gap02/Paper'),('03b','Lead/Gap03/Paper'),('04','Lead/Gap04/Paper')]:
    d=out/('GREEN-007-study'+n)
    assert digest(next(p for p in d.glob('*.pdf') if p.name!='Observed-gaps.pdf'))==digest(research/'GREEN-007'/sub/'Paper.pdf')
    rec=next(d.glob('*receipt.md'))
    assert digest(rec)==digest(research/'GREEN-007'/sub.split('/Paper')[0]/('Decision01.md' if n=='01' else 'Decision.md'))
assert digest(out/'GREEN-007-working-note-01.pdf')==digest(research/'GREEN-007/Paper.pdf')
assert digest(out/'GREEN-007-study02/Observed-gaps.pdf')==digest(research/'GREEN-007/Lead/Gap02/Observed-gaps.pdf')
assert len(list((research/'Runs').glob('run-*')))==20
print('All source snapshots mapped. Unique archived files',len(known))
for p in sorted((root/'History/Versions').rglob('*')):
    if p.is_file():print(norm(p))
