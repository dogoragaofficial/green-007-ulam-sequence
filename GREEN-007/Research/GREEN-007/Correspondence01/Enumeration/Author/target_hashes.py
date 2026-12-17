"""Emit an index of the exact source byte spans in the recorded enumeration run."""
from pathlib import Path
import hashlib
import json

root = Path(__file__).resolve().parent
run = root / "Runs/author-yc6lfd8x"
pins = json.loads((run / "pins.json").read_text(encoding="utf-8"))
types = json.loads((run / "claim-types.json").read_text(encoding="utf-8"))
locs = {"E2": (114, 7, 41), "C2": (120, 44, 116), "E1": (111, 119, 162)}
links = {"E2": ["V4"], "C2": ["V4"], "E1": ["E2", "V4", "C2"]}


def digest(data):
    return hashlib.sha256(data).hexdigest()


def span(file, start, end, expected):
    data = (run / "Sources" / file).read_bytes()
    if data != (root / file).read_bytes() or digest(data) != pins[file]:
        raise ValueError(f"Different source bytes in {file}")
    lines = data.splitlines(keepends=True)
    raw = b"".join(lines[start-1:end])
    if not raw.startswith(expected.encode("utf-8")) or not lines[end].isspace():
        raise ValueError(f"Unexpected source location: {file} {start}")
    return {"file": file, "fullFileSHA256": pins[file], "linesInclusive": [start, end],
            "spanSHA256": digest(raw)}


out = {}
for theorem, info in types.items():
    if info["role"] != "new":
        continue
    idx = info["id"]
    pos, start, end = locs[idx]
    short = theorem.split(".")[-1]
    out[idx] = dict(info, theorem=theorem, directProjectDependencies=links[idx],
                    target=span("Green007.lean", pos, pos+1, f"def {short} : Prop :="),
                    proof=span("Solution.lean", start, end,
                               f"theorem {short} : Obligations.{short} := by"))
if set(out) != set(locs):
    raise ValueError("Wrong set of targets")
print(json.dumps({"targets": out, "claimFileSHA256": pins["claims.json"],
                  "constructionSHA256": pins["Construction.lean"],
                  "status": "author draft, no reference hash implied"},
                 ensure_ascii=False, indent=2, sort_keys=True))
