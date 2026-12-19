// Fill the seats of 13 players joining a frame of 12. With one
// cross-set repeat, exactly one route misses one member of the 12,
// and another meets that same member twice. All others are perfect.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>
using namespace std;
using U = unsigned long long;
int pc(U m) { return __builtin_popcountll(m); }
int low(U m) { return __builtin_ctzll(m); }
int g[59];
U full[4];
int repeat;
vector<U> small;
// First choose the physical pairs, then in join() choose the trios.
// Each of the 12 must be in exactly one of each.
void roles(int i, int m, U p) {
    if (i == 8) {
        if (!m)
            small.push_back(p);
        return;
    }
    if (pc(m) > 2 * (8 - i))
        return;
    for (int j = 7 * i; j < 7 * (i + 1); j++)
        if (pc(g[j]) <= 2 && (g[j] & m) == g[j])
            roles(i + 1, m ^ g[j], p | (1ULL << j));
}
vector<U> pool[2];
void routes(int i, int seen, int r, U v) {
    if (r > repeat)
        return;
    if (i == 8) {
        int d = r + 12 - pc(seen);
        if (d <= repeat)
            pool[d].push_back(v);
        return;
    }
    for (int j = 7 * i; j < 7 * (i + 1); j++)
        routes(i + 1, seen | g[j], r + pc(seen & g[j]), v | (1ULL << j));
}
// Two compatible four-week paths see complementary sets of players.
// This short cut is for exact routes. The one-repeat run also needs
// routes that miss or meet one player twice, and uses routes() above.
vector<U> prefix[4096];
template <bool second> void half_routes(int i, int seen, U v) {
    if (i == (second ? 8 : 4)) {
        if constexpr (second) {
            for (U x : prefix[4095 ^ seen])
                pool[0].push_back(x | v);
        } else
            prefix[seen].push_back(v);
        return;
    }
    for (int j = 7 * i; j < 7 * (i + 1); j++)
        if (!(g[j] & seen))
            half_routes<second>(i + 1, seen | g[j], v | (1ULL << j));
}
long long cases;
vector<U> miss[12], twice[12];
U required, both;
// Entries 0..11 denote a missing opponent, 12..23 a repeated one.
vector<int> defect;
void classify() {
    defect.clear();
    for (U v : pool[1]) {
        int p = 0, z = 0;
        for (U t = v; t; t &= t - 1) {
            z |= p & g[low(t)];
            p |= g[low(t)];
        }
        defect.push_back(z ? 12 + low(z) : low(4095 ^ p));
    }
}
U used[13];
int id, lim;
long long passed;
// Bit 7*w+i denotes group i in week w. Masks a,b,c,d mark
// groups with at least one, two, three or four vacant places.
// For each such group, by[] indexes the perfect routes through it.
template <int N> struct Cover {
    using Set = array<U, N>;
    Set by[56];
    U route[64 * N];
    void search(int n, Set s, U a, U b, U c, U d, int penalty) {

        if (!a) {

            if (penalty > lim)
                return;
            passed++;
            printf("%d %d", id, penalty);
            for (U v : used)
                printf(" %llu", v);
            puts("");
            return;
        }
        int x = -1, best = 1000;
        for (U t = a; t; t &= t - 1) {
            int k = low(t);
            int v = 0;
            for (int j = 0; j < N; j++)
                v += pc(s[j] & by[k][j]);
            if (!v)
                return;
            if (v < best) {
                best = v;
                x = k;
            }
        }
        assert(x >= 0);
        for (int j = 0; j < N; j++) {
            for (U z = s[j] & by[x][j]; z; z &= z - 1) {
                s[j] ^= z & -z;
                U v = route[64 * j + low(z)];
                int w = penalty;
                for (int i = 0; i < n; i++) {
                    int r = pc(used[i] & v);
                    w += max(0, r - 1);
                }
                if (w > lim)
                    continue;
                // Permit a second copy of the selected route. Subsequent
                // siblings may not use it, since that case is covered here.
                Set next = s;
                next[j] |= z & -z;
                for (U y = v & ~b; y; y &= y - 1) {
                    auto &r = by[low(y)];
                    for (int k = 0; k < N; k++)
                        next[k] &= ~r[k];
                }
                used[n] = v;
                search(n + 1, next, a ^ (v & ~b), b ^ (v & b & ~c), c ^ (v & c & ~d), d & ~v, w);
            }
        }
    }
    Set init(const vector<U> &q) {
        Set s{};
        for (auto &v : by)
            v.fill(0);
        for (int i = 0; i < int(q.size()); i++) {
            U h = 1ULL << (i % 64);
            s[i / 64] |= h;
            route[i] = q[i];
            for (U t = q[i]; t; t &= t - 1)
                by[low(t)][i / 64] |= h;
        }
        return s;
    }
    // Reuse the route incidence table across all pair and trio choices.
    // Every remaining seat must belong to some admissible route.
    void exact(U a, U b, U c, U d, U pair, U trio) {
        Set s{};
        U covered = 0;
        for (int i = 0; i < int(pool[0].size()); i++) {
            U v = route[i];
            if (v & ~a || pc(v & pair) > 1 || pc(v & (pair | trio)) > 2 ||
                pc(v & trio & ~full[2]) > 1)
                continue;
            s[i / 64] |= 1ULL << (i % 64);
            covered |= v;
        }
        if (covered == a)
            search(0, s, a, b, c, d, 0);
    }
    void run(const vector<U> &q, U a, U b, U c, U d) {
        Set s = init(q);
        for (int k = 0; k < 12; k++)
            for (U x : miss[k]) {

                U a1 = a ^ (x & ~b), b1 = b ^ (x & b & ~c), c1 = c ^ (x & c & ~d), d1 = d & ~x;
                Set s1 = s;
                for (U t = x & ~b; t; t &= t - 1) {
                    auto &r = by[low(t)];
                    for (int l = 0; l < N; l++)
                        s1[l] &= ~r[l];
                }
                for (U y : twice[k]) {
                    if ((y & ~a1) || (required & ~(x | y)))
                        continue;
                    int weight = max(0, pc(x & y) - 1);
                    Set s2 = s1;
                    for (U t = y & ~b1; t; t &= t - 1) {
                        auto &r = by[low(t)];
                        for (int l = 0; l < N; l++)
                            s2[l] &= ~r[l];
                    }
                    used[0] = x;
                    used[1] = y;
                    search(2, s2, a1 ^ (y & ~b1), b1 ^ (y & b1 & ~c1), c1 ^ (y & c1 & ~d1), d1 & ~y,
                           weight);
                }
            }
    }
};
Cover<1> c1;
Cover<2> c2;
Cover<4> c4;
Cover<8> c8;
Cover<16> c16;
void solve(U pair, U trio) {
    U a = full[0] & ~(pair & ~full[2]) & ~(trio & ~full[1]);
    U b = full[1] & ~(pair & ~full[3]) & ~(trio & ~full[2]);
    U c = full[2] & ~pair & ~(trio & ~full[3]);
    U d = full[3] & ~(pair | trio);
    assert(pc(a) + pc(b) + pc(c) + pc(d) == 104);
    if (!repeat) {
        if (pool[0].size() <= 64)
            c1.exact(a, b, c, d, pair, trio);
        else if (pool[0].size() <= 128)
            c2.exact(a, b, c, d, pair, trio);
        else if (pool[0].size() <= 256)
            c4.exact(a, b, c, d, pair, trio);
        else if (pool[0].size() <= 512)
            c8.exact(a, b, c, d, pair, trio);
        else
            c16.exact(a, b, c, d, pair, trio);
        return;
    }
    vector<U> q;
    U covered = 0;
    // Each joining player may be in at most one pair, at most
    // two small groups, and at most one trio with two row players.
    for (U v : pool[0]) {
        if (v & ~a || pc(v & pair) > 1 || pc(v & (pair | trio)) > 2 || pc(v & trio & ~full[2]) > 1)
            continue;
        q.push_back(v);
        covered |= v;
    }
    // Two exceptional routes must cover all seats unseen by
    // any perfect route. In particular there cannot be three
    // uncovered seats in the same part.
    if (c & ~covered)
        return;
    required = a & ~covered;
    both = b & ~covered;
    if (pc(required) + pc(both) > 16)
        return;
    for (auto &v : miss)
        v.clear();
    for (auto &v : twice)
        v.clear();
    for (int i = 0; i < (int)pool[1].size(); i++) {
        U v = pool[1][i];
        if (both & ~v)
            continue;
        if (v & ~a || pc(v & pair) > 1 || pc(v & (pair | trio)) > 2 || pc(v & trio & ~full[2]) > 1)
            continue;
        int j = defect[i];
        (j < 12 ? miss[j] : twice[j - 12]).push_back(v);
    }
    assert(q.size() <= 1024);
    if (q.size() <= 64)
        c1.run(q, a, b, c, d);
    else if (q.size() <= 128)
        c2.run(q, a, b, c, d);
    else if (q.size() <= 256)
        c4.run(q, a, b, c, d);
    else if (q.size() <= 512)
        c8.run(q, a, b, c, d);
    else
        c16.run(q, a, b, c, d);
}

