"""E01. Reconstruct every path by dynamic programming. Python standard library only."""
import sys, csv, gzip, math, bisect
from pathlib import Path
from array import array
from collections import defaultdict, Counter
from contextlib import ExitStack

out=Path(sys.argv[1])
N=2**24-1
L=2**23
KS=(16,64,256,1024)
ALPHA=2.5714474995
def check(ok,*context):
    if not ok: raise ValueError(context)
def tab(name,header):
    f=stack.enter_context((out/(name+'.tsv')).open('x',newline=''))
    writer=csv.writer(f,delimiter='\t',lineterminator='\n')
    writer.writerow(header.split())
    return writer.writerow
def col(): return array('I',[0])
def dec(u): return format(u,'.12f')
def phase(u): return (ALPHA*u)%math.tau
def fractions(ds,x): return [dec(z/(x-2)) for z in ds]
def rises(i):
    return [D[i] for D in ds]
def pathrow(i):
    return [i,X[i],depth[i],X[i]-2,*rises(i),*fractions(rises(i),X[i])]
def better(i,j,D):
    # Iterate in ascending order, retain smallest x on a tie.
    return D[i]*(X[j]-2)>D[j]*(X[i]-2)
def witness(i):
    x=X[i]; b=X[B[i]]; a=x-b
    return [i,x,a,b,x-X[i-1],dec(phase(x)),dec(phase(a)),dec(phase(b)),desc[i],late[i],a*late[i]]
