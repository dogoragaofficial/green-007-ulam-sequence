# GREEN-007 | Gap02 independent proof reproduction

**Technical review passed for the five registered declarations only.** Internal AI reviewer gap_reference, 17 December 2026, 12:04–12:05 CET. The independent specification was prepared and recorded before the original comparator run. I inspected the submitted solution only at this subsequent reproduction step. I authored no part of the proof. Manuscript review and release checks are separate. No human review.

## Replay and evidence

Before replay I inspected the frozen sources, import graph, comparator policy, Lake configuration, empty package list, toolchain pin and runner. The TOML retains the earlier package name `counting01`. This introduces no package dependency. Every library on the proof side treats warnings as errors. Challenge imports GapDefs only. Its five expected admissions are independent specifications, unreachable from Solution. The latter imports GapDefs and Counting. Counting uses Enumeration and Indexing, which lead through Construction, Green007 and IndependentRule to Init. I saw no prohibited shortcuts.

I ran the following from the Windows host. The runner staged a fresh temporary directory from the first source snapshot, without compiled objects, and executed `lake comparator --paranoid --json` on Linux. Exit status 0.

```powershell
rtk proxy wsl.exe -d Ubuntu --cd /mnt/c/Users/Mathias/OpenBot/Shared/MathVerification --exec python3 verify.py Runs/run-mp84we_y/Sources
```

| Evidence under MathVerification | SHA-256 |
|---|---|
| verify.py | `0df26a66bba41f2632d31566ff9fb2d075eaaa4b1f6761ffdc129b0075eca2bc` |
| Runs/run-mp84we_y/report.json, original | `f0f089c85a7e9ede4f67f94184c5f9e3177e23182dfc7005886f83e4a3a2a942` |
| Runs/run-l34c4pmf/report.json, independent | `9fee3598ff8d185e954e3239f3be175be75ac0ca5f986d42ebc4754dc3e23ea5` |
| source-sha256.json, each run | `d2e83a2724ff0b810d74af3a83aa375fdc15c0a8587c11f232c50e99a7aa09dd` |
| Sources/Challenge.lean, each run | `d15fd1aae446550042479477837ac6eb7a6e0d41df49c8a68d6ecb3ea8e4ed72` |
| Sources/Solution.lean, each run | `3daf101ae1f6a2f224535fd0ece9bc738091c0c6ac91ebedd80ca530be35e11c` |
| GREEN-007/Lead/Gap02/Reference/Approval.md | `363e77e32749b9ef8e6f11986f12d888570287a1eceb29efda075efb1f79b8e9` |

Both reports return sandboxed acceptance, successful dependency resolution, both builds, both exports, statement comparison and axiom checks. Lean default, Lean paranoid, lean4lean, nanoda, con-leche and con-ron each passed in both. Both versions are Lean 4.37.0 on x86_64 Linux, commit `8ace68f13a4e75a6379035dc8cb6366221ca8c1d`. Timing and resource diagnostics vary. Both top-level stderr files are empty. No proof warnings. Each of the five targets lists exactly `propext`, `Classical.choice`, `Quot.sound` in both builds. The 15 imported foundation diagnostics are identical across runs, with only tableSize listing propext alone.

I recomputed all 14 hashes in both snapshots and the live Proof directory, matched the reference to [the signed statement review](Reference/Approval.md), and matched all six earlier modules to both accepted counting snapshots. Counting.lean is the prior counting Solution.lean. Green007 and GapDefs are the exact reviewed sources. The comparator config has no separately enumerated definition targets. Both sides import the same pinned definitions and the comparison of definition files was a separate hash and source check.

## Reading the five proofs

The following explains the argument inspected in [Solution.lean](Proof/Solution.lean). It is limited to the five names in [claims.json](Proof/claims.json) under Green007.Gaps.

- **gapHalf** uses the ordered distinct earlier summands at index m+3. The preceding term is at least the larger summand, so the gap cannot exceed the smaller. Doubling therefore gives a strict bound. No assumption on u(0) enters.
- **layer** adds one slot at a time. A gap at most t contributes no excess. A gap above t requires at most t in addition to its excess above 2t. All contributions outside the half-open block vanish. The proof covers arbitrary functions and natural truncated subtraction.
- **budgetOfDirect** fixes a prefix and X=2^j. For t≥X the charge vanishes by gapHalf, covering j≤k too. When k≤r≤j, write C(t) for charge and P=2^(j−r+k). The maintained inequality is 16 C(2^k)+2P ≤ 16 C(t)+2X+v with v²≤16Xt. Initially P=X and v=0. On doubling t, P halves. The layer inequality uses at most P+w in the scaled difference. The new witness is v+w. Splitting at v≤4w gives vw≤4Xt in both cases, so (v+w)²≤25Xt≤32Xt. At t=X the witness is at most 4X and C(X)=0. Thus the intended 8 C(2^k)≤3X follows.
- **lowerOfBudget** bounds the term u(n+2) when it is below 2^j, j≥J. Eight times that term is at most 16+8·2^J+8Tn+3·2^j. The first step below 2^J uses the cutoff alone. Extending by one block, the nested induction on slot number charges only the excess for actual right endpoints in that block. Crossing into a block is included. The budget absorbs the charge. The power-of-two cover is strict above its argument and at most twice that argument plus one. Applied to the next term u(A(N)+1), it works because countCorrespondence supplies N<u(A(N)+1) and A(N)≥2 for N≥2^J+2. The proof selects q=10+4·2^J+4T and that threshold to witness the existential conclusion. The theorem statement itself claims existence, with no external numerical estimate.
- **lowerOfDirect** composes the prior two implications at T=2^k. No premise asserts L or the existence of a successful test. No gap bound for all late blocks is established for U(1,2). There is no certified computation, proof of convergence, full-block versus prefix equivalence theorem, real square-root translation theorem, or Fourier conclusion in this group.

