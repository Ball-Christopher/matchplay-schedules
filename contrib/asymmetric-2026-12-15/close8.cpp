// Exact test of the three rows of eight after integer pricing by rows8.py.
#include <algorithm>
#include <cassert>
#include <cstdio>
#include <cstdlib>
#include <ctime>
#include <vector>
using namespace std;
using Bits = __uint128_t;
int bit(int x) { return 1 << x; }
int pc(int x) { return __builtin_popcount(x); }
int low(int x) { return __builtin_ctz(x); }
int sizeOf(Bits x) { return __builtin_popcountll(x) + __builtin_popcountll(x >> 64); }
const int ALL = bit(25) - 1;
int t, holes, n, star, limit, base[4];
int mul(int x, int y) {
    if (t == 0)
        return (x + y) & 7;
    int a = x & 3, b = y & 3;
    if (t == 1)
        return (x ^ y) ^ ((a * b && (a - b + 3) % 3 != 2) ? 4 : 0);
    if (t == 2)
        return ((a + b) & 3) | ((x ^ y) & 4);
    abort();
}
int rotate(int m, int h) {
    int r = 0;
    for (; m; m &= m - 1) {
        int x = low(m);
        r |= bit(x == 24 ? x : x / 8 * 8 + mul(h, x % 8));
    }
    return r;
}
Bits edge[25][25];
Bits meet(int m) {
    Bits e = 0;
    for (int i = m; i; i &= i - 1)
        for (int j = i & (i - 1); j; j &= j - 1)
            e |= edge[low(i)][low(j)];
    return e;
}
struct Opt {
    Bits e;
    int a, b, c, price, slack;
    int g[3];
};
vector<Opt> pool[8][6];
int seats[8], need[256];
long long steps[9];
int cost[6], path[6], dmd[6], part[6];
Opt chosen[8];
void options() {
    int adj[25] = {};
    for (int h = 0; h < 8; h++) {
        seats[h] = rotate(holes, h) | bit(24);
        int m = seats[h];
        for (int x : base) {
            int q = rotate(x, h);
            assert(!(m & q));
            m |= q;
            for (int i = q; i; i &= i - 1) {
                int a = low(i);
                assert(!(adj[a] & q));
                adj[a] |= q ^ bit(a);
            }
        }
        assert(m == ALL);
    }
    n = 0;
    for (int x = 0; x < 25; x++)
        for (int y = x + 1; y < 25; y++)
            if (!(adj[x] & bit(y)))
                edge[x][y] = edge[y][x] = Bits(1) << n++;
    assert(n == 108);
    for (int mask = 0; mask < 256; mask++) {
        for (int x = 0; x < 25; x++) {
            int a = 0;
            for (int i = mask; i; i &= i - 1)
                a += !!(seats[low(i)] & bit(x));
            if (a == 0)
                need[mask] |= bit(x);
        }
    }
    for (int k = 0; k < 6; k++) {
        path[k] = k % 2;
        dmd[k] = k / 2 == 1;
        part[k] = k / 2 == 2;
        cost[k] = 10 - path[k] - dmd[k] - (star ? 3 : 2) * part[k];
    }
    // All possible three-group fillings in the identity week that are
    // affordable after pricing. Translate each into all eight weeks.
    int k, a, b, p, r, q, slack;
    while (scanf("%d%d%d%d%d%d%d", &k, &a, &b, &p, &r, &q, &slack) == 7) {
        assert(k >= 0 && k < 6 && slack >= 0 && pc(p) == 2 && pc(r) == 3 && pc(q) == 4);
        assert((p | r | q) == seats[0] && !(a & b) && !((a | b) & ~seats[0]));
        for (int h = 0; h < 8; h++) {
            int P = rotate(p, h), R = rotate(r, h), Q = rotate(q, h);
            int A = rotate(a, h), B = rotate(b, h);
            Bits e = meet(P) | (meet(R) ^ meet(R & A)) | (meet(Q) ^ meet(Q & (A | B)));
            if (part[k] && !star)
                e |= meet(Q & B);
            int c = cost[k] - sizeOf(e);
            assert(c >= 0);
            if (c <= limit)
                pool[h][k].push_back({e, A, B, seats[h] ^ (A | B), c, slack, {P, R, Q}});
        }
    }
    assert(feof(stdin));
    for (auto &row : pool)
        for (auto &p : row)
            sort(p.begin(), p.end(), [](const Opt &a, const Opt &b) { return a.price < b.price; });
}
int off[25];
int tail[7], one, two, hasD;

