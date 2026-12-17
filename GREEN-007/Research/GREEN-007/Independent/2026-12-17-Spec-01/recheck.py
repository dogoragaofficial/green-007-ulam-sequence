"""Independent GREEN-007 v0.1 specification review, 2026-12-17. No proofs."""
import datetime, hashlib, json, os, re, shutil, subprocess, sys
from pathlib import Path

MODULE = "3a10dff6ffbb3bd08ef5f06e103de87cf912d1dc5975d0a69f169e6b39df2464"
INVENTORY = "c9332651dffcca12b4d9e3c8e9b94bec3b78a2298cc7cb521fa053c242845dfb"
COMMIT = "8ace68f13a4e75a6379035dc8cb6366221ca8c1d"
ROOT = Path(__file__).resolve().parent
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
now = lambda: datetime.datetime.now(datetime.timezone.utc).isoformat()

def check(test, note):
    if not test:
        raise ValueError(note)

def save(path, data):
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

def unique(pairs):
    d = dict(pairs)
    check(len(d) == len(pairs), "Repeated JSON key")
    return d

def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8-sig"), object_pairs_hook=unique)

def outer(label):
    check(sys.platform == "linux" and os.geteuid() != 0, "Use ordinary Linux account")
    check(re.fullmatch(r"[a-zA-Z0-9_-]+", label), "Choose a new directory name")
    inv = ROOT / "Inputs.sha256"
    check(sha(inv) == INVENTORY, "Review inventory changed")
    for row in inv.read_text().splitlines():
        h, name = row.split("  ", 1)
        p = ROOT / "Inputs" / name
        check(not p.is_symlink() and p.is_file() and sha(p) == h, "Input mismatch: " + name)
    tool = Path.home() / ".local/opt/MathVerification/lean-4.37.0-linux"
    binaries = {name:sha(tool/"bin"/name) for name in ("lean", "lake", "leanchecker")}
    out = ROOT / label
    out.mkdir()
    cmd = ["bwrap", "--unshare-all", "--die-with-parent", "--new-session",
           "--ro-bind", "/usr", "/usr", "--symlink", "usr/bin", "/bin",
           "--symlink", "usr/lib", "/lib", "--symlink", "usr/lib64", "/lib64",
           "--ro-bind", str(tool), "/lean", "--ro-bind", str(ROOT/"Inputs"), "/src",
           "--ro-bind", str(ROOT/"recheck.py"), "/recheck.py",
           "--bind", str(out), "/evidence", "--dev", "/dev", "--proc", "/proc",
           "--tmpfs", "/tmp", "--tmpfs", "/work", "--chdir", "/work",
           "--clearenv", "--setenv", "PATH", "/lean/bin:/usr/bin:/bin",
           "--setenv", "LANG", "C.UTF-8", "--setenv", "HOME", "/tmp",
           "/usr/bin/python3", "-IB", "/recheck.py", "--inner"]
    meta = {"startUTC":now(), "binarySHA256":binaries, "driver":sha(__file__),
            "inputs":INVENTORY, "isolation":"bwrap, fresh /work, no network, read-only source",
            "module":MODULE, "label":label}
    save(out/"run.json", meta)
    result = subprocess.run(cmd, capture_output=True)
    (out/"driver.stdout").write_bytes(result.stdout)
    (out/"driver.stderr").write_bytes(result.stderr)
    meta.update({"endUTC":now(),"exit":result.returncode})
    save(out/"run.json",meta)
    print(result.stdout.decode(), result.stderr.decode(), flush=True)
    sys.exit(result.returncode)

