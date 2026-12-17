// Separate E02 selection and direct recount of every qualifying pair.
#include <cstdint>
#include <vector>
#include <algorithm>
#include <iostream>
#include <fstream>
#include <stdexcept>
#include <string>
using namespace std;
void test(bool ok,const char* why){ if(!ok) throw runtime_error(why); }
int main(int argc,char** argv){
    test(argc==2,"pass terms.tsv");
    ifstream f(argv[1]);
    string head;
    getline(f,head);
    test(head=="x\ta\tb","header");
    vector<int> v;
    vector<unsigned char> seen(33554432,0);
    int x,a,b,n=0,old=0,nu=0,eq=0;
    cout<<"i\tx\ta\tb\n";
    while(f>>x>>a>>b){
        test(x>0 && x<=33554431 && (v.empty()||x>v.back()),"order");
        if(x<3) test(a==0 && b==0,"seeds");
        else test(0<a && a<b && b<x && x-a==b && seen[a] && seen[b],"parent");
        if(x<=16777215) ++old;
        else {
            ++nu;
            // Equivalent threshold b <= 3a. Check by counting the unordered
            // pairs from scratch with pointers approaching from opposite ends.
            if(b<=3*a){
                int left=0,right=int(v.size())-1;
                int count=0,s=0,t=0;
                while(left<right){
                    int y=v[left]+v[right];
                    if(y<x) ++left;
                    else if(y>x) --right;
                    else { s=v[left++]; t=v[right--]; ++count; }
                }
                test(count==1 && s==a && t==b,"direct recount");
                ++n;
                if(b==3*a) ++eq;
                cout<<v.size()+1<<'\t'<<x<<'\t'<<s<<'\t'<<t<<'\n';
            }
        }
        seen[x]=1; v.push_back(x);
    }
    test(f.eof() && old==1241890 && nu>0,"prefix or input");
    cout.flush(); test(cout.good(),"output");
    cerr<<"direct recount passed, old "<<old<<" new "<<nu<<" total "<<v.size()
        <<" qualifying "<<n<<" exact quarter ties "<<eq<<" last "<<v.back()<<'\n';
}
