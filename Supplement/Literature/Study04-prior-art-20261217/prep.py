"""Assemble the register on the reviewer's machine with the read-only local study inputs."""
from pathlib import Path as P
import re,csv,json,hashlib
def read(p):return P(p).read_text('utf-8-sig')
def sha(p):return hashlib.sha256(P(p).read_bytes()).hexdigest()
loc=list(csv.reader(read('SourceData.tsv').splitlines(),delimiter='\t'))[1:]
base=P('../../Lead/Gap04')
access={x['key']:x for x in map(json.loads,read('Access.jsonl').splitlines())}
known={k:v for k,v in re.findall(r'@misc\{(\w+),\n([\s\S]*?)\n\}',read('../References.bib'))}
known['Cho']=known['ChoMar']
extra={
'CS':('Clément, François and Steinerberger, Stefan','Small gaps in the Ulam sequence','C. R. Mathématique 363 (2025), 941–949','10.5802/crmath.746'),
'Reg':('Pupaza Mateica, Eric Andrei','Regularity certificates for two-generator Ulam sequences with very long transients','Zenodo, 2 December 2026','10.5281/zenodo.24740667'),
'Sz26':('Shostka, Andrei','Supplement to The summand torus and two growth regimes of Ulam-type sequences','Zenodo, 8 December 2026, note supplement','10.5281/zenodo.24985500'),
'Sz261':('Shostka, Andrei','The summand torus and two growth regimes of Ulam-type sequences','Zenodo, 8 December 2026, growth.pdf','10.5281/zenodo.24985500'),
'Rig':('Gilson, Frank','Arithmetical Complexity and Forcing Absoluteness of Rigidity Phenomena for Ulam Sequences','arXiv 2511.13066v3, 10 September 2026',''),
'Struct':('Kuca, Borys','Structures in Additive Sequences','arXiv 1804.09594v1, 25 April 2018',''),
'KS18':('Kravitz, Noah and Steinerberger, Stefan','Ulam Sequences and Ulam Sets','arXiv 1705.01883v3, 27 August 2018',''),
'Finch':('Finch, Steven R.','Conjectures about s-Additive Sequences','Fibonacci Quarterly 29 (1991), 209–214',''),
'Finch2':('Akeran, Matthew','On some 1-additive sequences','OEIS A003668 manuscript, undated',''),
'Agaps':('Agama, Theophilus','Explicit bounds on gaps between consecutive terms in an addition chain','viXra 2506.0143v1, 22 June 2025',''),
'Purple':('Purple, Nicholas','Spectral Graph Theory','University of Chicago REU, 29 August 2019',''),
'HS12':('Hindman, Neil and Strauss, Dona','Algebra in the Stone-Čech Compactification: Theory and Applications','De Gruyter, 2nd rev. ed., 2012, ISBN 978-3-11-025623-9',''),
'Glass':('Glasscock, Daniel and Le, Anh N.','On sets of pointwise recurrence and dynamically thick sets','Ergodic Theory and Dynamical Systems 47, 116–164, online 30 July 2026, issue 2027','10.1017/etds.2026.10331'),
'Gaps':('{Mathematics Team Lead and Counterexample Hunter}','Long gaps in the Ulam sequence','GREEN-007, Study 02, 17 December 2026, internal AI manuscript',''),
'Pairs':('{Mathematics Team Lead and Proof Architect}','Pairs missing from the Ulam sequence','GREEN-007, Study 03, 17 December 2026, internal AI manuscript',''),
'Study04':('{Mathematics Team Lead and graph proof contributor}','What long Ulam gaps force','GREEN-007, Study 04, 17 December 2026, internal AI manuscript','')}
reg=['# Source register | Study 04 comparison','', 'All access on 17 December 2026. Links open the source used. Access.jsonl supplies the PDF fingerprints. Dates for earlier records were compared with the same-day register. PDF numbering is explicit where it differs from print. All comparisons are exploratory. None of the following external material is a Lean dependency.','']
bib=[]
for k,where,why in loc:
    url=access.get(k,{}).get('url','')
    if k in extra:
        author,title,venue,doi=extra[k]
        year=(re.findall(r'\b(?:19|20)\d{2}\b',venue) or [''])[0]
        if k=='Glass':year='2026'
    else:
        def field(f):
            v=re.search('  '+f+' = [{](.*)[}],?$',known[k],re.M)
            return v[1].strip('{}') if v else ''
        author,title,venue,doi,year=map(field,['author','title','howpublished','doi','year'])
        date=re.search(r'\d{4}-\d\d-\d\d',field('note').split('Accessed')[0])
        if date:venue+=', '+date[0]
    if year and year not in venue:venue+=', '+year
    assert title and author and venue
    keylink=url or '../../Lead/Gap0'+{'Gaps':'2','Pairs':'3','Study04':'4'}[k]+'/Paper/Paper.typ'
    reg+=['## '+k,'',author.replace('{','').replace('}','').rstrip('.')+'. ['+title+']('+keylink+'). '+venue+'.'+(' [DOI](https://doi.org/'+doi+').' if doi else ''),'',where+'. '+why,'']
    attrs={'author':author,'title':'{'+title+'}','year':year,'howpublished':venue,'doi':doi,'url':url,'urldate':'2026-12-17','note':where}
    bib.append('@misc{'+k+',\n'+',\n'.join('  '+a+' = {'+b+'}' for a,b in attrs.items() if b)+'\n}')