PATH='i x depth distance D16 D64 D256 D1024 f16 f64 f256 f1024'
WIT='i x a b prev_gap phi_x phi_a phi_b descendants late_descendants late_jump_distance'
stack=ExitStack()
with stack:
    X=col(); B=col(); depth=col(); ds=[col() for k in KS]
    position=array('I',[0])*(N+1)
    check(position.itemsize>=4,'unsigned array size')
    small=stack.enter_context((out/'small-paths.tsv').open())
    check(next(small).split()==['x','depth','D16','D64','D256','D1024'],'small header')
    raw=stack.enter_context((out/'terms.tsv').open())
    check(next(raw)=='x\ta\tb\n','input header')
    for i,line in enumerate(raw,1):
        x,a,b=map(int,line.split())
        if i<=2:
            check((x,a,b)==(i,0,0),'seeds')
            j=0; d=0; vals=[0]*4
        else:
            check(X[-1]<x<=N and x==a+b and 0<a<b and position[a] and position[b],'edge',x)
            j=position[b]
            d=depth[j]+1
            vals=[D[j]+(a if a>k else 0) for D,k in zip(ds,KS)]
            check(x-2>=vals[0]>=vals[1]>=vals[2]>=vals[3]>=0,'range',x)
            if x<=65535:
                check([x,d,*vals]==list(map(int,next(small).split())),'small path',x)
        X.append(x); position[x]=i; B.append(j); depth.append(d)
        for D,v in zip(ds,vals): D.append(v)
    check(not small.read(),'extra small paths')
    n=len(X)-1
    lo=bisect.bisect_left(X,L)
    check(X[18858]-X[18857]==315,'S15 gap')
    print('Direct small-path depths and four sums agree. S15 gap',X[18857],X[18858],X[18858]-X[18857])
    print('last',pathrow(n),'late starts',lo,X[lo],flush=True)

    # Count occurrences of each directed edge in paths rooted at all or late endpoints.
    desc=array('I',[1])*(n+1)
    late=array('I',[0])*lo+array('I',[1])*(n+1-lo)
    for i in range(n,2,-1):
        desc[B[i]]+=desc[i]
        late[B[i]]+=late[i]
    check(desc[2]==n-1 and late[2]==n-lo+1,'root counts')
    check(sum((X[i]-X[B[i]])*desc[i] for i in range(3,n+1))==sum(X)-1-2*(n-1),'total distance')
    check(sum((X[i]-X[B[i]])*late[i] for i in range(3,n+1))==sum(X[lo:])-2*(n-lo+1),'late distance')

    # Every fraction is reconstructible as its exact integer numerator over distance.
    with (out/'paths.tsv.gz').open('xb') as f, gzip.GzipFile(filename='',fileobj=f,mode='wb',mtime=0,compresslevel=5) as z:
        z.write(b'i\tx\tdepth\tdistance\tD16\tD64\tD256\tD1024\n')
        for i in range(3,n+1):
            z.write(('\t'.join(map(str,[i,X[i],depth[i],X[i]-2,*rises(i)]))+'\n').encode('ascii'))

    block=tab('blocks','axis j left right_exclusive partial count k total_distance total_D pooled_fraction mean_fraction min_x min_D min_fraction max_i max_x max_depth max_D max_distance max_fraction end_x end_D end_fraction direct_gt_k largest_a largest_a_at max_gap max_gap_at')
    winners=set()
    def report(axis,j,left,right,first,stop,partial):
        if first>=stop: return
        ix=range(first,stop)
        den=sum(X[i]-2 for i in ix)
        largest=max(ix,key=lambda i:X[i]-X[B[i]])
        biggestgap=max(ix,key=lambda i:X[i]-X[i-1])
        for D,k in zip(ds,KS):
            low=high=first
            direct=0
            for i in ix:
                if better(i,high,D): high=i
                if better(low,i,D): low=i
                if X[i]-X[B[i]]>k: direct+=1
            num=sum(D[first:stop])
            mean=math.fsum(D[i]/(X[i]-2) for i in ix)/(stop-first)
            frac=lambda i:dec(D[i]/(X[i]-2))
            row=[axis,j,left,right,partial,stop-first,k,den,num,dec(num/den),dec(mean),X[low],D[low],frac(low),
                 high,X[high],depth[high],D[high],X[high]-2,frac(high),X[stop-1],D[stop-1],frac(stop-1),direct,
                 X[largest]-X[B[largest]],X[largest],X[biggestgap]-X[biggestgap-1],X[biggestgap]]
            block(row)
            if axis=='value':
                winners.add(high)
                if j==23: print('final block',row,flush=True)
    for j in range(1,24):
        l=2**j; r=2*l
        report('value',j,l,r,max(3,bisect.bisect_left(X,l)),bisect.bisect_left(X,r),0)
        if l<=n: report('index',j,l,r,max(3,l),min(n+1,r),int(r>n+1))
    report('all',0,3,N+1,3,n+1,0)

    traced=tab('selected-paths','start_x step '+WIT)
    for start in sorted(winners|{n}):
        i=start; step=0; sums=[0]*4
        while i!=2:
            step+=1; a=X[i]-X[B[i]]
            sums=[v+(a if a>k else 0) for v,k in zip(sums,KS)]
            traced([X[start],step,*witness(i)])
            i=B[i]
        check(step==depth[start] and sums==rises(start),'explicit descent',X[start])
    print('All value maxima and last term retraced',len(winners|{n}),flush=True)

    exceptional=tab('jumps',WIT+' relative_quarter record_a D1024 f1024')
    impact=tab('impact','a edges late_edges path_occurrences late_path_occurrences distance late_distance late_share')
    big=tab('large-gaps','left right gap '+WIT+' D1024 f1024 crossings late_paths_crossing top_crossing_x top_crossing_a top_crossing_b top_crossing_late_paths')
    phases=tab('phase','scope group count mean_cos_x mean_sin_x mean_abs_phi_x_minus_pi mean_abs_phi_a_minus_pi mean_abs_phi_b_minus_pi parents_same_side_child_opposite mean_f1024 pooled_f1024')
    exceptions=tab('cos-nonnegative','i x phi_x cos_x')
    groups=defaultdict(lambda:[0]*10)
    gaps=[i for i in range(3,n+1) if X[i]-X[i-1]>=256]
    cross={j:[0,0,0] for j in gaps}
    by_a=defaultdict(lambda:[0]*4)
    record=0; ne=0
    for i in range(1,n+1):
        x=X[i]
        p=phase(x); c=math.cos(p)
        if c>=0: exceptions([i,x,dec(p),dec(c)])
        if i<3: continue
        b=X[B[i]]; a=x-b; gap=x-X[i-1]
        q=phase(a); r=phase(b)
        if a>1024 or 4*a>=x or a>record:
            exceptional([*witness(i),int(4*a>=x),int(a>record),ds[3][i],dec(ds[3][i]/(x-2))])
            ne+=1
        record=max(record,a)
        arr=by_a[a]
        arr[0]+=1; arr[1]+=int(i>=lo); arr[2]+=desc[i]; arr[3]+=late[i]
        if a>=256:
            for j in gaps[bisect.bisect_right(gaps,B[i]):bisect.bisect_right(gaps,i)]:
                acc=cross[j]
                acc[0]+=1; acc[1]+=late[i]
                if not acc[2] or late[i]>late[acc[2]]: acc[2]=i
        sign=int((q-math.pi)*(r-math.pi)>0 and (q-math.pi)*(p-math.pi)<0)
        labels=['all','a>1024' if a>1024 else 'a<=1024',
                'gap>=256' if gap>=256 else 'gap<256']
        if a in (2,3,47,69): labels.append('a_special')
        if a<=1024 and a not in (2,3,47,69): labels.append('a_other_small')
        if 4*a>=x: labels.append('a>=x/4')
        if ds[3][i]*10>9*(x-2): labels.append('f1024>0.9')
        s=math.sin(p)
        px=abs(p-math.pi); pa=abs(q-math.pi); pb=abs(r-math.pi)
        tail=ds[3][i]; frac=tail/(x-2)
        for scope in (['full','late'] if i>=lo else ['full']):
            for label in labels:
                st=groups[scope,label]
                st[0]+=1; st[1]+=c; st[2]+=s; st[3]+=px; st[4]+=pa; st[5]+=pb
                st[6]+=sign; st[7]+=frac; st[8]+=tail; st[9]+=x-2
    for (scope,label),v in sorted(groups.items()):
        phases([scope,label,v[0],*(dec(z/v[0]) for z in v[1:6]),v[6],dec(v[7]/v[0]),dec(v[8]/v[9])])
    perlate=sum(X[lo:])-2*(n+1-lo)
    for a,(count,lc,oc,loc) in sorted(by_a.items(),key=lambda z:(-z[0]*z[1][3],z[0])):
        impact([a,count,lc,oc,loc,a*oc,a*loc,dec(a*loc/perlate)])
    for k,D in zip(KS,ds):
        check(sum(a*v[2] for a,v in by_a.items() if a>k)==sum(D),'full regroup',k)
        check(sum(a*v[3] for a,v in by_a.items() if a>k)==sum(D[lo:]),'late regroup',k)
    for j in gaps:
        cnt,num,i=cross[j]
        check(num==n-max(lo,j)+1,'crossing count',j)
        big([X[j-1],X[j],X[j]-X[j-1],*witness(j),ds[3][j],dec(ds[3][j]/(X[j]-2)),cnt,num,X[i],X[i]-X[B[i]],X[B[i]],late[i]])
    print('Gap crossings and four edge regroupings match. Long gaps',len(gaps),'exceptional rows',ne,'distinct a',len(by_a))
