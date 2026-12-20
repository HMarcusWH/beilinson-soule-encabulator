// Second enumeration. Add labelled columns to a multiset of rows.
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
        for (int j=1;j<64;j++)if(rows[j]){
          if (__builtin_popcount(j)%2) return;
          large|=__builtin_popcount(j)>2;
        }
        if(!large) return;
        for(int p=3;p<32;p++) {
          if(__builtin_popcount(p)!=3)continue;
          int hits=0;
          for (int j=1;j<64;j++)if ((p&j) && ((63-p)&j))hits+=rows[j];
          if (hits<=3)return;
        }
        for (int j = 1; j < 64; ++j) {
            for (int r = 0; r < rows[j]; ++r) std::cout << ' ' << j;
        }
        std::cout << '\n';
        return;
    }
    const int bit = 1 << i;
    vector<int> types;
    for (int j = 1; j < bit; ++j) if (rows[j]) types.push_back(j);
    Degree room{};
    for (int j = 0; j < i; ++j)
        room[j] = 3;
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
        int lower = 0;
        if (i == 5) {
            lower = __builtin_popcount(t)%2 ? rows[t] : 0;
            limit = std::min(limit, lower);
        }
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

int main() {
    Degree d{};
    d.fill(5);
    Counts rows{};
    extend(d, rows, 0);
}
