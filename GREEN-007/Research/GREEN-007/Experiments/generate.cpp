// E01. Enumerate U(1,2) by testing distinct complements in reflected bitsets.
#include <bit>
#include <chrono>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>
using Word = std::uint64_t;
using namespace std;

static inline void mark(vector<Word>& a,int i) { a[i/64] |= Word(1)<<(i%64); }

// Answers: -1 denotes two or more representations, 0 none, a>0 sole smaller summand.
template<bool aligned>
static inline int unique_small(const Word* f,const Word* r,int shift,int x){
    // For 0 <= t < ceil(x/2), f[t] AND r[shift+t] tests t and x-t.
    // These are bit offsets from the supplied pointers. Bit zero of f is unset.
    const int bits=(x+1)/2, words=bits/64;
    auto match=[&](int i) -> Word {
        if constexpr(aligned) return f[i]&r[i];
        else return f[i]&((r[i]>>shift)|(r[i+1]<<(64-shift)));
    };
    int found=0;
    auto absorb=[&](Word w,int i)->bool{
        if(!w) return true;
        if(found || (w&(w-1))) return false;
        found=64*i+countr_zero(w);
        return true;
    };
    int i=0;
    for(;i+32<=words;i+=32){
        Word any=0;
        for(int j=0;j<32;++j) any|=match(i+j);
        if(any) for(int j=0;j<32;++j) if(!absorb(match(i+j),i+j)) return -1;
    }
    for(;i<words;++i) if(!absorb(match(i),i)) return -1;
    if(bits%64 && !absorb(match(i)&((Word(1)<<(bits%64))-1),i)) return -1;
    return found;
}

int main(int argc,char** argv){
    if(argc!=2) throw runtime_error("Usage: generate inclusive_limit");
    const int limit=stoi(argv[1]);
    if(limit<3 || limit>=(1<<26)) throw runtime_error("unsupported range");
    const auto t0=chrono::steady_clock::now();
    const int M=((limit+63)/64)*64;
    vector<Word> f(M/64+2),r(f.size());
    ios::sync_with_stdio(false);
    cout<<"x\ta\tb\n";
    for(int x:{1,2}){ mark(f,x); mark(r,M-x); cout<<x<<"\t0\t0\n"; }
    int count=2,none=0,multiple=0,last=2;
    for(int x=3;x<=limit;++x){
        const int offset=M-x, s=offset%64;
        const Word* ptr=r.data()+offset/64;
        const int a=s?unique_small<false>(f.data(),ptr,s,x):unique_small<true>(f.data(),ptr,s,x);
        if(a>0){
            if(2*a>=x) throw runtime_error("diagonal or reversed pair");
            cout<<x<<'\t'<<a<<'\t'<<x-a<<'\n';
            mark(f,x); mark(r,M-x); ++count; last=x;
        }else if(!a) ++none;
        else ++multiple;
        if(has_single_bit(unsigned(x+1)) || x==limit){
            cerr<<"through "<<x<<" members "<<count<<" last "<<last<<" none "<<none
                <<" multiple "<<multiple<<" seconds "<<chrono::duration<double>(chrono::steady_clock::now()-t0).count()<<'\n';
        }
    }
    cout.flush();
    if(!cout.good() || count+none+multiple!=limit) throw runtime_error("output or counts");
}