No mathematical objection found in these proof steps. The unresolved uniform hypothesis must remain explicit.

## Comparison transcript

For the administrative comparisons I passed the following code to `python -B -X utf8 -` through a PowerShell here-string under `rtk proxy pwsh`, with working directory GREEN-007 in the original kit. This recheck uses the live workspace including the previous studies' Runs folders. All assertions passed. The two gap snapshots alone suffice to reproduce the new comparator proof checks using the runner above.

```python
from pathlib import Path
import json,re,hashlib
h=lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
rd=lambda p: json.loads(p.read_bytes())
root=Path('../Runs')
p=Path('Lead/Gap02')
runs=[root/r for r in ['run-mp84we_y','run-l34c4pmf']]
expected=rd(runs[0]/'source-sha256.json')
cfg=rd(p/'Proof/comparator.json')
assert len(expected)==14 and len(cfg['theorem_names'])==5
assert cfg["theorem_names"]==list(rd(p/'Proof/claims.json'))
assert h(p/'Reference/Challenge.lean')==expected['Challenge.lean']
ap=(p/'Reference/Approval.md').read_text(encoding="utf-8")
for f in ['Challenge.lean','GapDefs.lean','Green007.lean','claims.json','comparator.json','lean-toolchain']: assert expected[f] in ap, f
for src in [r/'Sources' for r in runs]+[p/'Proof']:
    assert {f.relative_to(src).as_posix():h(f) for f in src.rglob('*') if f.is_file() and '.lake' not in f.parts and (f.suffix=='.lean' or f.name in expected)}==expected
    print('matched',src)
for prev in ['run-t_f6uqcn','run-hajp18wy']:
    x=root/prev
    hashes=rd(x/'source-sha256.json')
    for f in ['Construction','Counting','Enumeration','IndependentRule','Green007','Indexing']:
        name=('Solution' if f=='Counting' else f)+'.lean'
        assert h(x/'Sources'/name)==hashes[name]==expected[f+'.lean'],f
    print('six foundations modules match',prev)
for x,y in [('Construction','run-24g633o0'),('Enumeration','run-jwor1vpk'),('Indexing','run-6qg8grkk')]:
    assert h(root/y/'Sources/Solution.lean')==expected[x+'.lean']
print('matched three individual group authors')
patt=r"'(Green007\.[.\w]+)' depends on axioms: \[(.*?)\]"
for run in runs:
    assert rd(run/'source-sha256.json')==expected
    assert (run/'stderr.txt').stat().st_size==0
    data=rd(run/'report.json')
    assert data['judgement']=='accepted' and data['sandboxed'] is True
    rep=data['report']
    assert all(rep['config'][k]==v for k,v in cfg.items())
    assert rep['config']['definition_names'] is None
    assert all(rep[a]['judgement']=='success' for a in ('build_solution','build_challenge','export_solution','export_challenge','resolve_dependencies','compare_statements','check_axioms'))
    kernels=rep['kernel_reports']
    assert set(kernels)=={'Lean default','Lean paranoid','lean4lean','nanoda','con-ron','con-leche'}
    assert all(x['judgement']=='success' for x in kernels.values())
    proc=rep['build_solution']['output']['proc']
    assert not proc['stderr'] and 'warning:' not in proc['stdout']
    ax=dict(re.findall(patt,proc['stdout']))
    assert len(ax)==20 and all(ax[n]=='propext, Classical.choice, Quot.sound' for n in cfg['theorem_names'])
    assert all(v==('propext' if k=='Green007.Proofs.tableSize' else 'propext, Classical.choice, Quot.sound') for k,v in ax.items())
    if run==runs[0]: old=ax
    else: assert ax==old
    print(run, h(run/'report.json'), h(run/'source-sha256.json'),(run/'lean-version.txt').read_text().strip())
print('runner',h(Path('../verify.py')))
print('approval',h(p/'Reference/Approval.md'))
print('PASS')
```