P('References.bib').write_text('\n\n'.join(bib)+'\n',encoding='utf8')
P('Sources.md').write_text('\n'.join(reg)+'\n',encoding='utf8')
files=['Paper/Paper.typ','Paper/Paper.pdf','Decision.md','SourcesReview.md','DensitySources.md','Proof/claims.json','Proof/Challenge.lean','Proof/ForceDefs.lean','Proof/ShiftDefs.lean','Proof/Cover.lean','Proof/Structure.lean','Proof/LocalGraph.lean','Proof/Escape.lean','Proof/Solution.lean','Density/Challenge.lean','Density/claims.json','Density/MassDefs.lean','Density/Solution.lean','Density/Gaps.lean','Density/Green007.lean','Density/ProbesTail.lean','Density/Splitting.lean']
inputs=[base/f for f in files]+[P('../../Lead')/('Gap0'+i)/f for i in ['2','3'] for f in ['Paper/Paper.typ','Proof/Solution.lean']]+[P('../../Lead/Gap03/Proof/Challenge.lean'),P('../References.bib')]
P('Internal.sha256').write_text(''.join(sha(p)+'  '+p.as_posix()+'\n' for p in inputs),encoding='utf8')
for a,b in [('Proof/Structure','../Gap03/Proof/Solution'),('Density/Gaps','../Gap02/Proof/Solution'),('Density/ProbesTail','Proof/Solution')]:
    assert sha(base/(a+'.lean'))==sha(base/(b+'.lean'))
for f in ['Proof/Challenge.lean','Density/Challenge.lean','Paper/Paper.pdf','Paper/Paper.typ','Proof/Solution.lean','Density/Solution.lean']:
    assert sha(base/f) in read(base/'Decision.md'), f
with P('Targets.tsv').open('w',encoding='utf8',newline='') as f:
    w=csv.writer(f,delimiter='\t')
    w.writerow(['Target','Declaration','Paper p.','Lean file and line in Lead/Gap04','Comparator statement with normalized whitespace, proof field removed','Comparators'])
    for i,stem,pg,refs in zip([1,2,3,4,5,6,7,8,13,14],['Cover','LocalGraph','LocalGraph','Escape','Escape','Solution','Solution','Solution','Solution','Solution'],[2,3,3,3,4,4,4,4,5,5],['Pairs F5, CS','Pairs F4, Fupper','Purple, Pairs F5','Ross, Fupper','Purple, Fupper','CS, Gibbs, Fgap, K26','Pairs, Study04 S6','Pairs, V21, K26','Gaps, HS12, Glass, K26, Shidden','Study04 S13']):
        d='Proof' if i<=8 else 'Density'
        ns=next(k for k,v in json.loads(read(base/d/'claims.json')).items() if v.startswith('S'+str(i)+'.'))
        name=ns.split('.')[-1]
        spec=read(base/d/'Challenge.lean').split('theorem '+name+' :',1)[1].split(':= by sorry',1)[0].strip()
        rel=d+'/'+stem+'.lean'
        file=read(base/rel)
        lineno=file[:file.index('theorem '+name+' :')].count('\n')+1
        w.writerow(['S'+str(i),ns,pg,rel+'#L'+str(lineno),' '.join(spec.split()),refs])
P('layout.typ').write_bytes(P('../layout.typ').read_bytes())
print(len(loc),'sources',len(access),'external PDF records',len(inputs),'local inputs')
