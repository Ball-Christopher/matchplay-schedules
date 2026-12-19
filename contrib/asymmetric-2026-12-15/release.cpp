// For one trial, keep every feasible subset of its full groups down
// to the requested size. Released groups cannot be reintroduced, since
// the same final set is covered at a lower release count.
#include <algorithm>

#include <bitset>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <ctime>
#include <iostream>
using namespace std;
constexpr int ALL = (1 << 25) - 1;
using U = uint64_t;
int bit(int i) { return 1 << i; }
int low(int m) { return __builtin_ctz(m); }
int count(int m) { return __builtin_popcount(m); }
int initialCount;
int high[25], adj[25], base[43], held[43], chosen[43], nheld;
U prior[25][25], conflicts[43];
long long tests[11], packs[11], dias[11], passes[11];
bool triangles(int m, int k) {
    if (!k)
        return true;
    for (int a = m; a; a &= a - 1) {
        if (count(a) < 3 * k)
            return false;
        int x = low(a);
        for (int b = a & adj[x]; b; b &= b - 1)
            for (int c = b & adj[low(b)]; c; c &= c - 1)
                if (triangles(a ^ (bit(x) | bit(low(b)) | bit(low(c))), k - 1))
                    return true;
    }
    return false;
}
// Test for a diamond and six disjoint triangles separately. Save the
// entire packing for checking whether any assignment of weeks is possible.
void record() {
    int r = initialCount - nheld;
    packs[r]++;
    int h = 0;
    for (int i = 0; i < 25; i++)
        if (high[i])
            h |= bit(i);
    bool can = false;
    for (int i = h; i; i &= i - 1)
        for (int j = i & adj[low(i)]; j; j &= j - 1)
            if (count(adj[low(i)] & adj[low(j)]) >= 2)
                can = true;
    if (!can)
        return;
    dias[r]++;
    if (!triangles(ALL, 6))
        return;
    passes[r]++;
    cout << r;
    for (int j = 0; j < nheld; j++)
        cout << " " << held[j];
    for (int j = 0; j < 43 - nheld; j++)
        cout << " " << chosen[j];
    cout << "\n";
}
void change(int m, int v) {
    for (int j = m; j; j &= j - 1) {
        int x = low(j);
        adj[x] ^= m ^ bit(x);
        high[x] += v;
    }
}

// Most cases fit in 128 bits. Each bit represents
// one clique. At a pivot choose the first clique still to be used, or
// leave all the pivot's remaining high seats for the two partial groups.
using Set = __uint128_t;

