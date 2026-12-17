"""Build the portable static catalogue and claim table using standard Python only."""
from pathlib import Path
from html import escape as esc
from urllib.parse import quote
import csv, json, re,hashlib
home=Path(__file__).resolve().parents[1]
research=home/'Research'
g=research/'GREEN-007'
def load(p):return json.loads(p.read_bytes())
def rel(p):return p.relative_to(home).as_posix()
def clean(p):return p.read_text('utf-8-sig')
def link(p,t):
    assert p.is_file(),p
    return '<a href="'+quote(rel(p))+'">'+esc(t)+'</a>'
def ah(p,t):return link(g/p,t)
def nav(pairs):return ' '.join(ah(p,t) for p,t in pairs)
def part(t):return '<h3>'+esc(t)+'</h3>'
def anchor(t):return '<a href="#top">Back to top</a>'
sections=[
('01','Counting the classical Ulam sequence','Correspondence01/Paper01','Correspondence01/Record.md','Correspondence01/Paper01/ManuscriptReview.md','Correspondence01/Decision01.md','15 declarations. The increasing sequence, the membership table and their counts agree.'),
('02','Long gaps in the Ulam sequence','Lead/Gap02/Paper','Lead/Gap02/Record.md','Lead/Gap02/Paper/Review.md','Lead/Gap02/Decision.md','5 declarations. The count and total excess conditions are sufficient. Whether the sequence meets them is open.'),
('03','Pairs missing from the Ulam sequence','Lead/Gap03/Paper','Lead/Gap03/Record.md','Lead/Gap03/Paper/Review.md','Lead/Gap03/Decision.md','14 declarations. Only the sums must be inside the gap. Sharpness concerns the auxiliary cover. Use the corrected release.'),
('04','What long Ulam gaps force','Lead/Gap04/Paper','Lead/Gap04/Record.md','Lead/Gap04/Paper/Review.md','Lead/Gap04/Decision.md','14 declarations. The threshold depends on the finite demand. The persistence result assumes failure of positive lower density.')]
groups=[
('01','V1 V2 V3 V4','Construction01/Compare01','Construction01/Reproduction01.md','24g633o0 g4fxot4c'),
('01','E2 C2 E1','Correspondence01/Enumeration/Compare01','Correspondence01/Enumeration/Reproduction01.md','jwor1vpk qx1pk45c'),
('01','R2p R2a R2b R1','Correspondence01/Indexing/Compare01','Correspondence01/Indexing/Reproduction01.md','6qg8grkk yt6m80ga'),
('01','C1 C3 C4 C5','Correspondence01/Counting/Compare01','Correspondence01/Counting/Reproduction01.md','t_f6uqcn hajp18wy'),
('02','1 2 3 4 5','Lead/Gap02/Proof','Lead/Gap02/Reproduction.md','mp84we_y l34c4pmf'),
('03','F0 F1 F2 F3 F4 F5 F6 F7 F8 F9','Lead/Gap03/Proof','Lead/Gap03/Reproduction.md','jeurv77l 0e15k81g'),
('03','F10 F11 F12 F13','Lead/Gap03/Bounds','Lead/Gap03/BoundReproduction.md','z_syrydx lvx4mkxr'),
('04','S1 S2 S3 S4 S5 S6 S7 S8','Lead/Gap04/Proof','Lead/Gap04/Reproduction.md','he7ii16a qexmls6r'),
('04','S9 S10 S11 S12 S13 S14','Lead/Gap04/Density','Lead/Gap04/DensityReproduction.md','ng3nbc7c 6q65mvka'),
('Note','P1 P2','Lead/Proof','Lead/PhaseReproduction.md','8xq1lfay 4h6aegax')]
H=['''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>GREEN-007 · Research index</title>
<style>
*{box-sizing:border-box}html{scroll-padding-top:12px}body{background:#f5f7f5;color:#142f40;font:16px/1.53 system-ui,sans-serif;margin:0}main{max-width:1080px;padding:0 30px 60px;margin:auto}header{background:#102e40;color:#fff;padding:35px max(30px,calc(50vw - 510px)) 32px}h1,h2,h3{font-family:Georgia,serif;line-height:1.18}h1{font-size:clamp(34px,6vw,58px);margin:16px 0 8px}h2{font-size:32px;margin:48px 0 12px}h3{font-size:22px;margin:9px 0}h4{margin:2em 0 .4em}p{margin:.65em 0;max-width:82ch}header p{color:#d7e9ed}a{color:#00665b;text-decoration-thickness:1px;text-underline-offset:3px;overflow-wrap:anywhere}a:hover{color:#8e421b}header a{color:#a1e9d8}header a:hover{color:white}nav,.links{display:flex;flex-wrap:wrap;gap:8px 18px;font-size:14px;font-weight:600}nav{margin:22px 0 0}strong,summary{font-weight:650}small,.badge{font:700 12px system-ui;letter-spacing:1.4px;text-transform:uppercase;color:#00695f}header small{color:#a1e9d8}section{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(370px,100%),1fr));gap:16px;margin-top:18px}article,details{background:#fff;border:1px solid #d5e0dc;border-radius:6px;overflow-wrap:anywhere}article{padding:21px;display:flex;flex-direction:column}article p{margin:0 0 16px;font-size:15px}.links{margin-top:auto}summary{cursor:pointer;padding:12px 16px}summary:hover{background:#e8f4ef}details{margin:.36rem 0}details p,details .links{margin:0 16px 14px}pre,code{font:14px/1.6 Consolas,monospace;white-space:pre-wrap;overflow-wrap:anywhere}pre{padding:16px;max-height:58vh;overflow:auto;background:#f5f8f8;margin:0 14px 14px}.id{display:inline-block;color:#00695f;min-width:76px;font-weight:bold;font-size:13px}.note{border-left:3px solid #aa5a1f;background:#fff2df;padding:14px 20px;margin-top:22px;max-width:none}input{font:inherit;width:100%;margin-top:7px;border:1px solid #7d9999;color:inherit;padding:12px 16px;background:white;border-radius:5px}label{display:block;color:#164b4f;font-weight:600}.filter{margin:26px 0}output{color:#465d65;font-size:14px}.navlink{margin:15px 0;display:block;font-size:14px}footer{margin-top:46px;color:#52666b;font-size:14px}li{margin:8px 0}summary code{font-size:14px}button{font:inherit} @media(max-width:600px){main{padding:0 16px 36px}header{padding:24px 16px}.id{display:block;min-width:0}h2{font-size:27px}}
</style><header id="top"><small>GREEN-007 &nbsp; / &nbsp; Research index &nbsp; / &nbsp; 17 December 2026</small><h1>The Ulam sequence</h1>
<p>Explore the four studies, inspect a proof or read the dated notes. This index works offline after extraction. Open the PDF for typeset mathematics.</p><nav>''',link(home/'01 - The Ulam sequence.pdf','Read the 37-page volume'),'''<a href="#studies">Studies</a><a href="#trail">Research trail</a><a href="#claims">Lean claims</a><a href="#notes">Notebook</a><a href="#checks">Reproduction</a></nav></header><main>
<p class="note"><strong>Partial results.</strong> The team has not settled the density or Fourier questions. The 48 declarations in the four studies passed the Lean checks and independent AI reproduction. Human peer review is pending. The separate working note and follow-up investigations have narrower status.</p>
<h2 id="studies">The four studies</h2><p>Read the release decision for the precise scope. Each source link opens the original Typst file. Its bibliography, layout and build script are in the same folder.</p><section>''']
for num,title,d,rec,rev,receipt,desc in sections:
    H+=['<article><span class="badge">Study '+num+'</span>'+part(title)+'<p>'+desc+'</p><div class="links">',
        nav([(d+'/Paper.pdf','Paper'),(d+'/Paper.typ','Source'),(d+'/References.bib','Bibliography'),(rec,'Record'),(rev,'Review'),(receipt,'Decision')]),
        '<a href="#s'+num+'">Claims</a></div></article>']
