// Reserve ordinary, scored or physical weeks, commit low roles, then
// construct and colour the remaining full groups.
#include "fill_small.h"
#include <cstdint>
#include <cstdlib>
#include <cstring>
#include <vector>
using namespace std;
int weeks, shard, shards;
int packs[25];
bool trace;
int least = 1000;
int need1, need2, paths;
long long frames, seeds, prefixes[7], clean[7], complete, divisions;

// Only one or neither partial group remains. 'other' is the number of
// paths required if the star or paw is already in the prefix.
bool diamond;
int other, needFull;
void finish(int budget) {
    int todo = 512 - (1 << weeks);
    if (!diamond && !other) {
        special(budget, todo, need1, need2, paths);
        return;
    }
    partials++;
    if (other && paths > other)
        return;
    if (diamond && other) {
        finals++;
        small(todo, need1, need2, other - paths, budget);
        return;
    }
    int t = weeks;
    while (t < 9 && pc(freew[t]) == 5)
        t++;
    assert(t < 9 && pc(freew[t]) == 9);
    int h = 0;
    for (int x = 0; x < 25; x++)
        if (high[x])
            h |= 1 << x;
    if ((h & ~freew[t]) || pc(h) != (diamond ? 1 : 2))
        return;
    auto trygroup = [&](int one, int two, int goal) {
        if ((one & ~need1) || (two & ~need2) || paths > goal)
            return;
        Play q;
        int left = budget - q.place(t, one, two, h);
        if (left >= 0) {
            finals++;
            small(todo, need1 ^ one, need2 ^ two, goal - paths, left);
        }
        q.pop();
    };
    int r = freew[t] ^ h;
    EACH(a, r) EACH(b, a & (a - 1)) {
        int v = bit(a) | bit(b);
        if (other)
            trygroup(0, v, other);
        else
            EACH(c, b & (b - 1)) {
                int m = v | bit(c);
                trygroup(m, 0, 2);
                EACH(x, m) trygroup(bit(x), m ^ bit(x), 3);
            }
    }
}

