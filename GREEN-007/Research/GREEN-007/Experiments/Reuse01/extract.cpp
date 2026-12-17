// Study 04. Read the immutable tables. Rebuild initial and short-radius choices.
#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <string>
#include <stdexcept>
#include <vector>
#include <sstream>
using namespace std;
constexpr int N=1<<26;
vector<unsigned char> U(N);
vector<int> terms,V;
struct Gap {int p,z,a,b;};
vector<Gap> gaps;
void require(bool ok,const string& msg){ if(!ok) throw runtime_error(msg); }
long long sparse=0, peeks=0;
void input(string fn){
    ifstream f(fn); string line;
    getline(f,line); require(line=="x\ta\tb","term schema");
    int p=0,z,a,b;
    while(f>>z>>a>>b){
        if(z<=p||z>=N) throw runtime_error("order");
        if(z<3) require(a==0&&b==0,"seed");
        else if(!(0<a&&a<b&&b<=p&&a+b==z&&U[a]&&U[b])) throw runtime_error("parent");
        if(z<=128) V.push_back(z);
        if(z-p>128){
            require(z>=4096,"unexpected early gap");
            gaps.push_back({p,z,a,b});
        }
        terms.push_back(z); U[z]=1; p=z;
    }
    require(f.eof()&&terms.size()==4964115&&U[1]&&U[2]&&p==67108825&&V.size()==30&&gaps.size()==7591,"input totals");
    cout<<"terms "<<terms.size()<<" last "<<p<<" gaps "<<gaps.size()<<" probes";
    for(int v:V) cout<<" "<<v;
    cout<<"\n";
}
bool good(int p,int z,int v,int s,int t){
    return v<s&&v<t&&s<p&&t<p&&s!=t&&s+t==p+v&&U[s]&&U[t]&&!U[p-s]&&!U[z-t];
}
void initial(string fn,string dest){
    ifstream f(fn); ofstream o(dest); string h;
    getline(f,h);
    require(h=="z\tp\ta\tb\tv\talternatives\tfirst_c\tfirst_both_missing_c","scan schema");
    o<<"id\tp\tz\ta\tv\tc\td\tmask\tupmask\n";
    int row=0, n0=0, n1=0, n2=0, changes=0, both_missing=0;
    long long R=0;
    for(size_t i=0;i<gaps.size();++i){
        auto [p,z,a,b]=gaps[i];
        for(int v:V){
            int Z,P,A,B,W,r,c,c2;
            require(bool(f>>Z>>P>>A>>B>>W>>r>>c>>c2),"short scan");
            ++row;
            require(Z==z&&P==p&&A==a&&B==b&&W==v&&r>=1,"scan alignment");
            R+=r;
            int first=0, second=0, checked=0;
            for(int u:terms){
                if(u<=v) continue;
                int w=p+v-u;
                if(u>=w) break;
                ++sparse;
                if(!U[w]) continue;
                ++checked;
                if(!first) first=u;
                if(!U[z-u]&&!U[z-w]){ second=u; break; }
            }
            require(c==first&&c2==second&&checked<=r&&(c2||r==checked),"first witness or count");
            if(!c2) ++both_missing;
            int d=p+v-c, shift=z-p-v;
            require(0<shift&&v<c&&c<d&&d<p&&U[c]&&U[d]&&z-d==c+shift&&z-c==d+shift,"alternative");
            int mask=int(good(p,z,v,c,d))+2*int(good(p,z,v,d,c));
            // bit 1 refers to c as shift source, not the subtracted variable d.
            int up=int(!U[c+shift])+2*int(!U[d+shift]);
            if(up==1||up==2) ++changes;
            if(row==48) require(p==38991&&z==39126&&v==57&&c==206&&d==38842&&shift==78&&up==1,"credit fixture");
            if(!mask) ++n0; else if(mask==3) ++n2; else ++n1;
            o<<i+1<<'\t'<<p<<'\t'<<z<<'\t'<<a<<'\t'<<v<<'\t'<<c<<'\t'<<d<<'\t'<<mask<<'\t'<<up<<'\n';
        }
    }
    string extra; require(!(f>>extra),"extra scan row");
    o.close(); require(o.good(),"first output");
    cout<<"rows "<<row<<" sum_R_from_file "<<R<<" sparse_checks "<<sparse<<" no_double_upward "<<both_missing
        <<" credit_rows "<<changes<<" first_mixed_0_1_2 "<<n0<<" "<<n1<<" "<<n2<<"\n";
    require(row==227730&&R==34268631163LL&&changes==2065&&both_missing==109,"Study 03 controls");
}
// For x use s=r; for y use t=r. For each distinct radius keep the first feasible v.
pair<int,string> candidates(int p,int z,bool left){
    int cut=max(1024,z-p),last=min(65536,p-1),above=0;
    ostringstream out;
    for(int r:terms){
        if(r>last) break;
        if(U[(left?p:z)-r]) continue;
        for(int v:V){
            if(v>=r) break;
            ++peeks;
            int w=p+v-r;
            if(w==r||!U[w]) continue;
            if(!good(p,z,v,left?r:w,left?w:r)) continue;
            if(out.tellp()!=streampos(0)) out<<',';
            out<<r<<':'<<v;
            if(r>cut) ++above;
            break;
        }
        if(above==64){ last=r; break; }
    }
    return {last,out.str()};
}
int main(int argc,char** argv){
    require(argc==4,"terms scan output_directory");
    string out=argv[3]; input(argv[1]); initial(argv[2],out+"/first.tsv");
    ofstream f(out+"/near.tsv");
    f<<"id\tx_through\ty_through\tx_choices\ty_choices\n";
    int empties=0;
    for(size_t j=0;j<gaps.size();++j){
        auto [p,z,a,b]=gaps[j];
        auto X=candidates(p,z,true), Y=candidates(p,z,false);
        empties+=X.second.empty()+Y.second.empty();
        f<<j+1<<'\t'<<X.first<<'\t'<<Y.first<<'\t'<<X.second<<'\t'<<Y.second<<'\n';
    }
    f.close(); require(f.good(),"near output");
    cout<<"near probe checks "<<peeks<<" empty side lists "<<empties<<"\n";
}