int masks[512];
int cardinal(Set s) {
    return __builtin_popcountll((uint64_t)s) + __builtin_popcountll((uint64_t)(s >> 64));
}
int firstbit(Set s) {
    return (uint64_t)s ? __builtin_ctzll((uint64_t)s) : 64 + __builtin_ctzll((uint64_t)(s >> 64));
}
int gap[25];
int cardinal(const bitset<512> &s) { return s.count(); }
int firstbit(const bitset<512> &s) {
    for (int i = 0; i < 512; ++i)
        if (s[i])
            return i;
    abort();
}
template <class Set, int width> struct Solver {
    Set through[25], clash[width];
    void pack(int n, Set active, int budget) {
        if (!n) {
            // Restore partial high seats for the diamond check.
            for (int x = 0; x < 25; x++)
                high[x] += gap[x];
            record();
            for (int x = 0; x < 25; x++)
                high[x] -= gap[x];
            return;
        }
        if (cardinal(active) < n)
            return;
        int y = -1, best = 999;
        for (int x = 0; x < 25; x++)
            if (high[x]) {
                int diff = cardinal(through[x] & active) - high[x];
                if (diff < best)
                    best = diff, y = x;
            }
        assert(y >= 0);
        if (high[y] <= budget) {
            gap[y] = high[y];
            high[y] = 0;
            pack(n, active & ~through[y], budget - gap[y]);
            high[y] = gap[y];
            gap[y] = 0;
        }
        for (Set z = through[y] & active; z != Set(0);) {
            int i = firstbit(z), m = masks[i];
            active ^= Set(1) << i;
            z ^= Set(1) << i;
            Set next = active & ~clash[i];
            chosen[n - 1] = m;
            change(m, -1);
            for (int a = m; a; a &= a - 1)
                if (!high[low(a)])
                    next &= ~through[low(a)];
            pack(n - 1, next, budget);
            change(m, 1);
        }
    }

    void solve(int num, int n) {
        fill(through, through + 25, Set(0));
        for (int i = 0; i < num; i++)
            for (int j = masks[i]; j; j &= j - 1)
                through[low(j)] |= Set(1) << i;
        for (int i = 0; i < num; i++) {
            Set a = 0, b = 0;
            for (int j = masks[i]; j; j &= j - 1) {
                Set h = through[low(j)];
                b |= h & a;
                a |= h;
            }
            clash[i] = b;
        }
        pack(n, ~Set(0) >> (width - num), 3);
    }
};
Solver<Set, 128> small;
Solver<bitset<512>, 512> large;
// Enumerate candidate cliques with all vertices in increasing order.
// Opposite edges in a common original group identify a reinstatement.
// A clique clashes with every other sharing at least two of its members.
void check(int dropped) {
    assert(nheld == initialCount - dropped);
    tests[dropped]++;
    int n = 43 - nheld;
    int live = 0;
    for (int i = 0; i < 25; i++)
        if (high[i])
            live |= bit(i);
    int num = 0;
    int around[25] = {};
    for (int a = live; a; a &= a - 1) {
        int x = low(a);
        for (int b = a & adj[x]; b; b &= b - 1) {
            int y = low(b);
            for (int c = b & adj[y]; c; c &= c - 1) {
                int z = low(c);
                for (int d = c & adj[z]; d; d &= d - 1) {
                    int w = low(d);
                    if (prior[x][y] & prior[z][w])
                        continue;
                    assert(num < 512);
                    masks[num++] = bit(x) | bit(y) | bit(z) | bit(w);
                    around[x]++;
                    around[y]++;
                    around[z]++;
                    around[w]++;
                }
            }
        }
    }
    if (n == 0) {
        record();
        return;
    }
    if (num < n)
        return;
    int shortfall = 0;
    for (int i = 0; i < 25; i++)
        shortfall += max(0, high[i] - around[i]);
    if (shortfall <= 3) {
        if (num <= 128)
            small.solve(num, n);
        else
            large.solve(num, n);
    }
}
int limit, part = 0, parts = 1;
long long prefix = 0;
// Each conflicting pair of foursomes forces at least one release.
// Keep the first if possible, banning every later neighbour, or drop it.
void release(int j, int n, U banned) {
    if (n + __builtin_popcountll(banned) > limit)
        return;
    if (j == 16 && prefix++ % parts != part)
        return;
    if (j == initialCount) {
        check(n);
        return;
    }
    if (!(banned & (U(1) << j))) {
        held[nheld++] = base[j];
        change(base[j], -1);
        release(j + 1, n, banned | conflicts[j]);
        change(base[j], 1);
        --nheld;
    }
    if (n < limit)
        release(j + 1, n + 1, banned & ~(U(1) << j));
}
int main(int argc, char **argv) {
    assert(argc == 2 || argc == 4);
    if (argc == 4) {
        part = atoi(argv[2]);
        parts = atoi(argv[3]);
        assert(0 <= part && part < parts);
    }
    limit = atoi(argv[1]);
    assert(limit >= 1 && limit <= 10);
    for (int i = 0; i < 25; i++)
        adj[i] = ALL ^ bit(i), high[i] = 7;
    // Accept shorter lists of full groups when testing an opening.
    for (int i = 0; i < 43 && (cin >> base[i]); i++) {
        initialCount++;
        assert(cin && base[i] > 0 && base[i] <= ALL && count(base[i]) == 4);
        for (int j = 0; j < i; j++)
            if (count(base[i] & base[j]) >= 2)
                conflicts[j] |= U(1) << i;
        for (int a = base[i]; a; a &= a - 1)
            for (int b = a & (a - 1); b; b &= b - 1)
                prior[low(a)][low(b)] |= U(1) << i;
    }
    int extra;
    assert(initialCount >= 30 && !(cin >> extra) && cin.eof());
    release(0, 0, 0);
    for (int i = 0; i <= limit; i++)
        cerr << i << " " << tests[i] << " " << packs[i] << " " << dias[i] << " " << passes[i]
             << endl;
    cerr << double(clock()) / CLOCKS_PER_SEC << endl;
}