// Give the new full groups week numbers in order of first appearance.
void colour(int k, int n, int end, int budget) {
    if (k == n) {
        if (end != 9)
            return;
        divisions++;
        if (limit == 2) {
            // Cross-check the lower bound directly on the scored weeks.
            int total = 0;
            for (int i = 0; i < 25; i++) {
                int seen = 1 << i, covered = 0, scores = 0;
                for (auto &week : draw) {
                    int m = week[i];
                    scores += pc(m);
                    seen |= m;
                    if (!m)
                        for (int j = 0; j < 25; j++)
                            if (!week[j])
                                covered |= 1 << j;
                }
                assert(seen == met[i]);
                total += max(scores + 1 - pc(seen), 25 - pc(seen | covered));
            }
            assert(can(budget, need1, need2) == (total <= 2 * limit));
            least = min(least, total);
        }
        if (can(budget, need1, need2))
            finish(budget);
        return;
    }
    int g = packs[k];
    for (int t = weeks; t <= end && t < 9; t++) {
        if ((freew[t] & g) != g || pc(freew[t]) == 5)
            continue;
        freew[t] ^= g;
        EACH(x, g) draw[t][lo(x)] = g ^ bit(x);
        colour(k + 1, n, end + (t == end), budget);
        EACH(x, g) draw[t][lo(x)] = 0;
        freew[t] ^= g;
    }
}
int add(int m, int old[4]) {
    int cost = 0, j = 0;
    EACH(x, m) {
        int i = lo(x);
        high[i]--;
        old[j++] = met[i];
        cost += pc((m ^ bit(x)) & met[i]);
        met[i] |= m;
    }
    return cost / 2;
}
void undo(int m, int old[4]) {
    int j = 0;
    EACH(x, m) {
        int i = lo(x);
        high[i]++;
        met[i] = old[j++];
    }
}
// The remaining groups all cost at least one repeat against the prefix
// and the chosen fresh groups. Choose them in increasing mask order.
void charged(int k, int n, int budget, int prev) {
    if (!n) {
        complete++;
        if (trace) {
            // Save the prefix and uncoloured groups for independent audit.
            printf("%lld ", frames);
            for (int i = 0; i < weeks; i++)
                for (int j = 0; j < 25; j++)
                    printf("%d ", draw[i][j]);
            for (int i = 0; i < k; i++)
                printf("%d ", packs[i]);
            puts("");
        }
        colour(0, k, weeks, budget);
        return;
    }
    int f = 0;
    for (int i = 0; i < 25; i++)
        if (high[i])
            f |= 1 << i;
    int cap = budget - n + 1;
    EACH(a, f) {
        int i = lo(a);
        EACH(b, a & (a - 1)) {
            int j = lo(b), q = cap - ((met[i] >> j) & 1);
            int r = b & (b - 1);
            if (!q)
                r &= ~met[i] & ~met[j];
            EACH(c, r) {
                int z = lo(c), p = q - ((met[i] >> z) & 1) - ((met[j] >> z) & 1);
                if (p < 0)
                    continue;
                int s = c & (c - 1), used = met[i] | met[j] | met[z];
                if (!p)
                    s &= ~used;
                if (p == cap)
                    s &= used;
                EACH(d, s) {
                    int m = bit(a) | bit(b) | bit(c) | bit(d);
                    if (m <= prev)
                        continue;
                    int old[4], cost = add(m, old);
                    assert(cost > 0);
                    packs[k] = m;
                    if (cost <= cap)
                        charged(k + 1, n - 1, budget - cost, m);
                    undo(m, old);
                }
            }
        }
    }
}
// Every completion has a maximal subcollection of new groups scoring
// entirely fresh pairs. All other groups cost at least one repeat apiece.
int scans;
long long passed[8];
bool (*gate)(int);
// Build the four-cliques avoiding the fixed full groups once per frame.
// All sets of reserved small-group scores for this frame use the same indices.
using Word = uint64_t;
template <int N> struct Bits {
    Word v[N];
    int first() const {
        for (int i = 0; i < N; i++)
            if (v[i])
                return 64 * i + __builtin_ctzll(v[i]);
        return -1;
    }
    void set(int i) { v[i / 64] |= Word(1) << (i % 64); }
    void clear(int i) { v[i / 64] &= ~(Word(1) << (i % 64)); }
    void remove(const Bits &b) {
        for (int i = 0; i < N; i++)
            v[i] &= ~b.v[i];
    }
    void keep(const Bits &b) {
        for (int i = 0; i < N; i++)
            v[i] &= b.v[i];
    }
};
template <int N> struct Engine {
    using Set = Bits<N>;
    static constexpr int size = 64 * N;
    int mask[size];
    Set vertex[25], edges[25][25], conflict[size], root;
    void build(vector<int> &groups) {
        root = {};
        for (auto &x : vertex)
            x = {};
        for (auto &v : edges)
            for (auto &x : v)
                x = {};
        for (int i = 0; i < (int)groups.size(); i++) {
            root.set(i);
            int m = mask[i] = groups[i];
            EACH(x, m) {
                vertex[lo(x)].set(i);
                EACH(y, x & (x - 1)) edges[lo(x)][lo(y)].set(i);
            }
        }
        for (int i = 0; i < (int)groups.size(); i++) {
            Set s = {};
            EACH(x, mask[i]) EACH(y, x & (x - 1)) {
                auto &e = edges[lo(x)][lo(y)];
                for (int w = 0; w < N; w++)
                    s.v[w] |= e.v[w];
            }
            conflict[i] = s;
        }
    }
    // Greedily partition the candidate list into sets of mutually
    // conflicting foursomes. At most one per set can be selected.
    template <bool probe> bool fresh(Set live, int k, int n, int budget) {
        if (probe && (n <= budget || --scans == 0))
            return true;
        if (n <= budget) {
            clean[n]++;
            charged(k, n, budget, 0);
            if (!n)
                return false;
        }
        int order[size], z = 0;
        Set tail = live;
        for (int c = 1;; c++) {
            Set part = tail;
            int i = part.first();
            if (i == -1)
                break;
            do {
                tail.clear(i);
                part.keep(conflict[i]);
                part.clear(i);
                if (c + budget >= n)
                    order[z++] = i;
                i = part.first();
            } while (i >= 0);
        }
        while (z) {
            int i = order[--z], m = mask[i];
            live.clear(i);
            Set next = live;
            next.remove(conflict[i]);
            int old[4], cost = add(m, old);
            assert(!cost);
            EACH(x, m) if (!high[lo(x)]) next.remove(vertex[lo(x)]);
            packs[k] = m;
            bool ok = fresh<probe>(next, k + 1, n - 1, budget);
            undo(m, old);
            if (ok)
                return true;
        }
        return false;
    }
    // With no repeats only three high appearances in the entire draw
    // may skip the full groups. Choose the least supported player.
    void exact(Set live, int k, int n, int f, int skip) {
        if (!n) {
            clean[0]++;
            // In this branch, update met only once a full packing exists.
            int before[25];
            copy(met, met + 25, before);
            for (int l = 0; l < k; l++) {
                EACH(a, packs[l]) met[lo(a)] |= packs[l];
            }
            charged(k, 0, 0, 0);
            copy(before, before + 25, met);
            return;
        }
        int x = -1, best = 100000, slack = 3 - skip;
        EACH(v, f) {
            int i = lo(v), count = 0;
            for (int j = 0; j < N; j++)
                count += __builtin_popcountll(live.v[j] & vertex[i].v[j]);
            if (count < high[i] && (slack -= high[i] - count) < 0)
                return;
            int val = 60 * count / high[i];
            if (val < best)
                x = i, best = val;
        }
        assert(x >= 0);
        if (skip + high[x] <= 3) {
            Set next = live;
            next.remove(vertex[x]);
            exact(next, k, n, f ^ (1 << x), skip + high[x]);
        }
        for (int j = 0; j < N; j++) {
            Word v = live.v[j] & vertex[x].v[j];
            for (; v; v &= v - 1) {
                int i = 64 * j + __builtin_ctzll(v), m = mask[i];
                live.clear(i);
                Set next = live;
                next.remove(conflict[i]);
                int f1 = f;
                EACH(a, m) if (!--high[lo(a)]) {
                    f1 ^= bit(a);
                    next.remove(vertex[lo(a)]);
                }
                packs[k] = m;
                exact(next, k + 1, n - 1, f1, skip);
                EACH(a, m) high[lo(a)]++;
            }
        }
    }
    template <bool probe> bool run(int b) {
        Set s = root;
        for (int x = 0; x < 25; x++) {
            if (!high[x])
                s.remove(vertex[x]);
            EACH(y, met[x] & ~((2 << x) - 1)) s.remove(edges[x][lo(y)]);
        }
        if (!probe && weeks == 4 && !b) {
            exact(s, 0, needFull, ALL, 0);
            return false;
        }
        return fresh<probe>(s, 0, needFull, b);
    }
};

