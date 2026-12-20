// Integral lattice search on the degree-two pencils. Compile with -ftrapv.
#include <array>
#include <algorithm>
#include <vector>
#include <set>
#include <iostream>
using namespace std;
#ifndef ACTIVE
#define ACTIVE 7
#endif
static_assert(ACTIVE==6 || ACTIVE==7);
constexpr int D=20-ACTIVE;
using R=array<long long,D>;
using H=array<R,D>;
using Face=array<R,3>;
R unit(int i){
    R x{};
    if(i>=0)x[i]=1;
    return x;
}
R operator-(R x,const R& y){
    for(int j=0;j<D;j++)x[j]-=y[j];
    return x;
}
R operator+(R x,const R& y){
    for(int j=0;j<D;j++)x[j]+=y[j];
    return x;
}
R X(int i){return unit(i?i+5:-1);}
void minus_times(R &x,const R& r,long long d,int start){
    for(int j=start;j<D;j++)x[j]-=d*r[j];
}
void insert_row(H& h,R z){
    for(int i=0;i<D;i++)if(z[i]){
        if(h[i][i]){
            auto d=z[i]/h[i][i];
            if(d)minus_times(z,h[i],d,i);
        }
        while(z[i]){
            if(z[i]<0)for(int j=i;j<D;j++)z[j]=-z[j];
            if(h[i][i])minus_times(h[i],z,h[i][i]/z[i],i);
            swap(h[i],z);
        }
    }
    for(int i=1;i<D;i++)if(h[i][i]){
        for(int p=0;p<i;p++)if(h[p][i]<0||h[p][i]>=h[i][i]){
            auto d=h[p][i]/h[i][i]-(h[p][i]%h[i][i]<0);
            minus_times(h[p],h[i],d,i);
        }
    }
}
bool zero(const H&h,R x){
    for(int i=0;i<D;i++)if(x[i]){
        if(!h[i][i]||x[i]%h[i][i])return false;
        minus_times(x,h[i],x[i]/h[i][i],i);
    }
    return true;
}
vector<R> neq;
bool valid(const H&h){
    for(const R& z:neq)if(zero(h,z))return false;
    return true;
}
array<vector<int>,6> labels;
Face face(int a,int x){
    vector<int> v;
    for(int j:labels[a])if(j!=x)v.push_back(j);
    Face P;
    for(int i=0;i<3;i++)P[i]=unit(a)-X(v[0])-X(v[i+1]);
    return P;
}
template<class F> void align(const H& h,R t,const Face &P,const Face &Q,int size,F next){
    array<int,3> p{0,1,2};
    do{
        for(int m=0;m<(1<<size);m++){
            H b=h;
            for(int i=0;i<size;i++){
                auto r=P[p[i]];
                auto e=(m>>i&1)? t-r:r;
                insert_row(b,e-Q[i]);
            }
            if(valid(b))next(b,p);
        }
    }while(next_permutation(p.begin(),p.end()));
}
set<H> advance_field(const set<H>& old,const vector<int>& U,int x){
    set<H> result;
    auto A=face(U[0],x),B=face(U[1],x);
    R t=X(x);
    if(U.size()==2){
        for(const auto&h:old)align(h,t,A,B,3,[&](auto &b,auto){result.insert(b);});
        return result;
    }
    auto C=face(U[2],x),E=face(U[3],x);
    for(const H&h:old){
        for(int j=0;j<3;j++){
            Face Q={A[(j+1)%3],A[(j+2)%3],A[j]};
            align(h,t,B,Q,2,[&](const H&b,auto p){
                R z=B[p[2]];
                if(zero(b,z-A[j])||zero(b,z+A[j]-t))return;
                for(int i=0;i<2;i++){
                    Face c={z,A[j],Q[i]},e={z,A[j],Q[1-i]};
                    align(b,t,C,c,3,[&](const H&h2,auto){
                        align(h2,t,E,e,3,[&](const H&h3,auto){result.insert(h3);});
                    });
                }
            });
        }
    }
    return result;
}
int main(){
    int id,n;
    while(cin>>id>>n){
        if(n<ACTIVE || n>D-5)return 1;
        vector<int>L(n);
        for(auto&y:L)cin>>y;
        for(auto&r:labels)r.clear();
        neq.clear();
        for(int i=0;i<n;i++){
            // Inactive pairs are separate labels even when their fields coincide.
            for(int j=0;j<i;j++)if(j<ACTIVE || (L[i]&L[j]))neq.push_back(X(i)-X(j));
            for(int j=0;j<6;j++)if(L[i]>>j&1)labels[j].push_back(i);
        }
        H h{};
        for(int j=0;j<6;j++){
            if(labels[j].size()!=5)return 1;
            R z=unit(j)+unit(j);
            for(auto x:labels[j])z=z-X(x);
            insert_row(h,z);
            for(int i=0;i<j;i++)if(labels[j]==labels[i])neq.push_back(unit(i)-unit(j));
        }
        set<H> states{h};
        for(int i=0;i<n;i++){
            vector<int> U;
            for(int j=0;j<6;j++)if(L[i]>>j&1)U.push_back(j);
            if(U.size()==6)continue;
            states=advance_field(states,U,i);
            cout<<id<<" "<<i<<" "<<states.size()<<endl;
            if(states.empty())break;
        }
        for(const H&b:states){cout<<"H "<<id;for(auto&r:b)for(auto x:r)cout<<" "<<x;cout<<endl;}
    }
}
