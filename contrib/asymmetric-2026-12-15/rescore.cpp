// Keep five physical weeks with all possible scores or four scored weeks.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
using namespace std;
constexpr int ALL = (1 << 25) - 1;
int bit(int x) { return 1 << x; }
int low(int m) { return __builtin_ctz(m); }
int count(int m) { return __builtin_popcount(m); }
struct Group {
    int m, one, two, high;
};
vector<Group> options[63];
int limit;
int high[25], adj[25], k;
long long sets, models, cover, nodes;
int masks[512];
int triNeed, freeTwo, chosen[30], allNeeded;
long long packed, triok;
bool triangles(int mask, int n) {
    if (!n)
        return true;
    for (int a = mask; a; a &= a - 1) {
        if (count(a) < 3 * n)
            return false;
        for (int b = a & adj[low(a)]; b; b &= b - 1)
            for (int c = b & adj[low(b)]; c; c &= c - 1)
                if (triangles(a ^ ((a & -a) | (b & -b) | (c & -c)), n - 1))
                    return true;
    }
    return false;
}
void toggle() {
    for (int i = 0; i < allNeeded; i++)
        for (int a = chosen[i]; a; a &= a - 1)
            adj[low(a)] ^= chosen[i] ^ bit(low(a));
}
// Even if all other groups fit, trios still needing three scores must
// use disjoint triangles among the unspent degree-two players.
bool checkEnd() {
    packed++;
    toggle();
    bool ok = triangles(freeTwo, triNeed);
    triok += ok;
    toggle();
    return ok;
}
template <int N> struct Solver {
    using Set = array<uint64_t, N>;
    Set through[25], clash[64 * N];
    void remove(Set &a, const Set &b) {
        for (int i = 0; i < N; i++)
            a[i] &= ~b[i];
    }
    bool pack(Set live, int left, int b) {
        nodes++;
        if (!left)
            return checkEnd();
        int p = -1, best = 100000, budget = b;
        for (int x = 0; x < 25; x++)
            if (high[x]) {
                int n = 0;
                for (int j = 0; j < N; j++)
                    n += __builtin_popcountll(live[j] & through[x][j]);
                if (n < high[x] && (budget -= high[x] - n) < 0)
                    return false;
                if (n * 100 / high[x] < best)
                    best = n * 100 / high[x], p = x;
            }
        assert(p >= 0);
        // Alternatively p spends every remaining high seat in partial groups.
        if (high[p] <= b) {
            int d = high[p];
            high[p] = 0;
            Set t = live;
            remove(t, through[p]);
            bool ok = pack(t, left, b - d);
            high[p] = d;
            if (ok)
                return true;
        }
        // Choose the first new clique through p. Disallow each tried choice
        // later in this loop, and all cliques sharing an edge in its branch.
        for (int j = 0; j < N; j++)
            for (auto a = live[j] & through[p][j]; a; a &= a - 1) {
                live[j] ^= a & -a;
                int i = j * 64 + __builtin_ctzll(a);
                int m = masks[i];
                chosen[left - 1] = m;
                Set next = live;
                remove(next, clash[i]);
                for (int z = m; z; z &= z - 1)
                    if (--high[low(z)] == 0)
                        remove(next, through[low(z)]);
                bool ok = pack(next, left - 1, b);
                for (int z = m; z; z &= z - 1)
                    high[low(z)]++;
                if (ok)
                    return true;
            }
        return false;
    }
    bool check(int n, int left, int b) {
        Set live{};
        for (auto &v : through)
            v.fill(0);
        for (int i = 0; i < n; i++) {
            uint64_t t = 1ULL << (i % 64);
            live[i / 64] |= t;
            for (int a = masks[i]; a; a &= a - 1)
                through[low(a)][i / 64] |= t;
        }
        for (int i = 0; i < n; i++) {
            Set prev{};
            clash[i].fill(0);
            for (int a = masks[i]; a; a &= a - 1) {
                auto &z = through[low(a)];
                for (int j = 0; j < N; j++) {
                    clash[i][j] |= z[j] & prev[j];
                    prev[j] |= z[j];
                }
            }
        }
        return pack(live, left, b);
    }
};
Solver<1> s1;
Solver<2> s2;
Solver<4> s4;
Solver<6> s6;
Solver<8> s8;
// Pack all full groups still required, dropping week constraints.
// Each bit represents one four-clique in the graph of unused scores.
bool test(int full, int budget) {
    models++;
    int n = 0;
    for (int a = ALL; a; a &= a - 1)
        for (int b = a & adj[low(a)]; b; b &= b - 1)
            for (int c = b & adj[low(b)]; c; c &= c - 1)
                for (int d = c & adj[low(c)]; d; d &= d - 1) {
                    assert(n < 512);
                    masks[n++] = (a & -a) | (b & -b) | (c & -c) | (d & -d);
                }
    int need = 43 - full;
    allNeeded = need;
    int total = 0;
    for (int h : high) {
        assert(h > 0);
        total += h;
    }
    assert(total == 4 * need + budget);
    return n <= 64    ? s1.check(n, need, budget)
           : n <= 128 ? s2.check(n, need, budget)
           : n <= 256 ? s4.check(n, need, budget)
           : n <= 384 ? s6.check(n, need, budget)
                      : s8.check(n, need, budget);
}
int take[63];
// The low masks record spent degrees one and two. Flags 1, 2, 4
// represent a diamond, star or paw already used in the retained weeks.
bool selectGroup(int j, int one, int two, int paths, int flags, int full, int budget) {
    if (j == k) {
        triNeed = 6 + (!!(flags & 2)) - (limit - paths);
        freeTwo = ALL ^ two;

        if (!test(full, budget))
            return false;
        cover++;
        return true;
    }
    for (auto g : options[take[j]]) {
        if ((g.one & one) || (g.two & two))
            continue;
        int f = 0, r = paths;
        if (count(g.m) == 4) {
            if (count(g.high) == 2)
                f = 1;
            if (count(g.high) == 1)
                f = g.one && (count(g.one) == 3) ? 2 : 4;
            if (f & flags || (f > 1 && (flags & 6)))
                continue;
        }
        if (count(g.m) == 3 && g.one)
            r++;
        if (r > (2 + !((flags | f) & 2)))
            continue;

        int nbr[25];
        bool ok = true;
        for (int a = g.m; a; a &= a - 1) {
            int x = low(a), v = bit(x);
            int t = g.m ^ v;
            if (!(g.high & v) && count(g.m) > 2) {
                if (g.one & v)
                    t &= g.high ? g.high : g.two;
                else if (f == 1)
                    t = g.high;
                else if (f == 4)
                    t &= ~g.one;
            }
            assert(count(t) == (g.high & v ? 3 : g.two & v ? 2 : 1));
            if (t & ~adj[x]) {
                ok = false;
                break;
            }
            nbr[x] = t;
        }
        if (!ok)
            continue;
        for (int a = g.m; a; a &= a - 1)
            adj[low(a)] ^= nbr[low(a)];
        for (int a = g.high; a; a &= a - 1)
            --high[low(a)];
        ok = selectGroup(j + 1, one | g.one, two | g.two, r, flags | f, full + (count(g.high) == 4),
                         budget - (f ? count(g.high) : 0));
        for (int a = g.high; a; a &= a - 1)
            ++high[low(a)];
        for (int a = g.m; a; a &= a - 1)
            adj[low(a)] ^= nbr[low(a)];
        if (ok)
            return true;
    }
    return false;
}
int main() {
    cin >> limit;
    assert(cin && (limit == 4 || limit == 5));
    for (auto &v : options) {
        int n;
        cin >> n;
        assert(cin && (n == 1 || (limit == 5 && (n == 4 || n == 23))));
        while (n--) {
            int a, b, c;
            cin >> a >> b >> c;
            assert(cin && !(a & b) && !(a & c) && !(b & c));
            v.push_back({a | b | c, a, b, c});
        }
    }
    for (int x = 0; x < 25; x++)
        adj[x] = ALL ^ bit(x), high[x] = 7;
    for (int t = 1; t < 512; t++)
        if (count(t) == limit) {
            k = 0;
            for (int j = 0; j < 7; j++)
                for (int w = 0; w < 9; w++)
                    if (bit(w) & t)
                        take[k++] = 7 * w + j;
            bool ok = selectGroup(0, 0, 0, 0, 0, 0, 3);
            if (ok)
                cout << "pass " << t << endl;
            sets++;
        }
    cout << "subsets " << sets << " scorings " << models << " nodes " << nodes << " packings "
         << packed << " triangle test " << triok << endl;
    assert(sets == 126 && !cover);
}