void (*solve)(int);
template <int N> void install(vector<int> &groups) {
    static Engine<N> engine;
    engine.build(groups);
    solve = [](int b) { engine.template run<false>(b); };
    gate = [](int b) { return engine.template run<true>(b); };
}
void prepare() {
    vector<int> groups;
    EACH(a, ALL)
    EACH(b, (a & (a - 1)) & ~met[lo(a)])
    EACH(c, (b & (b - 1)) & ~met[lo(b)])
    EACH(d, (c & (c - 1)) & ~met[lo(c)]) groups.push_back(bit(a) | bit(b) | bit(c) | bit(d));
    size_t size = groups.size();
    if (size <= 64)
        install<1>(groups);
    else if (size <= 128)
        install<2>(groups);
    else if (size <= 192)
        install<3>(groups);
    else if (size <= 256)
        install<4>(groups);
    else if (size <= 768)
        install<12>(groups);
    else {
        fprintf(stderr, "Too many candidate cliques for this build.\n");
        exit(2);
    }
}
void reserve(int t, int one, int two, int p, int budget) {
    if (t == weeks) {
        if (prefixes[budget]++ % shards != shard)
            return;
        need1 = one;
        need2 = two;
        paths = p;
        solve(budget);
        return;
    }
    // For the two-repeat test, occasionally check the necessary fresh
    // packing condition before deciding the remaining small groups.
    // A probe that reaches its node cap passes the branch unconditionally.
    if ((t == 0 || t == 3) && limit == 2) {
        scans = t ? 120 : 5000;
        if (!gate(budget))
            return;
        passed[t]++;
    }
    int r = freew[t];
    EACH(x, r & one) EACH(y, x & (x - 1)) {
        int a = bit(x) | bit(y), b = r ^ a;
        Play pair, trio;
        int l = budget - pair.place(t, a, 0, 0);
        if (l >= 0) {
            if (!(b & ~two)) {
                int u = l - trio.place(t, 0, b, 0);
                if (u >= 0)
                    reserve(t + 1, one ^ a, two ^ b, p, u);
                trio.pop();
            }
            if (p < (other ? other : 3))
                EACH(z, b & two) {
                    int c = bit(z);
                    if ((b ^ c) & ~one)
                        continue;
                    int u = l - trio.place(t, b ^ c, c, 0);
                    if (u >= 0)
                        reserve(t + 1, one ^ a ^ (b ^ c), two ^ c, p + 1, u);
                    trio.pop();
                }
        }
        pair.pop();
    }
}
// Fixed physical weeks. Place all small groups first, so a used low
// role can rule out many choices of omitted edges in a foursome.
bool atMostOne, both, countBoth;
int minUsed;
int fixedGroup[7][7];
void rescore(int i, int one, int two, int p, int budget) {
    if (i == 6 * weeks) {
        if ((both || countBoth) && (!diamond || !other || limit - budget < minUsed))
            return;
        if (prefixes[budget]++ % shards != shard || countBoth)
            return;
        paths = p;
        need1 = one;
        need2 = two;
        prepare();
        solve(budget);
        return;
    }
    int t = i % weeks, m = fixedGroup[t][1 + i / weeks];
    auto visit = [&](int a, int b, int c, int extra) {
        if ((a & ~one) || (b & ~two))
            return;
        Play q;
        int l = budget - q.place(t, a, b, c);
        if (l >= 0) {
            EACH(x, c) high[lo(x)]--;
            rescore(i + 1, one ^ a, two ^ b, p + extra, l);
            EACH(x, c) high[lo(x)]++;
        }
        q.pop();
    };
    if (i < weeks) {
        visit(0, m, 0, 0);
        if (p < 3)
            EACH(x, m & two) visit(m ^ bit(x), bit(x), 0, 1);
        return;
    }
    needFull--;
    visit(0, 0, m, 0);
    needFull++;
    if (!diamond && (!atMostOne || !other)) {
        diamond = true;
        EACH(x, m & two) EACH(y, x & (x - 1)) {
            int v = bit(x) | bit(y);
            visit(0, v, m ^ v, 0);
        }
        diamond = false;
    }
    if (!other && (!atMostOne || !diamond)) {
        EACH(x, m) {
            int v = m ^ bit(x);
            if (p <= 2) {
                other = 2;
                visit(v, 0, bit(x), 0);
            }
            other = 3;
            EACH(y, v & one) visit(bit(y), v ^ bit(y), bit(x), 0);
        }
        other = 0;
    }
}
bool physical(int first) {
    int budget = limit, one = ALL;
    for (int t = 0; t < weeks; t++) {
        int used = 0;
        for (int j = 0; j < 7; j++) {
            int m = first;
            if ((t || j) && scanf("%d", &m) != 1)
                return false;
            if (m <= 0 || m > ALL || pc(m) != min(j + 2, 4) || (m & used))
                return false;
            used |= m;
            fixedGroup[t][j] = m;
        }
        int m = fixedGroup[t][0];
        if (m & ~one)
            budget = -1;
        one &= ~m;
        Play q;
        budget -= q.place(t, m, 0, 0);
    }
    if (budget >= 0) {
        seeds++;
        rescore(0, one, ALL, 0, budget);
    }
    return true;
}
int main(int argc, char **argv) {
    atMostOne = argc == 6 && !strcmp(argv[5], "--physical-one");
    both = argc == 7 && !strcmp(argv[5], "--physical-both");
    minUsed = both ? atoi(argv[6]) : 0;
    countBoth = argc == 6 && !strcmp(argv[5], "--count-both");
    bool keep = countBoth || both || atMostOne || (argc == 6 && !strcmp(argv[5], "--physical"));
    bool scored = argc == 6 && !strcmp(argv[5], "--scored");
    trace = argc == 6 && !strcmp(argv[5], "--packings");
    if (argc != 5 && !trace && !scored && !keep) {
        fprintf(stderr, "usage: reserve weeks target shard shards "
                        "[--packings|--scored|--physical|--physical-one|--physical-both "
                        "min_repeats|--count-both] < frames\n");
        return 2;
    }
    weeks = atoi(argv[1]);
    limit = 300 - atoi(argv[2]);
    shard = atoi(argv[3]);
    shards = atoi(argv[4]);
    if (minUsed < 0 || minUsed > limit || (keep && weeks < 5) || (scored && weeks != 5) ||
        (trace && limit != 0) || weeks < 4 || weeks > 7 || limit < 0 || limit > 6 || shard < 0 ||
        shard >= shards)
        return 2;
    int g, rc;
    while ((rc = scanf("%d", &g)) == 1) {
        frames++;
        for (int i = 0; i < 25; i++)
            met[i] = 1 << i, high[i] = 7;
        fill(freew, freew + 9, ALL);
        for (auto &w : draw)
            fill(w, w + 25, 0);
        int budget = limit;
        int one = ALL, two = ALL;
        other = 0;
        diamond = false;
        needFull = 43;
        if (keep) {
            if (!physical(g))
                return 2;
            continue;
        }
        for (int i = 0; i < 5 * weeks; i++) {
            if (i && scanf("%d", &g) != 1)
                return 2;
            int a = 0, b = 0, c = g;
            if (scored) {
                a = g;
                if (scanf("%d%d", &b, &c) != 2)
                    return 2;
                g = a | b | c;
                if ((a & b) || (b & c) || (a & c))
                    return 2;
            }
            if (g <= 0 || g > ALL || pc(g) != 4 || (g & freew[i / 5]) != g)
                return 2;
            if (pc(c) == 4)
                needFull--;
            else if (pc(c) == 2 && !a && !diamond)
                diamond = true;
            else if (pc(c) == 1 && (pc(a) == 1 || pc(a) == 3) && !other)
                other = pc(a) == 1 ? 3 : 2;
            else
                return 2;
            if ((a & ~one) || (b & ~two))
                budget = -1;
            one &= ~a;
            two &= ~b;
            Play q;
            budget -= q.place(i / 5, a, b, c);
            EACH(x, c) high[lo(x)]--;
        }
        if (budget >= 0) {
            seeds++;
            prepare();
            reserve(0, one, two, 0, budget);
        }
    }
    if (rc != EOF || !frames || ferror(stdin))
        return 2;
    fprintf(stderr, "%lld %lld", frames, seeds);
    for (auto &v : prefixes)
        fprintf(stderr, " %lld", v);
    for (auto &v : clean)
        fprintf(stderr, " %lld", v);
    fprintf(stderr, " %lld %lld %lld %lld %lld %lld %lld %d\n", complete, divisions, partials,
            finals, solutions, passed[0], passed[3], least);
}
