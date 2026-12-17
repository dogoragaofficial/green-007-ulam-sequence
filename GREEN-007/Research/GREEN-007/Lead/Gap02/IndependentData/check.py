"""Exploratory read-only audit of the Gap02 raw bytes and Test A, 2026-12-17.
Run with CPython 3.13 and assertions enabled. No third-party packages.
"""
import csv
import hashlib
import json
import sys
from bisect import bisect_right
from fractions import Fraction
from pathlib import Path

if not __debug__:
    raise SystemExit("Assertions required")

here = Path(__file__).resolve().parent
root = here.parent
data = root / "Extend" / "run01"
pilot = root / "../../Challenges/Weighted01/pilot/rows.tsv"
old = root / "../../Experiments/E02/run/terms.tsv"
raw = data / "terms.tsv"
protocol = root / "Protocol.md"
history = data / "log.txt"
report = root / "results.json"
old_report = root / "pilot.json"

def digest(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()

print("Finite data check only. No generation or convolution rerun.")
print("CPython", sys.version.split()[0], "checker SHA256", digest(Path(__file__)))
log = history.read_text(encoding="utf-8")
for path in [protocol, history, raw, pilot, report, old_report]:
    print(path.name, path.stat().st_size, digest(path))
assert digest(protocol) == "2aed8d681855f1154e5c5a4fc4b8bd609c0df97b8b61e0ec3cd3f04efe482352"
assert digest(history) == "eec21a13a45e690965a4abdf923f1c022ab6f02a2c603db40144887a0a85cc01"
assert log.index(digest(protocol)) < log.index("run01/forward 25 ") < log.index(digest(raw))
assert "PASS membership all candidates 3..67108863, distinct parent witnesses all nonseeds" in log
assert log.strip().endswith("FULL VALIDATION PASS")
assert raw.stat().st_size == 101090815
prefix_length = 49731482
with raw.open("rb") as f:
    prefix = f.read(prefix_length)
old_digest = hashlib.sha256(prefix).hexdigest()
assert old_digest == "72e11af23e53542025c1229a9dcf057c24004f426fd7c987443e5f695b450959"
assert old_digest in protocol.read_text(encoding="utf-8")
assert prefix.count(b"\n") == 2482472
assert prefix.endswith(b"33554391\t2\t33554389\n")
if old.exists():
    assert old.read_bytes() == prefix
print("E02 prefix", prefix_length, old_digest, "separate file compared", old.exists())
del prefix

def satisfies(n, X, t, T):
    remainder = 16 * n - Fraction(X * T, t * t)
    return remainder <= 0 or remainder ** 2 <= Fraction(X, t)

def floor_bound(X, t, T):
    # Monotone search in the count domain, no evaluation of square roots.
    bottom, top = 0, X + 1
    assert satisfies(bottom, X, t, T) and not satisfies(top, X, t, T)
    while top - bottom > 1:
        a = (bottom + top) // 2
        if satisfies(a, X, t, T):
            bottom = a
        else:
            top = a
    return bottom

def compare(a, b, where=""):
    assert type(a) is type(b), (where, type(a), type(b))
    if isinstance(a, dict):
        assert a.keys() == b.keys(), where
        return sum(compare(a[key], b[key], f"{where}/{key}") for key in a)
    if isinstance(a, list):
        assert len(a) == len(b), where
        return sum(compare(x, y, f"{where}/{i}") for i, (x, y) in enumerate(zip(a, b)))
    assert a == b, (where, a, b)
    return 1

with pilot.open("r", encoding="ascii", newline="") as stream:
    items = list(csv.DictReader(stream, delimiter="\t"))
    oldtests = {(int(it["X"]), int(it["t"])):it for it in items}
assert len(oldtests) == len(items) == 156

def block_stats(j, count, high, first_peak, parent_ends):
    X = 1 << j
    high.sort()
    common = sorted(parent_ends, key=lambda a:(-len(parent_ends[a]), parent_ends[a][0]))
    result = {
        "j": j, "terms": count,
        "max_gap_first_endpoint_previous_a_b": first_peak,
        "a339_at_g_gt_128": len(parent_ends.get(339, ())),
        "common_a_at_g_gt_128": [[a, len(parent_ends[a])] for a in common[:4]]
    }
    for T in (64, 128):
        excess = weighted = 0
        for g in high[bisect_right(high, T):]:
            excess += g - T
            ceiling = T
            while ceiling < g:
                ceiling *= 2
            weighted += ceiling - T
        tests = []
        t = T
        while t < X:
            n = len(high) - bisect_right(high, t)
            ok = satisfies(n, X, t, T)
            limit = floor_bound(X, t, T)
            assert ok == (n <= limit)
            if j < 25:
                p = oldtests[X, t]
                assert n == int(p["N"]) and ok == bool(int(p[f"direct{T}"]))
            tests.append({"t":t, "N":n, "allowed":limit, "pass":ok})
            t *= 2
        assert excess <= weighted == sum(i["N"] * i["t"] for i in tests)
        ratio = float(Fraction(excess, X))
        assert Fraction.from_float(ratio) == Fraction(excess, X)
        result[str(T)] = {"excess":excess, "weighted":weighted,
                          "fraction_excess":ratio, "tests":tests}
    print("Block", j, "terms", count, "max [g,x,prev,a,b]", first_peak,
          "g=64,128", high.count(64), high.count(128), "a339|g>128",
          result["a339_at_g_gt_128"], "excess64,128",
          result["64"]["excess"], result["128"]["excess"])
    return result

seen = bytearray(1 << 26)
blocks = []
previous = total = 0
with raw.open("rb") as f:
    assert next(f) == b"x\ta\tb\n"
    line = next(f)
    for j in range(26):
        X = 1 << j
        high, parent_ends = [], {}
        count = 0
        peak = None
        if j == 25:
            assert previous == 33554391 and total == 2482471
            assert line == b"33554433\t47\t33554386\n"
            original_total = total
            original_end = previous
        while line:
            assert line.endswith(b"\n")
            x, a, b = map(int, line.split(b"\t"))
            if x >= 2 * X:
                break
            assert X <= x and previous < x
            gap = x - previous
            if total < 2:
                assert (x, a, b) == (total + 1, 0, 0)
            else:
                assert gap <= a < b <= previous and x == a + b
                assert seen[a] and seen[b]
            if j >= 12:
                if count == 0:
                    assert previous < X <= x
                    print("Boundary", j, "prev", previous, "x", x, "gap", gap)
                if peak is None or gap > peak[0]:
                    peak = [gap, x, previous, a, b]
                if gap >= 64:
                    high.append(gap)
                if gap > 128:
                    parent_ends.setdefault(a, []).append(x)
            previous = x
            seen[x] = 1
            total += 1
            count += 1
            line = f.readline()
        if j >= 12:
            blocks.append(block_stats(j, count, high, peak, parent_ends))
    assert not line and total == 4964115 and previous == 67108825

def group(a):
    res = {}
    for T in ("64", "128"):
        failures = []
        n = 0
        for b in a:
            for entry in b[T]["tests"]:
                n += 1
                if entry["pass"] is False:
                    failures.append([b["j"], entry])
        res[T] = {"tests":n, "failures":failures}
    return res

expect = {"scope":"Finite experiment only. No Lean certificate.",
          "source":old_digest, "terms":original_total, "last":original_end,
          "pilot":digest(pilot), "blocks":blocks[:-1], "original":group(blocks[:-1])}
print("Original", expect["original"])
print("pilot.json matching scalar fields", compare(expect, json.loads(old_report.read_bytes())))
expect.update(source=digest(raw), terms=total, last=previous, blocks=blocks,
              fresh=group(blocks[-1:]))
print("Held out", expect["fresh"])
print("results.json matching scalar fields", compare(expect, json.loads(report.read_bytes())))
print("Final block", json.dumps(blocks[-1], sort_keys=True))
print("PASS for these exact inputs only")
