// Second enumeration. Add labelled columns to a multiset of rows.
// Within a row type only the number receiving the new column matters.
#include <algorithm>
#include <array>
#include <iostream>
#include <vector>

using Counts = std::array<int, 64>;
using Degree = std::array<int, 6>;
using std::vector;
long long total=0,large=0,field=0;
void accept(const Degree& d,const Counts& rows){
    ++total;
    int L[15],size=0;
    for(int j=1;j<64;j++)for(int k=0;k<rows[j];k++)L[size++]=j;
    for(int p=3;p<32;p++){
        if(__builtin_popcount(p)!=3)continue;
        int n=0;
        for(int i=0;i<size;i++)n+=((p&L[i])&&((63-p)&L[i]));
        if(n<=3)return;
    }
    ++large;
    // Start with a short word, close under two different row matches.
    for(int a=0;a<6;a++)if(d[a]==3){
        int M=1<<a;
        for(int iter=0;iter<2;iter++)for(int i=0;i<6;i++)if(!(M>>i&1)){
            int c=0;
            for(int j=0;j<size;j++)if((L[j]&M)&&(L[j]>>i&1))c++;
            if(c>=2)M|=1<<i;
            if(__builtin_popcount(M)>=3)return;
        }
    }
    ++field;
    for(int i=0;i<size;i++)std::cout<<' '<<L[i];
    std::cout<<'\n';
}

void extend(const Degree &d, Counts &rows, int i) {
    if (i == 6) {
        accept(d,rows);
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

int main(int argc, char **argv){
    if(argc!=2) return 1;
    int s=argv[1][0]-'0';
    if(s<2||s>6) return 1;
    Degree d{};
    for(int i=0;i<6;i++)d[i]=i<6-s?5:3;
    Counts rows{};
    extend(d,rows,0);
    std::cerr<<s<<" "<<total<<" "<<large<<" "<<field<<std::endl;
}
