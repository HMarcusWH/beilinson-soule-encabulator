// Full signed six-column circuits, modulo independent row and column signs.
#include <algorithm>
#include <array>
#include <iostream>
#include <vector>
#include <numeric>
using namespace std;
using Row=array<long long,6>;
using Matrix=vector<Row>;
struct State {
    array<Row,6> b{};
    static void normalize(Row &x) {
        long long d=0;
        for(auto a:x)d=gcd(d,a);
        if(d>1)for(auto &a:x)a/=d;
    }
    static void pivot(Row &x,const Row &y,int i){
        auto a=x[i],c=y[i];
        for(int j=0;j<6;j++) x[j]=c*x[j]-a*y[j];
        normalize(x);
    }
    void reduce(Row &x) const {
        for(int i=0;i<6;i++)if(x[i]&&b[i][i])pivot(x,b[i],i);
    }
    static bool mixed(const Row &r){
        auto t=minmax_element(r.begin(),r.end());
        return *t.first<0 && *t.second>0;
    }
    bool impose(Row x) {
        reduce(x);
        if(x==Row{})return true;
        if(!mixed(x))return false;
        int i=0;
        while(!x[i])++i;
        for(auto &r:b)if(r[i]){
            pivot(r,x,i);
            if(!mixed(r))return false;
        }
        b[i]=x;
        return true;
    }
};
int serial;
Matrix M;
array<int,6> light;
void visit(const vector<Matrix> &opts, int k, State state){
    if(k==int(opts.size())){
        int free=0;
        for(int j=0;j<6;j++) if(!state.b[j][j])++free;
        if(free!=1)return;
        for(int p=3;p<32;p++){
            int size=__builtin_popcount(p);
            if(size!=2&&size!=3&&size!=4)continue;
            int n=0;
            for(auto r:M){
                for(int j=0;j<6;j++)if(!(p>>j&1))r[j]=0;
                state.reduce(r);
                n+=r!=Row{};
            }
            if(n<=3)return;
        }
        cout<<serial;
        for(auto a:light) cout<<" "<<a;
        for(auto r:M)for(auto a:r)cout<<" "<<a;
        cout<<"\n";
        return;
    }
    for(auto r:opts[k]){
        auto next=state;
        if(next.impose(r)){
          M.push_back(r);
          visit(opts,k+1,next);
          M.pop_back();
        }
    }
}
void weights(const vector<int>&L,int j){
    if(j==6){
        vector<Matrix> opts;
        for(int i=0;i<int(L.size());i++){
            int v=L[i];
            Matrix c;
            int low=v&(-v);
            for(int t=v;t>0;t=(t-1)&v)if(t&low){
                Row r{};
                for(int u=0;u<6;u++)if(v>>u&1)
                    r[u]=((t>>u&1)?1:-1)*((light[u]==-1||light[u]==i)?1:2);
                c.push_back(r);
            }
            opts.push_back(c);
        }
        visit(opts,0,State{});
        return;
    }
    light[j]=-1;
    weights(L,j+1);
    for(int i=0;i<int(L.size());i++)if(L[i]>>j&1){
        light[j]=i;
        weights(L,j+1);
    }
}
int main(){
    int s,m;
    while(cin>>serial>>s>>m){
        vector<int>L(m);
        for(int &v:L)cin>>v;
        light.fill(-1);
        weights(L,6-s);
    }
}
