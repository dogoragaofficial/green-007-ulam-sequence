"""Static consistency checks on the archived definition run and the proposed inventory."""
import hashlib
import json
from pathlib import Path
import re

root = Path(__file__).resolve().parent
run = root / "Runs/spec-lt68c3kf"


def read(path):
    return path.read_text(encoding="utf-8")


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def check(ok, reason):
    if not ok:
        raise ValueError(reason)


pins = json.loads(read(root / "source-sha256.json"))
check(pins == json.loads(read(run / "source-sha256.json")), "run pins")
for dirname in [root / "Spec", run / "Sources"]:
    check(pins == {p.name: sha(p) for p in dirname.iterdir()}, "input hashes")
check(sha(root / "reproduce.py") == sha(run / "reproduce.py") ==
      json.loads(read(run / "environment.json"))["runnerSHA256"], "runner hash")
data = json.loads(read(root / "TargetMap.json"))
file = root / data["source"]
check(sha(file) == data["sha256"] == pins["Green007.lean"], "map pin")
names = re.findall(r"^def ([\w.]+) : Prop :=", read(run / "audit.out"), re.MULTILINE)
rows = data["targets"]
check(len(rows) == len(names) == len(set(names)) == 14, "closed proposition count")
check([r["declaration"] for r in rows] == names, "closed proposition names and order")
check(len({r["id"] for r in rows}) == len(rows), "target IDs")
candidate_names = set()
for row in rows:
    d = row["declaration"]
    line = read(file).splitlines()[row["line"] - 1]
    check(line.startswith("def " + d.split(".")[-1] + " : Prop :="), f"source line of {d}")
    targets = row["candidateTheorems"]
    expected = [d, "¬ " + d] if row["id"] in {"D", "L"} else [d]
    check(list(targets.values()) == expected, f"polarity of {d}")
    for n in targets:
        check(n not in candidate_names and n not in names, f"name conflict {n}")
        candidate_names.add(n)
deps = json.loads(read(run / "axioms.json"))
check(len(deps) == 34 and all(n in deps for n in names), "audit coverage")
check(deps["Green007.positiveLowerDensity"] == [], "L dependencies")
allowed = {"propext", "Classical.choice", "Quot.sound"}
check(set(deps["Green007.positiveNaturalDensity"]) == allowed, "D dependencies")
check(all(set(xs) <= allowed for xs in deps.values()), "extra dependency")
commands = json.loads(read(run / "commands.json"))
check(len(commands) == 5, "command count")
for event in commands:
    check(event["exitCode"] == 0 and not read(run / event["stderr"]), "command diagnostics")
    check("warning:" not in read(run / event["stdout"]).lower(), "command warnings")
check("replaying Green007 with --fresh" in read(run / "replay.out"), "replay")
print("Five input hashes match the staged copy. The runner matches its logged hash.")
print("14 closed propositions mapped once each, 16 distinct prospective theorem names.")
print("34 definitions in audit, five successful command exits, fresh replay marker present.")
print("No evidence of a mathematical proof or independent approval is inferred.")
