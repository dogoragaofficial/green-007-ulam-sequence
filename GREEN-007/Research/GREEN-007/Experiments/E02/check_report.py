"""Editorial readback. Check the displayed witnesses against the saved rows."""
from decimal import Decimal
import csv, json, re
from pathlib import Path
src=Path('Findings.md').read_text()
data=json.loads(Path('run/summary.json').read_text())
with open('run/triples.tsv') as f:
    rows={(r['angle'],int(r['x'])):r for r in csv.DictReader(f,delimiter='\t')}
def need(v,msg):
    if not v: raise ValueError(msg)
def num(s): return int(s.replace(',',''))
keys=[data['A']['first_failure']['x'],data['A']['worst']['x'],data['B']['worst']['x']]
table=[r for r in src.splitlines() if re.match(r'^\| \d',r)]
need(len(table)==3,'witness rows')
for line,x in zip(table,keys):
    c=[e.strip() for e in line.split('|')[1:-1]]
    a=rows['A',x]; b=rows['B',x]
    need([num(v) for v in c[:3]]==[int(a[k]) for k in ('x','a','b')],'triple')
    need(c[3:]==[format(Decimal(z),'.12f') for z in [a['d_x'],a['d_a'],a['d_b'],b['max_deviation_rad']]],'deviations')
for angle in 'AB':
    item=data[angle]
    for v in [item['worst']['deviation_rad'],item['nearest_triple']['margin_to_cutoff_rad']]:
        need(format(Decimal(v),'.15f') in src,'headline values')
    need(f"{item['passes']}/{item['triples']}" in src,'headline count')
for k in ('old_count','new_count','total_count','first_new','last'):
    need(format(data[k],',') in src,k)
for doc in ('Findings.md','README.md','Protocol.md'):
    for path in re.findall(r'\]\(([^)]+)\)',Path(doc).read_text()):
        need(Path(path).is_file(),path)
print('Report table, headline counts, margins, population and local links agree with the files.')