def inner():
    src, logs = Path("/src"), Path("/evidence")
    cfg = src / "Formal"
    check(not list(Path.cwd().iterdir()), "Unclean build directory")
    pins = load(cfg/"source-sha256.json")
    check(set(pins) == {"Audit.lean","Green007.lean","lake-manifest.json",
                         "lakefile.toml","lean-toolchain"}, "Unexpected input list")
    for name,h in pins.items():
        shutil.copyfile(cfg/"Spec"/name,name)
        check(sha(name)==h, "Snapshot mismatch: "+name)
    check(sha("Green007.lean")==MODULE, "Unexpected module")
    check(not load("lake-manifest.json")["packages"], "Package audit required")
    check(Path("lean-toolchain").read_text().strip()=="leanprover/lean4:v4.37.0", "Wrong pin")
    mapping=load(cfg/"TargetMap.json")
    check(mapping["source"]=="Spec/Green007.lean" and mapping["sha256"]==MODULE,"Wrong map")
    names,ns={},[]
    for i,line in enumerate(Path("Green007.lean").read_text().splitlines(),1):
        if line.startswith("namespace "):
            ns.append(line.split()[1])
        elif line.startswith("end "):
            check(ns.pop()==line.split()[1],"Unexpected namespace")
        elif line.startswith("def "):
            name=".".join(ns+[line.split()[1]])
            check(name not in names,"Duplicate name")
            names[name]=i
    check(not ns and len(names)==34, "Review explicit declarations")
    ids="L D V1 V2 V3 V4 E1 E2 C1 C2 C3 G1 G2 G3".split()
    check([r["id"] for r in mapping["targets"]]==ids,"Unexpected map identifiers")
    rows,proposed=[],{}
    for r in mapping["targets"]:
        n,key=r["declaration"],r["id"]
        check(names[n]==r["line"], "Bad locator: "+n)
        last=n.split(".")[-1]
        if key in ("L","D"):
            expected={"Green007.Answers."+last+"Yes":n,"Green007.Answers."+last+"No":"¬ "+n}
        else:
            expected={"Green007.Proofs."+last:n}
        check(expected==r["candidateTheorems"],"Wrong polarity or type: "+key)
        rows.append((key,n,names[n]))
        proposed.update(expected)
    check(len(set(n for _,n,_ in rows))==14 and len(proposed)==16,"Map collision")
    check(not names.keys() & proposed.keys(),"Already declared proposed theorem")
    save(logs/"map.json",{"declarations":names,"mapped":rows,"proposedOnly":proposed})
    commands=[]
    def run(label,*args):
        t=now()
        p=subprocess.run(args,capture_output=True)
        for suffix,stream in [("out",p.stdout),("err",p.stderr)]:
            (logs/(label+"."+suffix)).write_bytes(stream)
        commands.append({"label":label,"argv":args,"startUTC":t,"endUTC":now(),"exit":p.returncode})
        save(logs/"commands.json",commands)
        check(p.returncode==0 and b"warning:" not in (p.stdout+p.stderr).lower(),
              "Failure or warning in "+label)
        return p.stdout.decode()
    check(COMMIT in run("version","lean","--version"),"Wrong build")
    run("lake-version","lake","--version")
    run("module","lean","-DwarningAsError=true","Green007.lean")
    run("build","lake","build","Green007")
    printed=run("audit","lake","env","lean","-DwarningAsError=true","Audit.lean")
    deps={}
    for n in names:
        records=re.findall("^'"+re.escape(n)+r"' (does not depend on any axioms|depends on axioms:\s*\[[^]]*\])",printed,re.M)
        check(len(records)==1, "Missing or duplicate axiom output: "+n)
        vals=records[0]
        deps[n]=[] if vals.startswith("does not") else [a.strip() for a in vals.split("[")[1][:-1].split(",")]
        check(set(deps[n]) <= {"propext","Quot.sound","Classical.choice"}, "Unexpected foundation")
    save(logs/"axioms.json",deps)
    replay=run("replay","lake","env","leanchecker","-v","--fresh","Green007")
    extra=["import Green007","set_option pp.all true"]+["#print "+n for n in names]
    extra+=["set_option pp.all false"]+["#check ("+t+" : Prop)" for t in proposed.values()]
    Path("Inspect.lean").write_text("\n".join(extra)+"\n")
    shutil.copyfile("Inspect.lean",logs/"Inspect.lean")
    run("expanded","lake","env","lean","-DwarningAsError=true","Inspect.lean")
    shutil.copyfile(src/"IndependentRule.lean","IndependentRule.lean")
    run("independent","lean","-DwarningAsError=true","IndependentRule.lean")
    check(all(sha(n)==h for n,h in pins.items()),"Spec sources changed")
    print("Clean draft elaboration and default replay finished. See replay.out for details.")
    print("34 definitions, 14 map rows, 16 proposed types only. No theorem or comparator review.")

if __name__=="__main__":
    if sys.argv[1:]==["--inner"]:
        inner()
    else:
        check(len(sys.argv)==2,"Supply a new output directory name")
        outer(sys.argv[1])
