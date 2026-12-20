// Second enumeration. Add labelled columns to a multiset of rows.
// Within a row type only the number receiving the new column matters.
#include <algorithm>
#include <array>
#include <iostream>
#include <vector>

using Counts = std::array<int, 32>;
using Degree = std::array<int, 5>;
using std::vector;

void extend(const Degree &d, Counts &rows, int i) {
    if (i == 5) {
        for (auto v : d) std::cout << v;
        for (int j = 1; j < 32; ++j) {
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
        room[j] = std::min(std::max(d[j], d[i]) - 2, d[i] == 5 && d[j] == 5 ? 3 : 2);
    auto select = [&](const auto &self, int pos, int left) -> void {
        if (pos == int(types.size())) {
            if (i == 4 && left) return;
            rows[bit] = left;
            extend(d, rows, i+1);
            rows[bit] = 0;
            return;
        }
        const int t = types[pos];
        int limit = std::min(left, rows[t]);
        for (int j = 0; j < i; ++j) if (t & (1 << j)) limit = std::min(limit, room[j]);
        const int lower = (i == 4 && !(t & (t-1))) ? rows[t] : 0;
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
    for (int a : {1, 0}) for (int b = 0; b <= 5-a; ++b) {
        Degree d{};
        for (int i = 0; i < 5; ++i) d[i] = i < a ? 4 : i < a+b ? 3 : 5;
        Counts rows{};
        extend(d, rows, 0);
    }
}