H+=['</section><h2 id="trail">Research trail</h2><p>These links include unsuccessful tests, discarded approaches and later corrections. For an in-page text view, expand a file in the notebook below.</p><section>']
trail=[
('Original question and first audit','Study scope, strict increase, definitions and objections.',[('Research.md','Research log'),('Review.md','Decision log'),('Independent/Initial-Audit.md','Initial audit'),('Formal/README.md','Formal specification'),('Independent/2026-12-17-Spec-01/Specification-Review.md','Specification review')]),
('Literature and citations','The literature audit and later source reviews are dated research records. Absence of a match does not establish priority.',[('Literature/Audit.pdf','Audit'),('Literature/Search.md','Search method'),('Literature/Sources.md','Register'),('Literature/References.bib','Bibliography'),('Lead/Gap02/SourcesReview.md','Study 02'),('Lead/Gap03/SourcesReview.md','Study 03'),('Lead/Gap04/SourcesReview.md','Study 04'),('Lead/Gap04/DensitySources.md','Persistence')]),
('Fourier working note','Two conditional residue statements passed the mechanical checks. Full manuscript approval was withheld. They are separate from the 48.',[('Paper.pdf','Note'),('Paper.typ','Source'),('References.bib','References'),('Lead/Protocol.md','Protocol'),('Lead/InterimReview.md','Review'),('Lead/InterimRecheck.md','Recheck'),('Lead/PhaseReproduction.md','Reproduction')]),
('Parent chains and phases','The first scan and the next block with fixed angles. Only finite data are reported.',[('Experiments/Findings.md','First scan'),('Lead/E01Audit/Record.md','Path audit'),('Experiments/E02/Protocol.md','Frozen test'),('Experiments/E02/Findings.md','Second scan'),('Experiments/E02/run/triples.tsv','Triples'),('Lead/Gap01/Record.md','Comparison')]),
('Growth and countermodels','Candidate bounds, alternative sums, regroupings and the danger of dropping the greedy rule.',[('Architect/Growth-v02.md','Growth'),('Architect/Protected-v05.md','Protected pairs'),('Challenges/Challenges-2026-12-17.md','Stress test'),('Challenges/Weighted01/Weighted01.md','Weighted proposal')]),
('The gap experiment','A finite extension through 67,108,863. The full table is about 101 MB uncompressed.',[('Lead/Gap02/Observed-gaps.pdf','Figure'),('Lead/Gap02/Protocol.md','Protocol'),('Lead/Gap02/IndependentData/Review.md','Recount'),('Lead/Gap02/Extend/Result.md','Results'),('Lead/Gap02/Extend/run01/terms.tsv','Term table')]),
('Mixed pairs and the correction','Read the attribution correction with the original survey. It affects the label assigned to a shift.',[('Architect/GapForcing01/GapForcing.md','Survey'),('Lead/Gap03/Math/Audit.md','Argument audit'),('Lead/Gap03/Data/Review.md','Correction'),('Lead/Gap03/Data/run01/corrected.json','Corrected counts'),('Lead/Gap03/Packaging.md','Release history')]),
('From a graph to a density criterion','How the linked-shift argument arose and what the independent reviewers checked.',[('Lead/Gap04/Graph/Graph-2026-12-17.md','Derivation'),('Lead/Gap04/Graph/Splitting-2026-12-17.md','Splitting'),('Lead/Gap04/Reference/Approval.md','S1–S8 approval'),('Lead/Gap04/DensityReference/Approval.md','S9–S14 approval')]),
('Reuse I · Selecting values','The nearest choices for the two coordinates are separate assignments. No simultaneous matching is certified.',[('Experiments/Reuse01/Protocol.md','Protocol'),('Experiments/Reuse01/Findings.md','Findings'),('Experiments/Reuse01/run/blocks.tsv','Block counts'),('Experiments/Reuse01/run/exceptions.tsv','Exceptions'),('Experiments/Reuse01/run/probes.tsv','Fixed probes')]),
('Reuse II · Available values','The proposed location and packing bounds remain unproved. P1 and P2 here are different from P1 and P2 in the working note.',[('Architect/Reuse01/Reuse.md','Proposals'),('Architect/Reuse01/Record.md','Record'),('Architect/Reuse01/reuse.tsv','Shared value'),('Architect/Reuse01/selection.tsv','Selection')])]
for title,t,pairs in trail:H+=['<article>'+part(title)+'<p>'+esc(t)+'</p><div class="links">'+nav(pairs)+'</div></article>']
H+=['''</section><h2 id="claims">Claim register</h2>
<p>Open a row to read the registered description and find the proof, comparison target, reviewer and both raw reports. The Lean signature controls over informal shorthand. In S1 there are at most two active linked shifts. The zero shift is disabled.</p>
<div class="filter"><label for="q">Find a claim or a research note</label><input id="q" type="search" placeholder="Try manyPairs, budget, 1,550 or Fourier"><output id="found" aria-live="polite"></output> &nbsp; <a href="#notes">See matching notes</a></div>''']
rows=[]
prev=None
for num,codes,folder,review,runs in groups:
    pkg=g/folder
    a,b=[research/'Runs'/('run-'+v) for v in runs.split()]
    ca=load(pkg/'claims.json')
    names=load(pkg/'comparator.json')['theorem_names']
    assert list(ca)==names and len(names)==len(codes.split())
    assert load(a/'source-sha256.json')==load(b/'source-sha256.json')
    for f,h in load(a/'source-sha256.json').items():
        for d in (pkg,a/'Sources',b/'Sources'):assert hashlib.sha256((d/f).read_bytes()).hexdigest()==h
    if num!=prev:
        H.append('<h3 id="s'+num+'">'+('Study '+num if num!='Note' else 'Working note · interim checks only')+'</h3>')
        prev=num
    for code,n in zip(codes.split(),names):
        simple=n.split('.')[-1]
        pattern=r'(?m)^theorem\s+«?'+re.escape(simple)+r'»?(?:\s|:)'
        impl=[p for p in pkg.glob('*.lean') if p.name!='Challenge.lean' and re.search(pattern,clean(p))]
        assert len(impl)==1,(n,impl)
        f=impl[0]
        lineno=1+clean(f)[:re.search(pattern,clean(f)).start()].count('\n')
        items=[(f,'Proof · '+f.name+' line '+str(lineno)),(pkg/'Challenge.lean','Target'),(pkg/'claims.json','Inventory'),(g/review,'Reproduction'),(a/'report.json','First report'),(b/'report.json','Repeat report')]
        name='Study '+num if num!='Note' else 'Working note'
        desc=ca[n]
        if n.endswith('.coverTwo'):desc=desc.replace('A gap has two linked shifts','A gap has at most two active linked shifts')
        H.append('<details class="claim"><summary><span class="id">'+esc(code)+'</span><code>'+esc(n)+'</code></summary><p>'+esc(desc)+'</p><div class="links">'+' '.join(link(p,t) for p,t in items)+'</div></details>')
        rows.append([name,code,n,desc,lineno]+[rel(p) for p,t in items])
