from pathlib import Path
import json, hashlib,zipfile,collections
kit=Path(r'C:\Users\Mathias\OpenBot\Shared\MathVerification')
g=kit/'GREEN-007'
out=Path(r'C:\Users\Mathias\OpenBot\Agents\agent-a1b44d63-d779-491a-83d3-bdf335dfb06b\output\pdf')
sha=lambda d:hashlib.sha256(d).hexdigest()
archives={'study-04':out/'GREEN-007-study04/GREEN-007-offsets-evidence.zip','note':out/'GREEN-007-evidence-01.zip','E01':g/'Experiments/GREEN-007-E01.zip','paths':out.parent/'GREEN-007-path-check.zip'}
archives.update({'study-'+s:next((out/('GREEN-007-study'+s)).glob('*.zip')) for s in ['01','02','03b','03']})
archives.update({'annex-'+p.stem:p for p in sorted(g.rglob('*.zip')) if p not in archives.values()})
if __name__=='__main__':
    idx={}
    for label,z in archives.items():
        with zipfile.ZipFile(z) as f:
            names=f.namelist()
            print(label,len(names),names[:1],sum(i.file_size for i in f.infolist()))
            new=[]
            for i in names:
                d=sha(f.read(i))
                if d not in idx:
                    new.append((i,f.getinfo(i).file_size))
                    idx[d]=i
            if label!='study-04':
                print(len(new),'new',sum(n for _,n in new),[i for i,n in new][:16])
            print('non standard',[i for i in names if Path(i).suffix.lower() in ['.png','.exe','.olean','.bin','.gz','.zip','.pdf'] and label!='study-04'][:4])
