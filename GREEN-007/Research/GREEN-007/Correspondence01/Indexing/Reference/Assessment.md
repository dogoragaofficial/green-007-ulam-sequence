# GREEN-007 | Indexing reference assessment

**Approved as a comparator specification only, 17 December 2026, Europe/Stockholm.** The four named targets in `Challenge.lean` faithfully translate the indexing inventory and its strict greedy convention. All mathematical claims remain unverified in this assessment.

## Materials and independence

I reviewed the project brief and resolution of scope in `Research.md`, the four claims, and the two definition modules listed below under the rules in `../STANDARD.md` and `../PaperTemplate/README.md` relative to the project root. I used the supplied brief as the source for this review. I did not consult a solution, another assessment or an external source. I did not compare proofs.

SHA-256 of raw bytes, with paths relative to `GREEN-007/` at the time of review

| File | SHA-256 |
|---|---|
| `Research.md` | `ec86a5445b2942095673688856401c5a4b44f7beddf09404aa3db5976a72ae0b` |
| `Construction01/Green007.lean` | `3a10dff6ffbb3bd08ef5f06e103de87cf912d1dc5975d0a69f169e6b39df2464` |
| `Independent/IndependentRule.lean` | `57bfb8f170ec8442ba0dc9cadc72f4f480ffa7edacaa3764adb3b32703144d6f` |
| `Correspondence01/Indexing/claims.json` | `aa354244dd5fcfdea64051f71096070b84dd20332419426cf4c42331b693d80c` |
| `Correspondence01/Indexing/Reference/Challenge.lean` | `c2ab2b664a1d25dabc0499f60cdcdae5d8a3b50761e63198ab92232b0a11f873` |

## Statement checks

All four names are under `Green007.Proofs`. All functions have type `Nat → Nat`. No implicit parameter or instance changes the supplied domain. The shift is always `fun k => u (k + 1)`.

1. **pairShift** (lines 9–10). The target quantifies over any function, prefix length and candidate, including lengths 0 and 1 and candidate 0. No monotonicity or distinct-value assumption is added. The one-based bounds are `1 ≤ i < j ≤ n`. The zero-based bounds use strictly ordered positions below the same length `n`. Both sides count pairs of indices, excluding a diagonal and a reversed copy. The equality of pairs on the right corresponds to equality of both indices on the left. The candidate value stays fixed.
2. **greedyShift** (lines 12–13). Both directions are required. The positions 1 and 2 on the left become 0 and 1 on the right. At the first step `k = 0`, the independent rule uses a prefix of length 2. At general `k` it uses length `n = k + 2` and selects position `k + 2` in the shifted function, corresponding to `n + 1` on the left. I checked the strict lower endpoint in `Eligible`, minimum over eligible candidates in `IsUlam`, and the increase and exclusion of strictly intervening candidates in `Greedy`. No extra premise grants monotonicity or minimality.
3. **exactImage** (lines 15–16). Each zero-based function `v` is tested for membership in the image of the one-based greedy functions. The witness `u` is existential, the shift is on `u`, and equality with `v` concerns every zero-based position. No value or uniqueness is required for `u 0`.
4. **uniquePositive** (lines 18–19). The binders are `u`, then `v`, followed by each greedy hypothesis and then the index and its lower bound. Index 1 is included. Index 0 is excluded, as the one-based rule leaves it free. The target asks for pointwise equality on positive indices only.

**Boundary.** Neither direction of the image specification supplies an instance of a greedy sequence. The uniqueness implication may be vacuous without a separate existence proof. These targets do not by themselves establish `Canonical`, correspondence with the Boolean table, count correspondence, density or a Fourier property. Changed statements, imports or definitions require renewed review.

## Dated record and checks

- 11:38 CET. Read the rules and supplied materials. An initial direct invocation of the PowerShell command `Get-Content` via RTK could not resolve the command. Used `rtk proxy powershell.exe -NoProfile -Command` to read the files.
- 11:39 CET. Recorded input hashes and wrote the independent specification. `Get-FileHash` was unavailable in that shell. I used Python's `hashlib.sha256` on each file's raw bytes. The first terminal readback could not display Lean quantifiers in CP1252. Retried with `rtk proxy python -X utf8` and inspected the full saved text. Checked the five hashes again.
- 11:39 CET. Checked syntax and types on fresh byte copies in a temporary directory under `Reference/` with the pinned Ubuntu Lean 4.37.0 release, commit `8ace68f13a4e75a6379035dc8cb6366221ca8c1d`. Only the two modules importing `Init` and the reference were staged. No proof input was used. The four intentional holes are confined to the comparator specification, which must stay outside the proof dependencies.

Reproduction from this reference folder in PowerShell, with the temporary directory and the Linux toolchain as used during the check

```powershell
rtk proxy wsl.exe -d Ubuntu --cd /mnt/c/Users/Mathias/OpenBot/Shared/MathVerification/GREEN-007/Correspondence01/Indexing/Reference --exec python3 -c "from pathlib import Path
import tempfile, subprocess, shutil, os, hashlib
lean=Path.home()/'.local/opt/MathVerification/lean-4.37.0-linux/bin/lean'
with tempfile.TemporaryDirectory(dir='.') as tmp:
    wd=Path(tmp).resolve()
    for path in ['../../../Construction01/Green007.lean','../../../Independent/IndependentRule.lean','Challenge.lean']:
        src=Path(path)
        shutil.copyfile(src,wd/src.name)
        print(src,hashlib.sha256((wd/src.name).read_bytes()).hexdigest(),flush=True)
        args=[str(lean),src.name]
        if src.name!='Challenge.lean': args.extend(['-o',src.stem+'.olean'])
        out=subprocess.run(args,cwd=wd,env={**os.environ,'LEAN_PATH':str(wd)},capture_output=True,text=True)
        print(args,out.returncode,out.stdout,out.stderr,flush=True)
        out.check_returncode()"
```

Lean output summary, with exit status on the first three lines

```text
lean Green007.lean -o Green007.olean                 0
lean IndependentRule.lean -o IndependentRule.olean   0
lean Challenge.lean                                 0
Challenge.lean:9:8: warning: declaration uses `sorry`
Challenge.lean:12:8: warning: declaration uses `sorry`
Challenge.lean:15:8: warning: declaration uses `sorry`
Challenge.lean:18:8: warning: declaration uses `sorry`
```

**Signed 2026-12-17 CET, index_ref, independent AI statement reviewer.** This approval covers only the exact specification identified above. Proof verification, independent reproduction of proofs and human review remain outside this assessment.
