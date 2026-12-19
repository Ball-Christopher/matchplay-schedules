// Population search on nine weekly scored graphs. See README.md for the experiment.
// Each bit in a row is an opponent. A 1/1/7 draw is preserved throughout.
#include "draw_input.h"
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <unordered_set>
#include <vector>
using namespace std;
using U = uint64_t;
using Week = array<int, 25>;
using Draw = array<Week, 9>;
int pc(int x) { return __builtin_popcount(x); }
int low(int x) { return __builtin_ctz(x); }
U state;
unsigned randn(unsigned n) {
    state ^= state << 13;
    state ^= state >> 7;
    state ^= state << 17;
    return unsigned(state >> 16) % n;
}
U mix(U x) {
    x = (x ^ (x >> 30)) * 0xbf58476d1ce4e5b9ULL;
    x = (x ^ (x >> 27)) * 0x94d049bb133111ebULL;
    return x ^ (x >> 31);
}
int one[25], two[25], played[25], bad[25], active[25];
int stats(const Draw &g) {
    fill(played, played + 25, 0);
    fill(bad, bad + 25, 0);
    for (int t = 0; t < 9; t++)
        for (int i = 0; i < 25; i++) {
            int v = g[t][i], d = pc(v);
            if (d == 1)
                one[i] = t;
            if (d == 2)
                two[i] = t;
            bad[i] |= v & played[i];
            played[i] |= v;
        }
    int n = 0;
    for (int i = 0; i < 25; i++)
        if (bad[i])
            active[n++] = i;
    return n;
}
int score(const Draw &g) {
    stats(g);
    int n = 0;
    for (int x : played)
        n += pc(x);
    return n / 2;
}
void emit(const Draw &g, int n, int gen) {
    printf("%d %d", n, gen);
    for (auto &w : g)
        for (int x : w)
            printf(" %d", x);
    puts("");
    fflush(stdout);
}
U key(const Draw &g) {
    U h = 0;
    for (auto &w : g) {
        U t = 0;
        for (int i = 0; i < 25; i++)
            t += mix(w[i] + (U(i) << 25));
        h += mix(t);
    }
    return h;
}
// Player and week names disappear from this inexpensive diversity filter.
// Distinct draws can collide. Only use this in heuristic selection. Verify
// finalists separately by graph canonicalisation.
U invariant(const Draw &g) {
    array<U, 25> colors;
    for (int i = 0; i < 25; i++)
        colors[i] = mix(1 + pc(played[i]));
    for (int round = 0; round < 3; round++) {
        array<U, 25> next{};
        for (auto &w : g) {
            for (int i = 0; i < 25; i++) {
                U h = 0;
                for (int v = w[i]; v; v &= v - 1)
                    h += colors[low(v)];
                next[i] += mix(h);
            }
        }
        for (int i = 0; i < 25; i++)
            colors[i] = mix(colors[i] + next[i]);
    }
    U h = 0;
    for (U c : colors)
        h += c;
    return h;
}
void apply(Draw &g, int x, int y, int weeks) {
    int a = 1 << x, b = 1 << y;
    for (int v = weeks; v; v &= v - 1) {
        auto &w = g[low(v)];
        int r = w[x], s = w[y];
        for (int i = (r ^ s) & ~(a | b); i; i &= i - 1)
            w[low(i)] ^= a | b;
        w[x] = (s & ~a) | ((s & a) ? b : 0);
        w[y] = (r & ~b) | ((r & b) ? a : 0);
    }
}
struct Move {
    int x = -1, y = -1, w = 0, delta = -100, cnt = 0;
};
// For this player pair, evaluate every nontrivial legal swap of weeks.
// The complementary swap is the same up to a global exchange of names.
void propose(const Draw &g, int x, int y, Move &m) {
    int edge = (1 << x) | (1 << y);
    int start = pc(played[x]) + pc(played[y]);
    int choices = 0;
    int same = 0;
    for (int t = 0; t < 9; t++) {
        if ((g[t][x] ^ g[t][y]) & ~edge)
            choices |= 1 << t;
        else
            same |= g[t][x];
    }
    if (!choices)
        return;
    int h1 = (1 << one[x]) | (1 << one[y]);
    int h2 = (1 << two[x]) | (1 << two[y]);
    // Compute unions for every subset of non-equivalent weeks.
    int a[512], b[512];
    a[0] = b[0] = same;
    for (int u = 0; u != choices;) {
        u = (u - choices) & choices;
        int t = low(u), v = u & (u - 1);
        a[u] = a[v] | g[t][x];
        b[u] = b[v] | g[t][y];
    }
    int adj = (played[x] >> y & 1) * 2;
    for (int u = (choices - 1) & choices; u; u = (u - 1) & choices) {
        int v = u ^ choices;
        if (u < v)
            break;
        if (((u & h1) && (v & h1)) || ((u & h2) && (v & h2)))
            continue;
        int gain = pc((a[u] | b[v]) & ~edge) + pc((a[v] | b[u]) & ~edge) + adj - start;
        if (gain < m.delta)
            continue;
        if (gain > m.delta)
            m.cnt = 0;
        if (!randn(++m.cnt)) {
            m.x = x;
            m.y = y;
            m.delta = gain;
            m.w = pc(u) < pc(v) ? u : v;
        }
    }
}
int improve(Draw &g, int rounds, int width) {
    int peak = score(g), cur = peak;
    Draw best = g;
    int tabu[25][25] = {};
    for (int j = 0; j < rounds; j++) {
        int n = stats(g);
        if (!n)
            break;
        Move m;
        for (int i = 0; i < width; i++) {
            int x = active[randn(n)];
            int y = (randn(3) ? randn(25) : active[randn(n)]);
            if (x == y || tabu[x][y] > j)
                continue;
            propose(g, x, y, m);
        }
        if (m.x < 0)
            continue;
        tabu[m.x][m.y] = tabu[m.y][m.x] = j + 10;
        apply(g, m.x, m.y, m.w);
        cur += m.delta;
        if (cur >= peak) {
            peak = cur;
            best = g;
        }
    }
    g = best;
    assert(score(g) == peak);
    return peak;
}
void mutate(Draw &g, int k) {
    for (int i = 0; i < k; i++) {
        int n = stats(g);
        if (!n)
            return;
        int x = randn(2) ? active[randn(n)] : randn(25);
        int y = randn(25);
        if (x == y)
            continue;
        int u = 1 << randn(9);
        int b1 = (1 << one[x]) | (1 << one[y]);
        int b2 = (1 << two[x]) | (1 << two[y]);
        // Both weeks with the same low role must switch together.
        for (int h : {b1, b2, b1})
            if (u & h)
                u |= h;
        apply(g, x, y, u);
    }
}
// Link the two parents' weeks for every player and low role. Transplant
// a union of components so the child still gets each low role once.
bool cross(Draw &a, const Draw &b) {
    int links[9] = {}, diff = 0;
    int t0[3][25] = {};
    for (int t = 0; t < 9; t++)
        for (int i = 0; i < 25; i++) {
            int d = pc(a[t][i]);
            if (d < 3)
                t0[d][i] = t;
        }
    for (int t = 0; t < 9; t++) {
        if (a[t] != b[t])
            diff |= 1 << t;
        for (int i = 0; i < 25; i++) {
            int d = pc(b[t][i]);
            if (d == 3)
                continue;
            int h = t0[d][i];
            links[h] |= 1 << t;
            links[t] |= 1 << h;
        }
    }
    int w = 0;
    for (int t = 0; t < 9; t++)
        if (randn(4) == 0)
            w |= 1 << t;
    int done = 0;
    while (w ^ done) {
        int j = low(w ^ done);
        done |= 1 << j;
        w |= links[j];
    }
    if (!(w & diff) || !(diff & ~w))
        return false;
    for (int j = w; j; j &= j - 1)
        a[low(j)] = b[low(j)];
    return true;
}
// Six week patterns per shape, up to order. Bits 0 and 1 select a path
// in the diamond week and the star/paw week. Patterns 4 and 5 put both
// special groups in week zero, with a triangle and a path respectively.
Draw fresh(int pattern) {
    bool paw = pattern >= 6;
    int config = pattern % 6, other = config < 4 ? 1 : 0;
    int paths = paw ? 3 : 2;
    Draw g{};
    array<int, 25> ones, twos;
    int n1 = 0, n2 = 0;
    for (int t = 0; t < 9; t++) {
        bool path = t == 0 ? (config & 1) : t == other ? (config & 2) : paths > 0;
        paths -= path;
        int first = 0;
        auto group = [&](int a, int b, int c) {
            int one = ((1 << a) - 1) << first, two = ((1 << b) - 1) << (first + a);
            int high = ((1 << c) - 1) << (first + a + b), all = one | two | high;
            for (int i = first; i < first + a + b + c; i++) {
                int bit = 1 << i;
                if (one & bit)
                    g[t][i] = high ? high : two ? two : one;
                if (two & bit)
                    g[t][i] = high ? (c == 1 ? high | two : high) : one ? one : two;
                if (high & bit)
                    g[t][i] = all;
                g[t][i] &= ~bit;
                if (one & bit)
                    ones[n1++] = 25 * t + i;
                if (two & bit)
                    twos[n2++] = 25 * t + i;
            }
            first += a + b + c;
        };
        group(2, 0, 0);
        if (path)
            group(2, 1, 0);
        else
            group(0, 3, 0);
        if (t == 0)
            group(0, 2, 2);
        if (t == other)
            group(paw ? 1 : 3, paw ? 2 : 0, 1);
        while (first < 25)
            group(0, 0, 4);
    }
    assert(paths == 0 && n1 == 25 && n2 == 25);
    // Match the two lists of low seats, rejecting any same-week match.
    // Give names by the one-opponent seats and shuffle the other players
    // independently through the remaining seven high appearances each.
    auto shuffleSeats = [](array<int, 25> &v, int n) {
        for (int i = n - 1; i > 0; i--)
            swap(v[i], v[randn(i + 1)]);
    };
    for (;;) {
        shuffleSeats(twos, 25);
        int i = 0;
        while (i < 25 && ones[i] / 25 != twos[i] / 25)
            i++;
        if (i == 25)
            break;
    }
    Draw d{};
    for (int t = 0; t < 9; t++) {
        int owner[25] = {};
        array<int, 25> free;
        int n = 0;
        for (int i = 0; i < 25; i++) {
            if (ones[i] / 25 == t)
                owner[ones[i] % 25] = 1 << i;
            else if (twos[i] / 25 == t)
                owner[twos[i] % 25] = 1 << i;
            else
                free[n++] = 1 << i;
        }
        shuffleSeats(free, n);
        for (int &m : owner)
            if (!m)
                m = free[--n];
        assert(!n);
        for (int i = 0; i < 25; i++)
            for (int v = g[t][i]; v; v &= v - 1)
                d[t][low(owner[i])] |= owner[low(v)];
    }
    return d;
}
struct Entry {
    int n;
    Draw g;
};
int main(int argc, char **argv) {
    if (argc != 6 && argc != 7) {
        fprintf(stderr, "usage: evolve seed generations mode parents width [pattern] < scores\n");
        return 2;
    }
    state = atoll(argv[1]);
    int gens = atoi(argv[2]), mode = atoi(argv[3]), size = atoi(argv[4]), width = atoi(argv[5]);
    Draw original;
    if (!state || gens < 1 || mode < 0 || mode > 4 || size < 1 || size > 100000 || width < 1 ||
        (argc == 7) != (mode == 4))
        return 2;
    int pattern = argc == 7 ? atoi(argv[6]) : 0;
    if (pattern < 0 || pattern >= 12)
        return 2;
    if (mode == 4)
        original = fresh(pattern);
    else if (!read_draw(original))
        return 2;
    vector<Entry> pop{{score(original), original}};
    auto fingerprint = mode >= 3 ? invariant : key;
    unordered_set<U> seen{fingerprint(original)};
    int rec = 0;
    for (int j = 0; j < gens; j++) {
        vector<Entry> q;
        int attempts = 0, comb = 0;
        while ((int)q.size() < size * 4 && attempts < size * 12) {
            attempts++;
            int p = randn(pop.size());
            Draw g = mode == 0 ? original : pop[p].g;
            if (mode == 2 && randn(2) && cross(g, pop[randn(pop.size())].g))
                comb++;
            int dist = 1 + randn(4);
            if (mode == 4) {
                if (!j || !randn(16))
                    g = fresh(pattern);
            } else if (mode && randn(16) == 0) {
                g = original;
                dist = 6 + randn(9);
            }
            mutate(g, dist);
            int n = improve(g, 10 + randn(20), width);
            if (mode >= 3)
                stats(g);
            if (!seen.insert(fingerprint(g)).second)
                continue;
            if (n > rec || n >= (mode >= 3 ? 292 : 294)) {
                emit(g, n, j);
                rec = max(n, rec);
            }
            q.push_back({n, g});
        }
        if (q.empty())
            break;
        stable_sort(q.begin(), q.end(), [](auto &a, auto &b) { return a.n > b.n; });
        fprintf(stderr, "%d %d %d %d %d %d %d\n", j, attempts, comb, int(q.size()), q.front().n,
                q[min(size, int(q.size())) - 1].n, q.back().n);
        q.resize(min(size, int(q.size())));
        pop.swap(q);
    }
}
