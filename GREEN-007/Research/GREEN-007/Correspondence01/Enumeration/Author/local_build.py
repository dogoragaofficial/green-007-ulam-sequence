"""Local author build for GREEN-007 E2, C2, E1. No reference or comparator involved."""
from datetime import datetime, timezone
from pathlib import Path
import hashlib
import json
import os
import platform
import re
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
BIN = Path.home() / ".local/opt/MathVerification/lean-4.37.0-linux/bin"
COMMIT = "8ace68f13a4e75a6379035dc8cb6366221ca8c1d"
ALLOW = {"propext", "Classical.choice", "Quot.sound"}
INPUTS = {"Green007.lean", "Construction.lean", "Inputs/basis.json", "Inputs/Inventory.json",
          "Inputs/construction-claims.json", "Solution.lean", "claims.json", "TargetMap.json", "lean-toolchain",
          "lakefile.toml", "lake-manifest.json", "Notes/TypeAudit.lean.txt"}
KEYS = ["E2", "C2", "E1"]
PRIOR = ["V1", "V2", "V3", "V4"]


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read(path):
    return path.read_text(encoding="utf-8")


def load(path):
    return json.loads(read(path))


def dump(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
                    encoding="utf-8")


def now():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def check_inputs(src):
    pins = load(ROOT / "pins.json")
    require(set(pins) == INPUTS, "Wrong input list")
    for rel, digest in pins.items():
        p = src / rel
        require(p.is_file() and not p.is_symlink() and sha(p) == digest, f"Hash mismatch: {rel}")
    require(read(src / "lean-toolchain").strip() == "leanprover/lean4:v4.37.0", "Wrong pin")
    require(load(src / "lake-manifest.json")["packages"] == [], "Unexpected dependency")
    require(read(src / "lakefile.toml").count("warningAsError = true") == 3, "Strict options")
    for rel in ("Green007.lean", "Construction.lean", "Solution.lean", "Notes/TypeAudit.lean.txt"):
        require(not re.search(r"\b(sorry|admit|axiom|sorryAx|native_decide|trustCompiler|"
                              r"skipKernelTC|unsafe|partial|set_option)\b|\+\s*native\b",
                              read(src / rel)), f"Review prohibited token in {rel}")
    target_map = load(src / "TargetMap.json")
    require(target_map["sha256"] == pins["Green007.lean"], "Wrong definition hash")
    basis = load(src / "Inputs/basis.json")
    for local, original in [("Green007.lean", "Green007.lean"), ("TargetMap.json", "TargetMap.json"),
                            ("Construction.lean", "Author/Solution.lean")]:
        require(pins[local] == basis["Construction01/" + original], f"Wrong fixed input: {local}")
    inventory = load(src / "Inputs/Inventory.json")
    claims = load(src / "claims.json")
    prior = load(src / "Inputs/construction-claims.json")
    rows = {r["id"]: r for r in target_map["targets"]}
    solution = read(src / "Solution.lean")
    require(re.findall(r"^import (.+)$", solution, re.M) == ["Construction"], "Unexpected import")
    entries = {}
    for key in PRIOR + KEYS:
        item = rows[key]
        decl = item["declaration"]
        name = "Green007.Proofs." + decl.rsplit(".", 1)[1]
        require(item["candidateTheorems"] == {name: decl}, "Target mapping")
        words = (prior if key in PRIOR else claims)[name]
        require(words == item["wording"] == inventory[key]["scope"], "Inventory wording")
        require(name == inventory[key]["theorem"], "Inventory name")
        entries[name] = {"id": key, "type": decl, "claim": words,
                         "role": "imported" if key in PRIOR else "new"}
    require(list(entries) == list(prior) + list(claims), "Target inventory")
    written = re.findall(r"^theorem (\w+) : (Obligations\.\w+) := by$", solution, re.M)
    require([("Green007.Proofs." + n, "Green007." + t) for n, t in written] ==
            [(n, v["type"]) for n, v in entries.items() if n in claims], "Unexpected statement spelling")
    require(re.findall(r"^#print axioms (.+)$", solution, re.M) == list(claims), "Audit list")
    return entries


