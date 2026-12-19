// Five ordinary weeks cycled by an order-five player permutation.
// Test the four unrestricted weeks for enough full quartets.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>
using namespace std;
using L = uint64_t;
struct Q {
    unsigned m;
    L edges;
};
vector<Q> through[25];
int n;
L edge[25][25];
int axes;
int rot(int x, int s) {
    if (x >= axes)
        return x;
    return x / 5 * 5 + (x + s) % 5;
}
int p[5];
long long ct[6];

int bit(int x) { return 1 << x; }
int lb(int x) { return __builtin_ctz(x); }
struct Search {
    int n[25]{}, list[25][220], need[25], a[25]{};
    // Cover a player's outstanding high nights by disjoint triples of
    // neighbours. Each unfilled high seat costs one unit of the budget.
    int deficit(int x, int d, int left, int start = 0) {
        if (!d)
            return 0;
        int h = d;
        for (int i = start; i < n[x]; i++) {
            int m = list[x][i];
            if (m & ~left)
                continue;
            h = min(h, deficit(x, d - 1, left ^ m, i + 1));
            if (!h)
                break;
        }
        return h;
    }
    // Pick an unprocessed player and enumerate the remaining full
    // quartets through them. Processed players never enter a later group.
    bool cover(int av, int budget) {
        if (budget < 0)
            return false;
        if (!av)
            return budget == 0;
        int blocked = 0, f = 1000000, p = -1;
        for (int t = av; t; t &= t - 1) {
            int x = lb(t);
            int z = 0;
            for (int i = 0; i < n[x]; i++) {
                int m = list[x][i];
                if ((m & av & a[x]) != m)
                    continue;
                int y = lb(m);
                m &= m - 1;
                if ((m & a[y]) == m && (a[lb(m)] & (m & (m - 1))))
                    z++;
            }
            if (z < need[x])
                blocked += need[x] - z;
            if (blocked > budget)
                return false;
            z = z * 10 / need[x];
            if (z < f)
                f = z, p = x;
        }
        return fill(p, av, budget, 0);
    }
    bool fill(int p, int av, int budget, int start) {
        if (need[p] <= budget && cover(av ^ bit(p), budget - need[p]))
            return true;
        for (int i = start; i < n[p]; i++) {
            int m = list[p][i];
            if ((m & av & a[p]) != m)
                continue;
            int y = lb(m), z = lb(m & (m - 1)), w = 31 - __builtin_clz(m);
            if (!(bit(z) & a[y]) || !(bit(w) & a[y] & a[z]))
                continue;
            m |= bit(p);
            int b = av;
            for (int x : {p, y, z, w}) {
                a[x] ^= m ^ bit(x);
                if (!--need[x])
                    b ^= bit(x);
            }
            if (!need[p] ? cover(b, budget) : fill(p, b, budget, i + 1))
                return true;
            for (int x : {p, y, z, w}) {
                a[x] ^= m ^ bit(x);
                need[x]++;
            }
        }
        return false;
    }
    int run() {
        int missing = 0;
        for (int i = 0; i < 25; i++) {
            for (int x = a[i]; x; x &= x - 1)
                for (int y = x & a[lb(x)]; y; y &= y - 1)
                    for (int z = y & a[lb(y)] & a[lb(x)]; z; z &= z - 1)
                        list[i][n[i]++] = bit(lb(x)) | bit(lb(y)) | bit(lb(z));
            missing += deficit(i, need[i], a[i]);
            if (missing > 3)
                return 0;
        }
        return cover(bit(25) - 1, 3) ? 2 : 1;
    }
};

int mode, tri, local, packed;
void test() {
    Search s;
    for (int i = 0; i < 25; i++)
        s.a[i] = (bit(25) - 1) ^ bit(i), s.need[i] = 2;
    // Begin with five high nights per player, refund the pair and trio.
    for (int m : {33, tri, p[0], p[1], p[2], p[3], p[4]}) {
        for (int k = 0; k < 5; k++)
            for (int z = m; z; z &= z - 1) {
                int x = rot(lb(z), k);
                if (m == 33 || m == tri)
                    s.need[x]++;
                for (int t = m; t; t &= t - 1)
                    if (lb(t) != lb(z)) {
                        int y = rot(lb(t), k);
                        assert(s.a[x] & bit(y));
                        s.a[x] ^= bit(y);
                    }
            }
    }
    int result = s.run();
    local += result > 0;
    if (result == 2) {
        packed++;
        cout << "survivor " << 33 << " " << tri;
        for (int x : p)
            cout << " " << x;
        cout << endl;
    }
}
void dfs(int d, unsigned left, L used) {
    ct[d]++;
    if (!left) {
        test();
        return;
    }
    // Fixed players, if any, may be named in order of first use.
    for (auto q : through[__builtin_ctz(left)])
        if ((axes == 25 || (q.m & (1 << (20 + d)))) && (q.m & left) == q.m &&
            !(used & q.edges)) {
            p[d] = q.m;
            dfs(d + 1, left ^ q.m, used | q.edges);
        }
}
void run(int overlap, int fixed) {
    mode = overlap;
    axes = 25 - fixed;
    n = packed = local = 0;
    fill(ct, ct + 6, 0);
    for (auto &v : through)
        v.clear();
    for (auto &row : edge)
        fill(row, row + 25, 0);
    // Each nonfixed unordered pair orbit has one bit. Fixed-fixed
    // pairs have no bit and cannot occur in a developing block.
    for (int i = 0; i < 25; i++)
        for (int j = i + 1; j < 25; j++)
            if (i < axes && !edge[i][j]) {
                L e = 1ULL << n++;
                for (int s = 0; s < 5; s++)
                    edge[rot(i, s)][rot(j, s)] = edge[rot(j, s)][rot(i, s)] = e;
            }
    assert(n <= 64);
    // Pair 0,5 and trio 10,b,t. The first shared row has relative
    // offset one. On a second shared row the same offset repeats a pair.
    int t = mode ? 1 : 20;
    for (int a = 0; a < 25; a++)
        for (int b = a + 1; b < 25; b++)
            for (int c = b + 1; c < 25; c++)
                for (int d = c + 1; d < 25; d++) {
                    unsigned m = 1 << a | 1 << b | 1 << c | 1 << d;
                    L es = edge[a][b] | edge[a][c] | edge[a][d] | edge[b][c] | edge[b][d] |
                           edge[c][d];
                    if (__builtin_popcountll(es) == 6 && (axes == 25 || d >= axes))
                        through[a].push_back({m, es});
                }
    for (int b = mode == 2 ? 7 : 15; b <= (mode == 2 ? 9 : 15); ++b) {
        tri = 1 << 10 | 1 << b | 1 << t;
        dfs(0, ((1 << 25) - 1) ^ 33 ^ tri, edge[0][5] | edge[10][b] | edge[10][t] | edge[b][t]);
    }

    cout << "fixed " << fixed << " overlap " << overlap << " starts " << ct[5] << " local "
         << local << " packed " << packed << endl;
    if (packed)
        exit(1);
}
int main() {
    for (int fixed : {0, 5})
        for (int overlap = fixed ? 1 : 0; overlap <= 2; ++overlap)
            run(overlap, fixed);
}
