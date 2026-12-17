"""Bundle the single recorded local proof draft and test the extracted contents."""
from pathlib import Path
import tempfile
import zipfile
import shutil
import subprocess
import hashlib
import sys

base = Path(__file__).resolve().parent
integrity = base.parents[2] / "integrity.py"
if hashlib.sha256(integrity.read_bytes()).hexdigest() != "84332edce2e27b782ce1bb670095d425d64dc59250a1f4c204becbf704152001":
    raise ValueError("Check integrity.py before use")
items = ("Inputs", "Inputs.sha256", "Notes", "Runs/author-728kagh4", "README.md", "ProofNotes.md",
         "Worklog.md", "Sources.md", "local_build.py", "pins.json", "package.py", "Green007.lean",
         "Solution.lean", "claims.json", "TargetMap.json", "lean-toolchain", "lakefile.toml",
         "lake-manifest.json")
archive = base / "GREEN-007-Construction01-Author-0.1.zip"
with tempfile.TemporaryDirectory(dir=base, prefix="pack-") as t:
    stage = Path(t) / "Author"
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
    subprocess.run([sys.executable, integrity, "check", extracted / "Author"], check=True)
    for file in [archive, stage / "SHA256SUMS.json"]:
        print(hashlib.sha256(file.read_bytes()).hexdigest(), file.name)
