from pathlib import Path
import json, hashlib, shutil
p = Path(__file__).resolve().parent
proj=p.parent
read=lambda f: json.loads(f.read_text(encoding="utf-8"))
digest=lambda f: hashlib.sha256(f.read_bytes()).hexdigest()
base=proj/'Construction01'
review=proj/'Independent'/'2026-12-17-Spec-01'
assert digest(review/'Specification-Review.md')=='c8e00dc47c375a85ab5e7c524fc89537136f64f4095f1fcfb27ac8a1d488077e'
assert digest(base/'Green007.lean')==digest(base/'Author'/'Green007.lean')==digest(proj/'Formal'/'Spec'/'Green007.lean')=='3a10dff6ffbb3bd08ef5f06e103de87cf912d1dc5975d0a69f169e6b39df2464'
assert digest(base/'Author'/'Solution.lean')=='4f3b6739b6c47406b73f70fdcc8c973af5094e5561d610f32647daea64a42de0'
assert digest(base/'claims.json')==digest(base/'Author'/'claims.json')
def put(f,data):
    if f.exists(): assert f.read_bytes()==data, f
    else: f.write_bytes(data)
def save(f,data): put(f,(json.dumps(data,ensure_ascii=False,indent=2)+'\n').encode())
for name in ['Green007.lean','claims.json','lakefile.toml','lake-manifest.json','lean-toolchain','Solution.lean']:
    data=(base/'Author'/name).read_bytes()
    if name=='lakefile.toml':data+=b'\n[[lean_lib]]\nname = "Challenge"\n'
    put(base/'Compare01'/name,data)
c=read(proj/'Lead'/'Proof'/'comparator.json')
c['theorem_names']=list(read(base/'claims.json'))
save(base/'Compare01'/'comparator.json',c)
targets=read(base/'TargetMap.json')['targets']
stock={t['id']:(next(iter(t['candidateTheorems'])),t['wording']) for t in targets if t['id'] not in ('D','L')}
rows={
'R1':('uniquePositive','For all Greedy u,v and every natural i with i ≥ 1, u i = v i. No constraint at index 0.'),
'R2p':('pairShift','For every u : Nat → Nat and all natural n,x, UniqueIndexSum u n x iff OnePair (fun k => u (k+1)) n x.'),
'R2a':('greedyShift','For every u : Nat → Nat, Greedy u iff IsUlam (fun k => u (k+1)).'),
'R2b':('exactImage','For every v : Nat → Nat, IsUlam v iff there exists u with Greedy u and (fun k => u (k+1)) = v.'),
'C4':('indexCard','For every Greedy u and every natural N there exists a list without repetition whose entries are exactly the positive i with u i ≤ N and whose length is A N.'),
'C5':('valueCard','For every Greedy u and every natural N there exists a list without repetition whose entries are exactly the positive x ≤ N attained at a positive index of u and whose length is A N.'),
'D1':('realBridge','For all C : Nat → Nat, PositiveNatural C iff there is a strictly positive real limit of (C N : ℝ) / (N : ℝ) as N tends to infinity.'),
'D2':('anyRealBridge','For all C : Nat → Nat, (∃ d, RealCut d ∧ Converges C d) iff there is a real limit of (C N : ℝ) / (N : ℝ) as N tends to infinity, without requiring positivity.')}
stock.update({k:('Green007.Proofs.'+name,desc) for k,(name,desc) in rows.items()})
groups={'Enumeration':['E2','C2','E1'],'Indexing':['R2p','R2a','R2b','R1'],'Counting':['C1','C3','C4','C5'],'Analysis':['G1','G2','G3','D1','D2']}
for folder,ids in groups.items():
    (p/folder).mkdir(exist_ok=True)
    save(p/folder/'claims.json',dict(stock[i] for i in ids))
save(p/'Inventory.json',{k:{'theorem':name,'scope':desc,'phase':'draft pending review' if k.startswith('V') else 'registered only'} for k,(name,desc) in stock.items()})
save(p/'basis.json',{str(f.relative_to(proj).as_posix()):digest(f) for f in [review/'Specification-Review.md',review/'ReviewSignatures.lean',proj/'Independent'/'IndependentRule.lean',base/'Green007.lean',base/'TargetMap.json',base/'Author'/'Solution.lean']})
print('Four draft input hashes checked. Registered',len(stock),'separate targets, without changing the existing specification.')
