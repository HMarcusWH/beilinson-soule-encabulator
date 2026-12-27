// Enumerate the projected lattices in FOUR-PATTERNS.md, modulo S4.
// Built in a temporary directory by four_patterns.py --full.
#include <algorithm>
#include <array>
#include <cstdio>
#include <set>
#include <vector>

using Vector = std::array<int,4>;
using Pattern = std::vector<Vector>;

// Quotient by the diagonal, with fourth coordinate zero. Choose one sign.
static Vector normal(Vector x) {
    const int t = x[3];
    for (int &v : x) v -= t;
    if (x < Vector{}) for (int &v : x) v = -v;
    return x;
}

static bool first(const Pattern& pattern) {
    Vector p = {0, 1, 2, 3};
    do {
        Pattern other;
        for (auto v : pattern) {
            other.push_back(normal({v[p[0]],v[p[1]],v[p[2]],v[p[3]]}));
        }
        std::sort(other.begin(), other.end());
        if (other < pattern) return false;
    } while (std::next_permutation(p.begin(), p.end()));
    return true;
}

int main() {
    Pattern vectors;
    std::vector<bool> forbidden;
    for (int x = 0; x <= 4; ++x)
    for (int y = -4; y <= 4; ++y)
    for (int z = -4; z <= 4; ++z) {
        Vector v = {x,y,z,0}, sorted = v;
        std::sort(sorted.begin(), sorted.end());
        if (v <= Vector{} || sorted[3]-sorted[0] > 4) continue;
        vectors.push_back(v);
        forbidden.push_back(sorted[3]+sorted[2]-sorted[0]-sorted[1] <= 2);
    }
    // HNF columns (a,0,0), (b,c,0), (d,e,f).
    std::set<Pattern> distinct;
    int total = 0, accepted = 0;
    for (int a = 1; a <= 160; ++a)
    for (int c = 1; a*c <= 160; ++c)
    for (int f = 1; a*c*f <= 160; ++f)
    for (int b = 0; b < a; ++b)
    for (int d = 0; d < a; ++d)
    for (int e = 0; e < c; ++e) {
        ++total;
        Pattern q;
        bool keep = true;
        for (std::size_t j = 0; j < vectors.size(); ++j) {
            auto v = vectors[j];
            if (v[2] % f) continue;
            const int z = v[2]/f;
            if ((v[1]-e*z) % c) continue;
            const int y = (v[1]-e*z)/c;
            if ((v[0]-z*d-b*y) % a) continue;
            if (forbidden[j]) { keep = false; break; }
            q.push_back(v);
        }
        if (keep) {
            ++accepted;
            distinct.insert(q);
        }
    }
    std::printf("%d %d %zu\n", total, accepted, distinct.size());
    for (const auto& pattern : distinct) {
        if (!first(pattern)) continue;
        std::printf("%zu", pattern.size());
        for (auto v : pattern) std::printf(" %d %d %d", v[0], v[1], v[2]);
        std::puts("");
    }
}