def dependencies(output, entries):
    pattern = r"'(Green007\.Proofs\.\w+)' (?:does not depend on any axioms|depends on axioms: \[([^\]]*)\])"
    rows = re.findall(pattern, output)
    require([name for name, _ in rows] == list(entries), "Missing or extra audit rows")
    result = {name: (deps.split(", ") if deps else []) for name, deps in rows}
    require(all(set(ds) <= ALLOW for ds in result.values()), "Unapproved dependency")
    return result


def main():
    require(sys.platform == "linux" and os.geteuid() != 0, "Use a regular Linux account")
    entries = check_inputs(ROOT)
    (ROOT / "Runs").mkdir(exist_ok=True)
    run = Path(tempfile.mkdtemp(dir=ROOT / "Runs", prefix="author-"))
    print(run.relative_to(ROOT), flush=True)
    snap = run / "Sources"
    for rel in sorted(INPUTS):
        (snap / rel).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / rel, snap / rel)
    check_inputs(snap)
    for name in ("local_build.py", "pins.json"):
        shutil.copyfile(ROOT / name, run / name)
    dump(run / "claim-types.json", entries)
    env = {"HOME": str(Path.home()), "PATH": f"{BIN}:/usr/bin:/bin", "LANG": "C.UTF-8",
           "LEAN_NUM_THREADS": "2"}
    dump(run / "environment.json", {"timeUTC": now(), "python": sys.version, "os": platform.platform(),
         "env": env, "runnerSHA256": sha(Path(__file__)),
         "binarySHA256": {tool: sha(BIN / tool) for tool in ("lake", "lean", "leanchecker")}})
    calls = []
    with tempfile.TemporaryDirectory(dir=run, prefix="clean-") as tmp:
        cwd = Path(tmp)
        for rel in INPUTS:
            dest = cwd / ("TypeAudit.lean" if rel.startswith("Notes/") else rel)
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(snap / rel, dest)
            require(sha(dest) == sha(snap / rel), "Staging hash")

        def command(tag, *argv):
            line = {"startUTC": now(), "argv": argv, "cwd": cwd.name,
                    "stdout": tag + ".out", "stderr": tag + ".err"}
            calls.append(line)
            dump(run / "commands.json", calls)
            print(" ".join(argv), flush=True)
            with (run / line["stdout"]).open("wb") as out, (run / line["stderr"]).open("wb") as err:
                proc = subprocess.run(argv, env=env, cwd=cwd, stdout=out, stderr=err, timeout=600)
            line.update(exitCode=proc.returncode, endUTC=now())
            dump(run / "commands.json", calls)
            text = read(run / line["stdout"]) + "\n" + read(run / line["stderr"])
            require(proc.returncode == 0, f"See {tag}.out and {tag}.err")
            require("warning:" not in text.lower(), f"Warning in {tag}")
            return text

        version = command("lean", "lean", "--version")
        require(COMMIT in version and "4.37.0" in version, "Unexpected Lean build")
        command("lake", "lake", "--version")
        build = command("build", "lake", "build", "Solution")
        audit = command("audit", "lake", "env", "lean", "-DwarningAsError=true", "TypeAudit.lean")
        deps = dependencies(build, entries)
        require(deps == dependencies(audit, entries), "Mismatched transitive dependencies")
        dump(run / "axioms.json", deps)
        replay = command("replay", "lake", "env", "leanchecker", "-v", "--fresh", "Solution")
        require("replaying Solution with --fresh" in replay, "Missing replay marker")
        for rel in INPUTS:
            path = cwd / ("TypeAudit.lean" if rel.startswith("Notes/") else rel)
            require(sha(path) == sha(snap / rel), "Input changed during build")
    result = {"finishedUTC": now(), "status": "exploratory author build only",
              "targets": list(load(snap / "claims.json")),
              "imports": list(load(snap / "Inputs/construction-claims.json")), "referenceCompared": False, "independentReproduction": False,
              "strictBuild": True, "defaultKernelFreshReplay": True}
    dump(run / "summary.json", result)
    print(json.dumps(result))


if __name__ == "__main__":
    main()
