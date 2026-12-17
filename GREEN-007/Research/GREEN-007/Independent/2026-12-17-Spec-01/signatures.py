"""Check the supplementary review predicates separately. Never build a proof."""
from pathlib import Path
import hashlib, subprocess, json, datetime, re, sys, os
now=lambda:datetime.datetime.now(datetime.timezone.utc).isoformat()
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
here=Path(__file__).resolve().parent
tool=Path.home()/".local/opt/MathVerification/lean-4.37.0-linux"
pin=json.loads((here/"Run01"/"run.json").read_text())["binarySHA256"]["lean"]
if os.geteuid()==0 or sha(tool/"bin"/"lean")!=pin or not re.fullmatch(r"[a-zA-Z0-9_-]+",sys.argv[1]):
    sys.exit("Check user, toolchain or run label")
out=here/sys.argv[1]
out.mkdir()
files={"Green007.lean":here/"Inputs/Formal/Spec/Green007.lean",
       "IndependentRule.lean":here/"Inputs/IndependentRule.lean",
       "ReviewSignatures.lean":here/"ReviewSignatures.lean"}
cmd=["bwrap","--unshare-all","--die-with-parent","--new-session",
     "--ro-bind","/usr","/usr","--symlink","usr/bin","/bin",
     "--symlink","usr/lib","/lib","--symlink","usr/lib64","/lib64",
     "--ro-bind",str(tool),"/lean","--dev","/dev","--proc","/proc",
     "--tmpfs","/tmp","--tmpfs","/work","--chdir","/work","--clearenv",
     "--setenv","PATH","/lean/bin:/usr/bin:/bin","--setenv","LANG","C.UTF-8",
     "--setenv","HOME","/tmp","--setenv","LEAN_PATH","/work"]
for name,p in files.items():
    cmd+=["--ro-bind",str(p),"/work/"+name]
script="""set -ex
lean -DwarningAsError=true -o Green007.olean Green007.lean
lean -DwarningAsError=true -o IndependentRule.olean IndependentRule.lean
lean -DwarningAsError=true ReviewSignatures.lean
"""
log={"startUTC":now(),"hashes":{name:sha(p) for name,p in files.items()},"lean":pin,
     "commands":script.splitlines()[1:],"driver":sha(Path(__file__))}
q=subprocess.run(cmd+["/bin/sh","-c",script],capture_output=True)
(out/"signatures.out").write_bytes(q.stdout)
(out/"signatures.err").write_bytes(q.stderr)
log.update({"endUTC":now(),"exit":q.returncode})
(out/"run.json").write_text(json.dumps(log,indent=2)+"\n")
print(q.stderr.decode(),q.stdout.decode())
if q.returncode or b"warning:" in (q.stderr+q.stdout).lower():
    sys.exit(1)
