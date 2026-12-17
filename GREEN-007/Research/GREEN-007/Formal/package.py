"""Package the recorded draft only. Run from Formal in the team's shared kit."""
from pathlib import Path
import tempfile
import zipfile
import shutil
import subprocess
import hashlib
import sys

base = Path(__file__).resolve().parent
integrity = base.parent.parent / "integrity.py"
if hashlib.sha256(integrity.read_bytes()).hexdigest() != "84332edce2e27b782ce1bb670095d425d64dc59250a1f4c204becbf704152001":
    raise ValueError("Check integrity.py before use")
items = ("Spec", "Runs/spec-lt68c3kf", "Drafts/first", "README.md", "Worklog.md", "Sources.md",
         "source-sha256.json", "TargetMap.json", "reproduce.py", "check_map.py", "map-check.log",
         "first-elaboration.log", "package.py")
archive = base / "GREEN-007-Formal-0.1.zip"
with tempfile.TemporaryDirectory(dir=base, prefix="pack-") as t:
    stage = Path(t) / "Formal"
    for item in items:
        p = base / item
        dst = stage / item
        dst.parent.mkdir(parents=True, exist_ok=True)
        if p.is_dir():
            shutil.copytree(p, dst)
        else:
            shutil.copyfile(p, dst)
    subprocess.run([sys.executable, integrity, "create", stage], check=True)
    with zipfile.ZipFile(archive, "x", zipfile.ZIP_DEFLATED) as out:
        for path in sorted(stage.rglob("*")):
            if path.is_file():
                out.write(path, path.relative_to(t))
    extracted = Path(t) / "unpacked"
    with zipfile.ZipFile(archive) as z:
        if z.testzip() is not None:
            raise ValueError("Corrupt archive")
        z.extractall(extracted)
    subprocess.run([sys.executable, integrity, "check", extracted / "Formal"], check=True)
    subprocess.run([sys.executable, "check_map.py"], cwd=extracted / "Formal", check=True)
    for file in [archive, stage / "SHA256SUMS.json"]:
        print(hashlib.sha256(file.read_bytes()).hexdigest(), file.name)
