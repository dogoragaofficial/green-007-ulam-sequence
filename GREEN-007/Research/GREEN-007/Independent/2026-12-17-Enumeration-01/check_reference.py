"""Independent GREEN-007 E2/C2/E1 statement check. No solution is read or built."""
from pathlib import Path
import datetime, hashlib, json, os, re, subprocess, sys
root=Path(__file__).resolve().parent
src=root/"Inputs"
pin={
    "Green007.lean":"3a10dff6ffbb3bd08ef5f06e103de87cf912d1dc5975d0a69f169e6b39df2464",
    "Challenge.lean":"16e1925fdf8007d757b4408ab45e1cd29118fa6d8704b65ffd6b4ed12f1e03cc",
    "claims.json":"ee54f60201975fc7683b0685ddec57373b2e00bfef8eff8ba74ae3699bbd96df",
    "Inventory.json":"10e52808267754ccb71e3eaad3d349508a0c6bf199f19b80a2399ceefa582fe8"}
ids={"E2":"unbounded","C2":"valuesToGreedy","E1":"greedyExists"}
sha=lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
utc=lambda:datetime.datetime.now(datetime.timezone.utc).isoformat()
def require(test,reason):
    if not test:
        raise ValueError(reason)
def unique(items):
    require(len(items)==len(dict(items)),"Repeated key")
    return dict(items)
def get(name):
    return json.loads((src/name).read_bytes(),object_pairs_hook=unique)
require(len(sys.argv)==2 and re.fullmatch(r"[a-zA-Z0-9_-]+",sys.argv[1]),"Choose a new run directory")
require(os.geteuid()!=0,"Run under ordinary Ubuntu user")
for name,h in pin.items():
    require(sha(src/name)==h,"Changed source: "+name)
inventory,claims=get("Inventory.json"),get("claims.json")
names={"Green007.Proofs."+name:inventory[key]["scope"] for key,name in ids.items()}
require(claims==names and all(inventory[k]["theorem"]=="Green007.Proofs."+n for k,n in ids.items()),"Claim inventory mismatch")
text=(src/"Challenge.lean").read_text()
require(re.findall(r"^import (\S+)$",text,re.M)==["Green007"],"Unexpected import")
require(re.findall(r"^theorem (\w+) : Obligations\.(\w+) := by\n  sorry$",text,re.M)==[(n,n) for n in ids.values()],"Reference bodies or names")
require(text.count("sorry")==3,"Unexpected reference admissions")
out=root/sys.argv[1]
out.mkdir()
tool=Path.home()/".local/opt/MathVerification/lean-4.37.0-linux"
lean=tool/"bin"/"lean"
require(sha(lean)=="d42bdbe506509e88ecadfef183c0df6f55ddb4dd0c7a9933cb224000c0688490","Unmatched Lean")
checks=["import Challenge"]
for n in ids.values():
    checks+=["#check Green007.Proofs."+n,"#print axioms Green007.Proofs."+n,
             "#print Green007.Obligations."+n,"#print axioms Green007.Obligations."+n]
checks.extend("#print Green007."+n for n in ["ulam","Increasing","Enumerates","IndexPair","UniqueIndexSum","Greedy"])
(out/"inspect.txt").write_text("\n".join(checks)+"\n")
commands="""set -eu
lean --version
lean -DwarningAsError=true -o Green007.olean Green007.lean
lean -o Challenge.olean Challenge.lean
lean -DwarningAsError=true --stdin < /inspect.txt
"""
cmd=["bwrap","--unshare-all","--die-with-parent","--new-session",
     "--ro-bind","/usr","/usr","--symlink","usr/bin","/bin",
     "--symlink","usr/lib","/lib","--symlink","usr/lib64","/lib64",
     "--ro-bind",str(tool),"/lean","--dev","/dev","--proc","/proc",
     "--tmpfs","/tmp","--tmpfs","/work","--chdir","/work","--clearenv",
     "--setenv","PATH","/lean/bin:/usr/bin:/bin","--setenv","LANG","C.UTF-8",
     "--setenv","HOME","/tmp","--setenv","LEAN_PATH","/work",
     "--ro-bind",str(out/"inspect.txt"),"/inspect.txt"]
for file in ("Green007.lean","Challenge.lean"):
    cmd+=["--ro-bind",str(src/file),"/work/"+file]
start=utc()
result=subprocess.run(cmd+["/bin/sh","-c",commands],capture_output=True)
(out/"stdout.txt").write_bytes(result.stdout)
(out/"stderr.txt").write_bytes(result.stderr)
data={"startUTC":start,"endUTC":utc(),"exit":result.returncode,"inputs":pin,
      "lean":sha(lean),"reviewScript":sha(Path(__file__)),"claims":names,"commands":commands.splitlines(),
      "scope":"Comparator statements only. Three intentional reference admissions. No proof input."}
(out/"record.json").write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n")
s=result.stdout.decode()
print(s,result.stderr.decode())
require(result.returncode==0 and not result.stderr,"Unexpected exit or stderr")
warnings=[line for line in s.splitlines() if "warning:" in line]
require(len(warnings)==3 and all("Challenge.lean:" in line and "sorry" in line for line in warnings),"Review diagnostics")
for n in ids.values():
    require("Green007.Proofs."+n+" : Green007.Obligations."+n in s,"Reference type mismatch")
    require("'Green007.Proofs."+n+"' depends on axioms: [sorryAx]" in s,"Unexpected placeholder dependencies")
    require("'Green007.Obligations."+n+"' does not depend on any axioms" in s,"Unexpected definition dependencies")
print("Three names, scopes and Lean types match. No proof checked.")