assert len(set(row[2] for row in rows))==len(rows)==50
with (home/'Edition/Claim-register.tsv').open('w',encoding='utf8',newline='') as f:
    sw=csv.writer(f,delimiter='\t',lineterminator='\n')
    sw.writerow(['Scope','Label','Lean name','Description','Line','Source','Target','Inventory','Reproduction','Original','Repeat'])
    sw.writerows(rows)
H+=['<h2 id="notes">Research notebook</h2><p>Original Markdown records, including earlier decisions and superseded proposals. Dates and conclusions reflect each document’s own stage. Use the PDF for typeset formulas.</p><div class="navlink"><a href="#q">Change search</a> &nbsp; '+link(home/'Edition/Claim-register.tsv','Downloadable claim register')+'</div>']
for p in sorted(g.rglob('*.md'),key=lambda f:rel(f).lower()):
    raw=clean(p)
    H+=['<details class="noteitem"><summary>'+esc(p.relative_to(g).as_posix())+'</summary><div class="links">'+link(p,'Original file')+'</div><pre>'+esc(raw)+'</pre></details>']
H+=['<h2 id="checks">Verify and reproduce</h2><p>Use an unchanged extraction for integrity checks and a second copy for rebuilding. Earlier release decisions apply to the original versions only.</p><div class="links">',link(home/'00 - Start here.txt','Start here'),link(research/'START.md','Commands'),link(research/'STANDARD.md','Verification standard'),link(home/'Edition/Snapshots.json','Snapshot map'),link(home/'Edition/Guide-review.md','Guide review'),anchor('top'),'''</div><footer>Mathematics Team Lead · AI compilation · 17 December 2026 · No external submission</footer></main>
<script>
const q=document.getElementById('q'),out=document.getElementById('found'),list=[...document.querySelectorAll('details')].map(e=>[e,e.textContent.toLowerCase()]);
function filter(){let t=q.value.trim().toLowerCase(),a=0,b=0;for(let [e,s] of list){e.hidden=!s.includes(t);if(!e.hidden){if(e.classList.contains('claim'))a++;else b++;}}out.textContent=a+' claim entries and '+b+' notes shown';}
q.addEventListener('input',filter);filter();
</script></html>''']
(home/'02 - Research index.html').write_text('\n'.join(H),encoding='utf-8',newline='\n')
print(len(rows),'claims and',len(list(g.rglob('*.md'))),'notebook entries')
