// GREEN-007 GapForcing01 | exploratory bit intersections only, no proof certificate.
#include <algorithm>
#include <bit>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <vector>
#include <fstream>
#include <string>
using namespace std;
using B=uint64_t;
constexpr int M=1<<26;
vector<B> U(M/64+2), R(M/64+2);
bool mem(int x){return 0<x && x<M && (U[x>>6]>>(x&63)&1);}
struct Row{int z,p,a,b,v,r=0,first=0,both=0;};
void scan(Row &w){
    const int S=w.p+w.v, lo=w.v+1, hi=(S-1)/2;
    const int delta=M-S, sh=delta&63, ofs=delta>>6;
    assert(lo<=hi && hi<M && w.p<S && S<w.z);
    const int L=lo>>6, H=hi>>6;
    for(int j=L;j<=H;j++){
        B rev=R[j+ofs]>>sh;
        if(sh) rev|=R[j+ofs+1]<<(64-sh);
        B q=U[j]&rev;
        if(j==L) q&=~B(0)<<(lo&63);
        if(j==H) q&=~B(0)>>(63-(hi&63));
        w.r+=popcount(q);
        while(q && !w.both){
            int c=64*j+countr_zero(q),d=S-c;
            if(!w.first) w.first=c;
            if(!mem(w.z-c)&&!mem(w.z-d)) w.both=c;
            q&=q-1;
        }
    }
    assert(w.first && mem(w.first)&&mem(S-w.first));
}
int main(){
    ifstream f("../../Lead/Gap02/Extend/run01/terms.tsv");
    string s;getline(f,s);assert(s=="x\ta\tb");
    vector<int> small;
    vector<Row> rows;
    int x,a,b,p=0,n=0;
    while(f>>x>>a>>b){
        assert(p<x&&x<M);
        if(n>=2) assert(0<a&&a<b&&b<=p&&a+b==x&&mem(a)&&mem(b));
        ++n;
        U[x>>6]|=B(1)<<(x&63);
        R[(M-x)>>6]|=B(1)<<((M-x)&63);
        if(x<=128) small.push_back(x);
        if(x>=(1<<12)&&x-p>128)
            for(int v:small) rows.push_back({x,p,a,b,v});
        p=x;
    }
    assert(n==4964115&&p==67108825&&small.size()==30);
    fprintf(stderr,"scanning %zu gap and offset pairs\n",rows.size());
    #pragma omp parallel for schedule(dynamic,60) num_threads(4)
    for(size_t i=0;i<rows.size();i++) scan(rows[i]);
    FILE* out=fopen("scan.tsv","w"); assert(out);
    fprintf(out,"z\tp\ta\tb\tv\talternatives\tfirst_c\tfirst_both_missing_c\n");
    for(auto w:rows) fprintf(out,"%d\t%d\t%d\t%d\t%d\t%d\t%d\t%d\n",w.z,w.p,w.a,w.b,w.v,w.r,w.first,w.both);
    assert(!fclose(out));
}
