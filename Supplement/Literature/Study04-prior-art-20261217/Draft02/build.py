from pathlib import Path as P
import re,typst,hashlib
t=P('Review.typ').read_text('utf8')
used=set(re.findall(r'@(\w+)',t))
records={m[1]:m[0] for m in re.finditer(r'@misc\{(\w+),\n[\s\S]*?\n\}',P('References.bib').read_text('utf8'))}
def shorten(k):
    z=records[k]
    z=re.sub(r',\n  note = \{.*\}', '', z)
    if '  doi =' in z:z=re.sub(r',\n  url = \{.*\}', '', z)
    if k=='HS12':z=re.sub(r',\n  url = \{.*\}', '', z)
    if k in ['S26','K26']:z=re.sub(r',\n  url = \{.*\}', '', z)
    z=z.replace('  howpublished = ', '  note = ')
    return z
P('Selected.bib').write_text('\n\n'.join(shorten(k) for k in sorted(used))+'\n',encoding='utf8')
data,w=typst.compile_with_warnings('Review.typ',root=str(P.cwd()),ignore_system_fonts=True)
if w:raise ValueError(w)
P('Review.pdf').write_bytes(data)
print(len(used),'cited sources',len(data),'bytes',hashlib.sha256(data).hexdigest())
