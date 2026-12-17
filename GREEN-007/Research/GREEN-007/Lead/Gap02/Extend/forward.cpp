// GREEN-007 Gap02. Exact exploratory extension of a known U(1,2) prefix.
// Own DIF/DIT NTT, separate modulus and transform code from E02 checker.
#include <algorithm>
#include <bit>
#include <chrono>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>
using namespace std;
using u=uint32_t;
using wide=uint64_t;
constexpr u P=469762049, root=3, leaf=8192;
inline u mul(u a,u b){return wide(a)*b%P;}
u power(u a,u b){
    u v=1;
    while(b){
        if(b&1) v=mul(a,v);
        b>>=1; a=mul(a,a);
    }
    return v;
}
inline u add(u a,u b){u r=a+b; return r>=P?r-P:r;}
inline u sub(u a,u b){return a>=b?a-b:a+P-b;}
void check(bool good,const char* msg){if(!good) throw runtime_error(msg);}
auto start_time=chrono::steady_clock::now();
void report(const char* label,u length){
    cerr<<label<<" "<<length<<" seconds "<<chrono::duration<double>(chrono::steady_clock::now()-start_time).count()<<endl;
}
vector<u> tw;
void setup(u n){
    for(u q=2;wide(q)*q<=P;++q) check(P%q,"prime");
    check(has_single_bit(n) && (P-1)%n==0 && n<P,"length");
    tw.resize(n);
    for(u h=1;h<n;h*=2){
        u w=power(root,(P-1)/(2*h));
        check(power(w,h)==P-1,"root order");
        tw[h]=1;
        for(u k=1;k<h;k++) tw[h+k]=mul(tw[h+k-1],w);
    }
}
// Output is in bit-reversed order. Inverse uses positive roots too,
// with a final permutation j -> -j and normalization.
void forward(vector<u>& a){
    u n=a.size();
    for(u h=n/2;h>0;h/=2)
        for(u j=0;j<n;j+=2*h)
            for(u k=0;k<h;++k){
                u x=a[j+k], y=a[j+k+h];
                a[j+k]=add(x,y); a[j+k+h]=mul(sub(x,y),tw[h+k]);
            }
}
void inverse(vector<u>& a){
    u n=a.size();
    for(u h=1;h<n;h*=2)
        for(u j=0;j<n;j+=2*h)
            for(u k=0;k<h;++k){
                u x=a[j+k], y=mul(a[j+k+h],tw[h+k]);
                a[j+k]=add(x,y); a[j+k+h]=sub(x,y);
            }
    reverse(a.begin()+1,a.end());
    u t=power(n,P-2);
    for(u& x:a) x=mul(x,t);
}
vector<unsigned char> in;
vector<u> occ,old;
vector<vector<u>> kernel(27);
u X=0, last=0, count_new=0;
void solve(u lo,u len){
    if(len<=leaf){
        const u hi=lo+len;
        for(u x=lo;x<hi;x++){
            if(occ[x]!=1) continue;
            // Unique by counts. Find just one witness for the archive.
            u small=0;
            for(u a:old){
                if(2*a>=x) break;
                if(in[x-a]){small=a; break;}
            }
            check(small>0,"witness missing");
            cout<<x<<'\t'<<small<<'\t'<<x-small<<'\n';
            in[x]=1; ++count_new; last=x;
            for(u a:old){
                if(x+a>=hi) break;
                ++occ[x+a];
            }
        }
        if(hi%(1<<21)==0) report("computed through",hi-1);
        return;
    }
    u h=len/2;
    solve(lo,h);
    // Upper half of this cyclic product equals the ordinary product there.
    // The highest possible degree (h-1)+(2h-1) wraps only to h-2.
    {
        auto& K=kernel[countr_zero(len)];
        if(K.empty()){
            K.assign(in.begin(),in.begin()+len);
            forward(K);
        }
        vector<u> a(len);
        copy(in.begin()+lo,in.begin()+lo+h,a.begin());
        forward(a);
        for(u k=0;k<len;k++) a[k]=mul(a[k],K[k]);
        inverse(a);
        for(u k=h;k<len;k++){
            check(a[k]<=h,"coefficient");
            occ[lo+k]+=a[k];
        }
    }
    solve(lo+h,h);
}
int main(int argc,char** argv){
    ios::sync_with_stdio(false);
    check(argc==3,"usage: forward exponent prefix.tsv");
    u j=stoul(argv[1]);
    check(j>=3 && j<=25,"range");
    X=1u<<j;
    in.resize(2*X);
    occ.resize(2*X);
    ifstream f(argv[2]);
    string header; getline(f,header);
    check(header=="x\ta\tb","header"); cout<<header<<'\n';
    u x,a,b;
    while(f>>x){
        if(x>=X) break;
        check(x>last && bool(f>>a>>b),"prefix order");
        if(x<=2) check(!a && !b,"seeds");
        else check(a<b && b<x && a+b==x && in[a] && in[b],"parent");
        in[x]=1; old.push_back(x); last=x;
        cout<<x<<'\t'<<a<<'\t'<<b<<'\n';
    }
    check(in[1] && in[2],"missing seeds");
    report("prefix terms",old.size());
    setup(2*X);
    copy(in.begin(),in.end(),occ.begin());
    forward(occ);
    for(u& y:occ) y=mul(y,y);
    inverse(occ);
    wide total=0;
    for(u k=0;k<2*X;++k){
        total+=occ[k];
        u diag=k%2==0?in[k/2]:0;
        check(occ[k]<=old.size() && occ[k]%2==diag,"coefficient check");
        occ[k]=(occ[k]-diag)/2;
        if(k>=3 && k<X) check((occ[k]==1)==bool(in[k]),"prefix membership");
    }
    check(total==wide(old.size())*old.size(),"prefix square checksum");
    report("prefix square complete",X);
    solve(X,X);
    cout.flush(); check(cout.good(),"output");
    report("new terms",count_new);
    cerr<<"total members "<<old.size()+count_new<<" last "<<last<<endl;
}
