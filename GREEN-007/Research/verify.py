"""Build a clean Lean project and retain the sandboxed comparator report.
Run as an ordinary Linux user, with only trusted project metadata and reference.
This records mechanical checks. It does not decide mathematical intent or novelty.
"""
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

PIN = "leanprover/lean4:v4.37.0"
COMMIT = "8ace68f13a4e75a6379035dc8cb6366221ca8c1d"
BIN = Path.home() / ".local/opt/MathVerification/lean-4.37.0-linux/bin"
KERNELS = {"Lean default", "Lean paranoid", "lean4lean", "nanoda", "con-leche", "con-ron"}
STANDARD = {"propext", "Classical.choice", "Quot.sound"}
INPUTS = {"lean-toolchain", "lakefile.toml", "lake-manifest.json", "claims.json",
          "comparator.json", "Challenge.lean", "Solution.lean"}


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def unique(pairs):
    out = {}
    for key, value in pairs:
        require(key not in out, f"Duplicate JSON key {key}")
        out[key] = value
    return out


def read(path):
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique)


def check_inputs(project):
    require((project/"lean-toolchain").read_text().strip() == PIN, "Wrong Lean pin")
    cfg = read(project/"comparator.json")
    claims = read(project/"claims.json")
    require(set(cfg) == {"challenge_module", "solution_module", "theorem_names",
                         "permitted_axioms"}, "Unexpected comparator options")
    require(cfg["challenge_module"] == "Challenge" and cfg["solution_module"] == "Solution",
            "Use separate Challenge and Solution modules")
    names = cfg["theorem_names"]
    require(isinstance(claims, dict) and claims and isinstance(names, list)
            and set(claims) == set(names) and len(names) == len(claims),
            "Require one distinct target per claim")
    require(all(k.strip() and isinstance(v, str) and v.strip() for k,v in claims.items()),
            "Empty theorem name or claim")
    allowed = cfg["permitted_axioms"]
    require(isinstance(allowed, list) and set(allowed) <= STANDARD, "Additional axioms")
    for pkg in read(project/"lake-manifest.json")["packages"]:
        require(pkg["type"] == "git" and re.fullmatch(r"[a-fA-F0-9]{40}", pkg["rev"]),
                "Pin every dependency to an exact Git revision")
    # Conservative source check in addition to the transitive kernel audit.
    for source in project.rglob("*.lean"):
        if source == project/"Challenge.lean":
            continue
        require(not re.search(r"\b(sorry|admit|axiom|sorryAx|native_decide|trustCompiler|"
                              r"skipKernelTC)\b|\+\s*native\b", source.read_text()),
                f"Remove proof shortcuts or reserved words from {source.name}")
    return cfg


def check_report(result, cfg):
    require(result["judgement"] == "accepted" and result["sandboxed"] is True,
            "No sandboxed acceptance")
    report = result["report"]
    require(all(report["config"][key] == val for key,val in cfg.items()),
            "Reported targets or policy changed")
    for step in ("resolve_dependencies", "build_challenge", "export_challenge",
                 "build_solution", "export_solution", "compare_statements", "check_axioms"):
        require(report[step]["judgement"] == "success", f"Missing or failed {step}")
    kernels = report["kernel_reports"]
    require(KERNELS <= kernels.keys() and all(item["judgement"] == "success"
            for item in kernels.values()), "Missing or failed kernel")
    proc = report["build_solution"]["output"]["proc"]
    build = proc["stdout"] + "\n" + proc["stderr"]
    require("warning:" not in build.lower(), "Resolve solution warnings")
    for name in cfg["theorem_names"]:
        require(f"'{name}' depends on axioms:" in build or
                f"'{name}' does not depend on any axioms" in build,
                f"Include #print axioms {name} in Solution.lean")
    return build


def main():
    require(len(sys.argv) == 2, "Usage: python3 verify.py PROJECT")
    require(sys.platform == "linux" and os.geteuid() != 0, "Use a non-root Linux user")
    project = Path(sys.argv[1]).resolve(strict=True)
    require(project.is_dir(), "Expected a project folder")
    env = {"HOME": str(Path.home()), "PATH": f"{BIN}:/usr/bin:/bin", "LANG": "C.UTF-8"}
    version = subprocess.check_output([BIN/"lean","--version"], env=env, text=True).strip()
    require(COMMIT in version, "Unexpected toolchain build")
    results = Path(__file__).resolve().parent/"Runs"
    results.mkdir(exist_ok=True)
    run = Path(tempfile.mkdtemp(prefix="run-", dir=results))
    print("Evidence:", run, flush=True)
    (run/"lean-version.txt").write_text(version + "\n")
    with tempfile.TemporaryDirectory(prefix="proof-") as directory:
        clean = Path(directory)
        hashes = {}
        for folder, dirs, files in os.walk(project):
            dirs[:] = [d for d in dirs if d not in {".lake", ".git", "Runs"}]
            for d in dirs:
                require(not (Path(folder)/d).is_symlink(), "Symlinked directory")
            for file in files:
                path = Path(folder)/file
                rel = path.relative_to(project)
                if str(rel) not in INPUTS and path.suffix != ".lean":
                    continue
                require(not path.is_symlink() and path.is_file(), "Invalid source path")
                dest = clean/rel
                dest.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(path, dest)
                hashes[str(rel)] = hashlib.sha256(dest.read_bytes()).hexdigest()
        require(INPUTS <= hashes.keys(), f"Missing inputs {INPUTS - hashes.keys()}")
        cfg = check_inputs(clean)
        (run/"source-sha256.json").write_text(json.dumps(hashes, indent=2, sort_keys=True))
        shutil.copytree(clean, run/"Sources")
        command = [BIN/"lake", "comparator", "--paranoid", "--json"]
        with (run/"report.json").open("wb") as out, (run/"stderr.txt").open("wb") as err:
            completed = subprocess.run(command, cwd=clean, env=env, stdout=out, stderr=err)
        require(completed.returncode == 0, "Comparator rejected the submission or could not run")
        build = check_report(read(run/"report.json"), cfg)
        print(build)
        print("Mechanical checks passed. Independent review of scope and reproduction required.")


if __name__ == "__main__":
    try:
        main()
    except Exception as error:
        sys.exit(f"UNVERIFIED: {error}")
