// One short word. Add labelled columns to a multiset of rows.
// Within a row type only the number receiving the new column matters.
#include <algorithm>
#include <array>
#include <iostream>
#include <vector>

using Counts = std::array<int, 64>;
using Degree = std::array<int, 6>;
using std::vector;


void extend(const Degree &d, Counts &rows, int i) {
    if (i == 6) {
        bool large=false;
        int L[15],size=0;
        for(int j=1;j<64;j++)if(rows[j]){
          large |= __builtin_popcount(j)>2;
          for(int k=0;k<rows[j];k++)L[size++]=j;
        }
        if(!large)return;
        for(int p=3;p<32;p++){
          if(__builtin_popcount(p)!=3)continue;
          int hits=0;
          for(int i=0;i<size;i++)if((p&L[i])&&((63-p)&L[i]))hits++;
          if(hits<=3)return;
        }
        // A nonempty proper subset of the three positions has odd size only if it is a singleton.
        // Four odd ordinary columns are handled in odd.py.
        for(int p=7;p<=31;p++){
          if(__builtin_popcount(p)!=3 && p!=31)continue;
          int u=0;
          for(int i=0;i<size;i++)if(__builtin_popcount(p&L[i])%2){
            if(!(L[i]&32)){u=-1;break;}
            u++;
          }
          if(u==1||u==3){
            for(int i=0;i<size;i++)std::cout<<' '<<L[i];
            std::cout<<'\n';break;
          }
        }
        return;
    }
    const int bit = 1 << i;
    vector<int> types;
    for (int j = 1; j < bit; ++j) if (rows[j]) types.push_back(j);
    Degree room{};
    for (int j = 0; j < i; ++j)
        room[j] = std::min(std::max(d[j], d[i]) - 2, d[i] == 5 && d[j] == 5 ? 3 : 2);
    auto select = [&](const auto &self, int pos, int left) -> void {
        if (pos == int(types.size())) {
            if (i == 5 && left) return;
            rows[bit] = left;
            extend(d, rows, i+1);
            rows[bit] = 0;
            return;
        }
        const int t = types[pos];
        int limit = std::min(left, rows[t]);
        for (int j = 0; j < i; ++j) if (t & (1 << j)) limit = std::min(limit, room[j]);
        const int lower = (i == 5 && !(t & (t-1))) ? rows[t] : 0;
        for (int count = lower; count <= limit; ++count) {
            rows[t] -= count;
            rows[t | bit] = count;
            for (int j = 0; j < i; ++j) if (t & (1 << j)) room[j] -= count;
            self(self, pos+1, left-count);
            for (int j = 0; j < i; ++j) if (t & (1 << j)) room[j] += count;
            rows[t | bit] = 0;
            rows[t] += count;
        }
    };
    select(select, 0, d[i]);
}

int main(){
    Degree d{5,5,5,5,5,3};
    Counts rows{};
    extend(d,rows,0);
}