void answer() {
    for (auto &w : chosen)
        printf("%d %d %d %d %d %d\n", w.a, w.b, w.c, w.g[0], w.g[1], w.g[2]);
    printf("%d %d %d", one, two, ALL ^ one ^ two);
    for (int m : tail)
        printf(" %d", m);
    printf("\n");
    fflush(stdout);
    exit(0);
}
int repeats(int m) {
    int c = 0;
    while (m) {
        int a = low(m);
        m &= m - 1;
        c += pc(m & off[a]);
    }
    return c;
}
// High seats reserved by finals must be in the partial groups.
// Try all the corresponding low seats, then split the remaining
// players into one pair and one trio.
void small(int a, int b, int c, int left, int d, int s, int p) {
    if (left < 0)
        return;
    if (d) {
        for (int i = b; i; i &= i - 1)
            for (int j = i & (i - 1); j; j &= j - 1) {
                int g = (i & -i) | (j & -j);
                for (int x = c; x; x &= x - 1)
                    for (int y = x & (x - 1); y; y &= y - 1) {
                        int h = (x & -x) | (y & -y);
                        tail[6] = g | h;
                        small(a, b ^ g, c ^ h, left - repeats(g | h) + repeats(g), 0, s, p);
                    }
            }
    } else if (s) {
        assert(pc(c) == 1);
        for (int i = a; i; i = (i - 1) & a)
            if (pc(i) == (star ? 3 : 1))
                for (int j = b;; j = (j - 1) & b) {
                    if (pc(j) == (star ? 0 : 2)) {
                        tail[6 - hasD] = i | j | c;
                        small(a ^ i, b ^ j, 0, left - pc(off[low(c)] & (i | j)) - repeats(j), 0, 0,
                              p);
                    }
                    if (!j)
                        break;
                }
    } else {
        assert(pc(a) == 2 + 2 * p && pc(b) == 3 - 2 * p && !c);
        for (int i = a; i; i = (i - 1) & a)
            if (pc(i) == 2) {
                int g = (a ^ i) | b;
                tail[0] = i;
                tail[1] = g;
                if (repeats(i) + repeats(g) - repeats(a ^ i) <= left)
                    answer();
            }
    }
}
// Fill the last week on players with known degrees. Take a high
// player into a full group or reserve them for a partial group.
// Each other high player needs three opponents in this set.
// Charge two units per repeat and forgive three per reservation.
void finals(int c, int left, int d, int s, int p, int i = 2, int reserve = 0) {
    if (i == 7 - d - s) {
        small(one, two, c | reserve, left, d, s, p);
        return;
    }
    int cap = left * 2 + 3 * (2 * d + s - pc(reserve));
    int x = -1, maxbad = -1;
    for (int j = c; j; j &= j - 1) {
        int u = low(j), bad = pc(c & off[u]);
        cap -= max(0, 4 - pc(c) + bad);
        if (cap < 0)
            return;
        if (bad > maxbad)
            maxbad = bad, x = u;
    }
    if (pc(reserve) < 2 * d + s)
        finals(c ^ bit(x), left, d, s, p, i, reserve | bit(x));
    int rem = c ^ bit(x);
    for (int u = rem; u; u &= u - 1) {
        int m = bit(x) | (u & -u);
        if (repeats(m) > left)
            continue;
        for (int v = u & (u - 1); v; v &= v - 1) {
            int h = m | (v & -v), k = repeats(h);
            if (k > left)
                continue;
            int Z = v & (v - 1);
            if (k == left)
                Z &= ~(off[x] | off[low(u)] | off[low(v)]);
            for (; Z; Z &= Z - 1) {
                int z = h | (Z & -Z), w = k + pc(off[low(Z)] & h);
                if (w > left)
                    continue;
                tail[i] = z;
                finals(c ^ z, left - w, d, s, p, i + 1, reserve);
            }
        }
    }
}
long long good;
void end(Bits seen, int a, int b, int d, int s, int p, int left) {
    int c = ALL ^ a ^ b;
    for (int i = 0; i < 25; i++) {
        int m = 0;
        for (int j = 0; j < 25; j++)
            if (i != j && (!edge[i][j] || (edge[i][j] & seen)))
                m |= bit(j);
        off[i] = m;
    }
    one = a;
    two = b;
    // Who could each high player meet now? Even if all the
    // potential low partners were available, a deficit costs repeats.
    int bound = left * 2;
    for (int j = c; j; j &= j - 1)
        bound -= max(0, 3 - pc((c | (d ? b : 0) | (s ? (a | (star ? 0 : b)) : 0)) & ~off[low(j)] &
                               ~bit(low(j))));
    if (bound < 0)
        return;
    good++;
    hasD = d;
    finals(c, left, d, s, p);
}

// Among the k unfinished early weeks take one of least current
// repeat cost, breaking ties by its index. Costs never decrease.
// A later week of lower index must cost at least one more. By
// left translation we may make the first chosen week the identity.
void rec(int mask, int a, int b, int budget, int d, int s, int p, Bits seen, int left, int minprice,
         int last) {
    int k = pc(mask);
    steps[k]++;
    if (!k) {
        end(seen, a, b, d, s, p, left);
        return;
    }
    if (minprice * k + pc(mask & (bit(last) - 1)) > left)
        return;
    int cap = left / k;
    for (int w = mask; w; w &= w - 1) {
        int h = low(w);
        if (mask == 255 && h)
            break;
        int rest = mask ^ bit(h);
        int needed = need[rest] & a & b;
        if (needed & ~seats[h])
            continue;
        for (int j = 0; j < 6; j++) {
            if (path[j] > p || dmd[j] > d || part[j] > s || p - path[j] > k)
                continue;
            for (auto &g : pool[h][j]) {
                if (g.price > cap)
                    break;
                if (g.slack > budget || (g.a & ~a) || (g.b & ~b) || (g.c & needed))
                    continue;
                int v = g.price + sizeOf(seen & g.e);
                if (v > cap || v < minprice || (v == minprice && h < last) ||
                    v * k + pc(rest & (bit(h) - 1)) > left)
                    continue;
                chosen[h] = g;
                rec(rest, a ^ g.a, b ^ g.b, budget - g.slack, d - dmd[j], s - part[j], p - path[j],
                    seen | g.e, left - v, v, h);
            }
        }
    }
}
int main(int argc, char **argv) {
    assert(argc == 3);
    star = atoi(argv[1]);
    limit = atoi(argv[2]);
    int budget;
    if (scanf("%d%d%d", &t, &holes, &budget) != 3)
        abort();
    for (int &m : base)
        if (scanf("%d", &m) != 1)
            abort();
    options();
    rec(255, ALL, ALL, budget, 1, 1, 3 - star, 0, limit, 0, 0);
    for (auto n : steps)
        fprintf(stderr, "%lld ", n);
    fprintf(stderr, "last week searches %lld %.3f s\n", good, double(clock()) / CLOCKS_PER_SEC);
    puts("excluded");
}