void join(int i, int m, U p) {
    if (i == 8) {
        if (m)
            return;
        for (U a : small)
            if (!(a & p)) {
                cases++;
                solve(a, p);
            }
        return;
    }
    if (pc(m) > 3 * (8 - i))
        return;
    for (int j = 7 * i; j < 7 * (i + 1); j++)
        if ((g[j] & m) == g[j])
            join(i + 1, m ^ g[j], p | (1ULL << j));
}
int main(int argc, char **argv) {
    assert(argc == 3 || argc == 4);
    bool stats = argc == 4 && !strcmp(argv[3], "stats");
    bool count = argc == 4 && !strcmp(argv[3], "count");
    assert(argc == 3 || stats || count);
    repeat = atoi(argv[1]);
    lim = 306 - atoi(argv[2]) - repeat;
    assert((repeat == 0 || repeat == 1) && lim >= 0 && lim <= 12);
    while (scanf("%d", g) == 1) {
        for (int i = 1; i < 59; i++) {
            if (scanf("%d", g + i) != 1)
                return 1;
        }
        fill(full, full + 4, 0);
        for (int i = 0; i < 56; i++) {
            for (int j = pc(g[i]); j < 4; j++)
                full[3 - j] |= 1ULL << i;
        }
        small.clear();
        for (auto &q : pool)
            q.clear();
        if (repeat) {
            routes(0, 0, 0, 0);
            classify();
        } else {
            for (auto &v : prefix)
                v.clear();
            half_routes<false>(0, 0, 0);
            half_routes<true>(4, 0, 0);
            assert(pool[0].size() <= 1024);
            if (pool[0].size() <= 64)
                c1.init(pool[0]);
            else if (pool[0].size() <= 128)
                c2.init(pool[0]);
            else if (pool[0].size() <= 256)
                c4.init(pool[0]);
            else if (pool[0].size() <= 512)
                c8.init(pool[0]);
            else
                c16.init(pool[0]);
        }
        if (count) {
            printf("%zu\n", pool[0].size());
            continue;
        }
        long long prev = cases, before = passed;
        roles(0, 4095, 0);
        join(0, 4095, 0);
        if (stats)
            fprintf(stderr, "%d %zu %lld %lld\n", id, pool[0].size(), cases - prev,
                    passed - before);

        id++;
    }
    if (!count)
        fprintf(stderr, "%d %lld %lld\n", id, cases, passed);
}
