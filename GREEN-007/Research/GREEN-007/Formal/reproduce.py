"""Recheck the proposed definitions, not an accepted proof or reference comparison."""
import datetime as dt
import hashlib
import json
import os
from pathlib import Path
import platform
import re
import shlex
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
BIN = Path.home() / ".local/opt/MathVerification/lean-4.37.0-linux/bin"
PIN = "leanprover/lean4:v4.37.0"
COMMIT = "8ace68f13a4e75a6379035dc8cb6366221ca8c1d"
FILES = {"lean-toolchain", "lakefile.toml", "lake-manifest.json", "Green007.lean", "Audit.lean"}
ALLOWED = {"propext", "Quot.sound", "Classical.choice"}


def require(ok, why):
    if not ok:
        raise ValueError(why)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read(path):
    return path.read_text(encoding="utf-8")


def write(path, obj):
    path.write_text(json.dumps(obj, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def now():
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")


def audit_report(body, output):
    expected = []
    stack = []
    for line in body.splitlines():
        if line.startswith("namespace "):
            stack.append(line.split()[1])
        if line.startswith("end "):
            require(stack.pop() == line.split()[1], "Unexpected namespace")
        if line.startswith("def "):
            expected.append(".".join(stack + [line.split()[1]]))
    require(expected and not stack, "Invalid declaration list")
    result = {}
    pattern = r"^'([^']+)' (?:does not depend on any axioms|depends on axioms: \[([^\]]*)\])$"
    for name, deps in re.findall(pattern, output, re.MULTILINE):
        require(name not in result, "Repeated audit: " + name)
        result[name] = deps.split(", ") if deps else []
        require(set(result[name]) <= ALLOWED, f"Unexpected dependency: {name} {deps}")
    require(list(result) == expected, "Wrong axiom coverage or order: " + str(result.keys()))
    return result


def main():
    require(sys.platform == "linux" and os.geteuid() != 0, "Use a regular Linux user")
    src = ROOT / "Spec"
    require({p.name for p in src.iterdir()} == FILES, "Use the unbuilt source directory")
    pins = json.loads(read(ROOT / "source-sha256.json"))
    require(set(pins) == FILES, "Wrong file list")
    for name in FILES:
        p = src / name
        require(p.is_file() and not p.is_symlink() and sha(p) == pins[name], f"Check {p}")
    require(read(src / "lean-toolchain").strip() == PIN, "Wrong Lean pin")
    require(json.loads(read(src / "lake-manifest.json"))["packages"] == [], "Unexpected package")
    body = read(src / "Green007.lean")
    for name in ("Green007.lean", "Audit.lean"):
        require(not re.search(r"\b(sorry|admit|axiom|sorryAx|native_decide|trustCompiler|"
                              r"skipKernelTC|theorem|lemma|unsafe|partial)\b|\+\s*native\b",
                              read(src / name)), f"Review prohibited declaration in {name}")
    root = ROOT / "Runs"
    root.mkdir(exist_ok=True)
    run = Path(tempfile.mkdtemp(prefix="spec-", dir=root))
    print(run.relative_to(ROOT), flush=True)
    shutil.copytree(src, run / "Sources")
    write(run / "source-sha256.json", pins)
    shutil.copyfile(__file__, run / "reproduce.py")
    env = {"HOME": str(Path.home()), "PATH": f"{BIN}:/usr/bin:/bin", "LANG": "C.UTF-8",
           "LEAN_NUM_THREADS": "2"}
    write(run / "environment.json", {"timeUTC": now(), "python": sys.version,
          "system": platform.platform(), "processEnvironment": env, "runnerSHA256": sha(Path(__file__)),
          "executablesSHA256": {n: sha(BIN / n) for n in ["lake", "lean", "leanchecker"]}})
    commands = []
    with tempfile.TemporaryDirectory(prefix="clean-", dir=run) as temp:
        wd = Path(temp)
        for name in FILES:
            shutil.copyfile(run / "Sources" / name, wd / name)
            require(sha(wd / name) == pins[name], "Staging hash mismatch")

        def command(tag, *argv):
            print(shlex.join(argv), flush=True)
            record = {"argv": argv, "stdout": tag + ".out", "stderr": tag + ".err",
                      "cwd": wd.name, "startUTC": now()}
            commands.append(record)
            write(run / "commands.json", commands)
            with (run / record["stdout"]).open("wb") as out, (run / record["stderr"]).open("wb") as err:
                proc = subprocess.run(argv, env=env, cwd=wd, stdout=out, stderr=err, timeout=300)
            record.update(exitCode=proc.returncode, endUTC=now())
            write(run / "commands.json", commands)
            require(proc.returncode == 0, f"See {tag}.out and {tag}.err")
            output = read(run / record["stdout"]) + "\n" + read(run / record["stderr"])
            require("warning:" not in output.lower(), "Resolve warning in " + tag)
            return output

        version = command("lean", "lean", "--version")
        require(COMMIT in version and "4.37.0" in version, "Wrong Lean build")
        command("lake", "lake", "--version")
        command("build", "lake", "build", "Green007")
        output = command("audit", "lake", "env", "lean", "-DwarningAsError=true", "Audit.lean")
        deps = audit_report(body, output)
        write(run / "axioms.json", deps)
        replay = command("replay", "lake", "env", "leanchecker", "-v", "--fresh", "Green007")
        require("replaying Green007 with --fresh" in replay, "Replay marker missing")
        require({n: sha(wd / n) for n in FILES} == pins, "Inputs changed during build")
    result = {"status": "definitions type-checked only", "auditedDefinitions": len(deps),
              "axiomUnion": sorted({x for entries in deps.values() for x in entries}),
              "referenceComparison": False, "independentReview": False, "proofClaims": [],
              "finishedUTC": now()}
    write(run / "summary.json", result)
    print(json.dumps(result))


if __name__ == "__main__":
    main()
