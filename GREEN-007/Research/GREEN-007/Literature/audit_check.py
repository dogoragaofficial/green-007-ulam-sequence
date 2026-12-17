"""Check source mapping, linked report, logs and optional local PDF download hashes."""
from pathlib import Path
import re, json, hashlib, sys, platform, importlib.metadata
import pypdf
def get(name):return Path(name).read_text(encoding="utf-8")
bib=get('References.bib')
refs=re.findall(r'^@misc\{(\w+),',bib,re.M)
reg=re.findall(r'^## (\w+) ·',get('Sources.md'),re.M)
body=get('Audit.typ')
cites=re.findall(r'@(\w+)',body)
assert len(refs)==len(set(refs))==len(reg)==32 and set(reg)==set(cites)==set(refs)
assert set(refs)==set(re.findall(r'^@misc\{(\w+),',get('Print.bib'),re.M))
q=[json.loads(line) for line in get('Queries.jsonl').splitlines()]
assert [r['id'] for r in q]==['Q'+str(i) for i in range(1,25)]
entries=[json.loads(l) for l in get('Access.jsonl').splitlines()]
pdfs={r['key']:r for r in entries if 'sha256' in r}
assert set(refs)-set(pdfs)=={'UM7','OEIS','U64','A25b'}
assert len(pdfs)==32
if '--files' in sys.argv:
    for k,r in pdfs.items():
        src=Path('tmp/pdfs',k+'.pdf').read_bytes()
        assert len(src)==r['bytes'] and hashlib.sha256(src).hexdigest()==r['sha256'],k
report=pypdf.PdfReader('Audit.pdf')
assert len(report.pages)==8
links=set()
for p in report.pages:
    assert len(p.extract_text())>800
    for a in p.get('/Annots',[]):
        target=a.get_object().get('/A',{}).get('/URI')
        if target:links.add(str(target))
urls=set(re.findall(r'url = \{([^}]+)\}',bib))
assert urls <= links,urls-links
print('Audit.pdf, 8 populated pages, all',len(urls),'bibliography URL destinations present')
print(len(refs),'bibliography keys, 32 source cards, 24 web query groups,',len(entries),'access records')
print(len(pdfs),'download hashes recorded. Checked against local downloads:', '--files' in sys.argv)
print('Python',platform.python_version(),*(p+' '+importlib.metadata.version(p) for p in ['pypdf','pypdfium2','Pillow']))
print('Document checks only. No proof verification.')
if '--map' in sys.argv:
    ordered=list(dict.fromkeys(cites))
    lines=['Number\tKey\tAuditPages\tFormalUse']
    for i,k in enumerate(ordered,1):
        pp=[str(n) for n,part in enumerate(body.split('#pagebreak()'),1) if k in re.findall(r'@(\w+)',part)]
        lines.append(f'{i}\t{k}\t{",".join(pp)}\tNone. Formalize separately before any mathematical use.')
    Path('Citations.tsv').write_text('\n'.join(lines)+'\n',encoding='utf-8')
