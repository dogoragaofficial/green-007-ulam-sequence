// Check a completed term file by squaring the indicator polynomial modulo P.
// No source code or representation-search routine shared with the generator.
#include <bit>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>
#include <algorithm>
using namespace std;
using U = uint32_t;
using Wide = uint64_t;
constexpr U P=2013265921, G=31;
inline U mul(U a,U b){ return (Wide(a)*b)%P; }
U power(U a,U t){
    U r=1;
    while(t){ if(t%2) r=mul(r,a); a=mul(a,a); t>>=1; }
    return r;
}
void require(bool test,const string& msg){ if(!test) throw runtime_error(msg); }
void transform(vector<U>& v,bool inv){
    const U n=v.size();
    U w=power(G,(P-1)/n);
    require(power(w,n)==1 && power(w,n/2)==P-1,"root order");
    if(inv) w=power(w,P-2);
    for(U i=1,j=0;i<n;++i){
        U b=n/2;
        while(j&b){ j^=b; b/=2; }
        j^=b;
        if(i<j) swap(v[i],v[j]);
    }
    vector<U> tw(n/2);
    for(U h=1;h<n;h*=2){
        const U step=power(w,n/(2*h));
        tw[0]=1;
        for(U j=1;j<h;++j) tw[j]=mul(tw[j-1],step);
        for(U i=0;i<n;i+=2*h) for(U j=0;j<h;++j){
            U q=v[i+j], r=mul(v[i+h+j],tw[j]);
            v[i+j]=(q+r>=P?q+r-P:q+r);
            v[i+j+h]=(q>=r?q-r:q+P-r);
        }
    }
    if(inv){
        const U scale=power(n,P-2);
        for(auto& x:v) x=mul(x,scale);
    }
}
int main(int argc,char** argv){
    require(argc==3,"usage: convolution limit terms.tsv");
    const U bound=stoul(argv[1]);
    require(3<=bound && bound<(1u<<26),"bound");
    const U n=bit_ceil(2*bound+1);
    for(U i=2;Wide(i)*i<=P;++i) if(P%i==0) throw runtime_error("modulus");
    require((P-1)%n==0 && bound<P,"transform length or wrap");
    cout<<"modulus "<<P<<" n "<<n<<" limit "<<bound<<endl;
    ifstream f(argv[2]);
    string header;
    getline(f,header);
    require(header=="x\ta\tb","header");
    vector<U> a(n);
    vector<unsigned char> in(bound+1);
    U x,s,t,last=0,m=0;
    while(f>>x){
        require(bool(f>>s>>t),"parse");
        require(x>last && x<=bound,"order");
        if(x<3) require(s==0 && t==0,"seeds");
        else require(0<s && s<t && t<x && s+t==x && in[s] && in[t],"parents");
        in[x]=1; a[x]=1; ++m; last=x;
    }
    require(f.eof() && in[1] && in[2],"parse or missing seed");
    transform(a,false);
    for(auto& e:a) e=mul(e,e);
    transform(a,true);
    U none=0,many=0,one=0,mx=0;
    Wide all=0;
    for(U k=0;k<n;++k){
        all+=a[k];
        const U diag=(k%2==0 && k/2<=bound)?in[k/2]:0;
        if(a[k]>m || a[k]%2!=diag || (k>2*bound && a[k])) throw runtime_error("coefficient range or parity");
        if(k<3 || k>bound) continue;
        U pairs=(a[k]-diag)/2;
        if((pairs==1)!=bool(in[k])) throw runtime_error("membership at "+to_string(k));
        if(!pairs) ++none;
        else if(pairs==1) ++one;
        else ++many;
        mx=max(mx,pairs);
    }
    require(all==Wide(m)*m && one+2==m && none+many+m==bound,"totals");
    cout<<"members "<<m<<" last "<<last<<" none "<<none<<" unique "<<one<<" multiple "<<many
        <<" max_pairs "<<mx<<" sum_all_ordered "<<all<<'\n';
    cout<<"PASS membership all candidates 3.."<<bound<<", distinct parent witnesses all nonseeds\n";
}
