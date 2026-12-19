// Evolution of 43 full foursomes, with the other groups left open.
// 0..2 score the endpoints of a proposed exchange. 3..5 score all
// affected players and realign names before the distance filter.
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
constexpr int P = (1 << 25) - 1;
int pc(int x) { return __builtin_popcount(x); }
int low(int x) { return __builtin_ctz(x); }
U rng;
int randn(unsigned n) {
    rng ^= rng << 13;
    rng ^= rng >> 7;
    rng ^= rng << 17;
    return unsigned(rng >> 16) % n;
}
U mix(U x) {
    x = (x ^ (x >> 30)) * 0xbf58476d1ce4e5b9ULL;
    x = (x ^ (x >> 27)) * 0x94d049bb133111ebULL;
    return x ^ (x >> 31);
}
using Week = array<int, 25>;
// g[t][x] is the full group including x, or zero for a free seat.
struct Frame {
    Week g[9];
    int gap[9];
    void swapin(int a, int b, int w) {
        int both = (1 << a) | (1 << b);
        for (; w; w &= w - 1) {
            int t = low(w);
            auto &s = g[t];
            if (s[a] == s[b])
                continue;
            int x = s[a], y = s[b];
            if (x)
                for (int i = x; i; i &= i - 1)
                    s[low(i)] = x ^ both;
            else
                gap[t] ^= both;
            if (y)
                for (int i = y; i; i &= i - 1)
                    s[low(i)] = y ^ both;
            else
                gap[t] ^= both;
            s[a] = y ? y ^ both : 0;
            s[b] = x ? x ^ both : 0;
        }
    }
};
int special, blocked, seen[25], reach[25], missing[25], rep[25], absent[25], bad[25], nbad;
int scoremode;
bool exact;
int ge, le, above, below;
struct Score {
    int bound, dup, lost;
    int rank() const {
        return 4 * bound + (scoremode == 0 ? dup + lost : scoremode == 1 ? 3 * dup : 3 * lost);
    }
};
// B is the sum over players of max(repeat scores, unreachable opponents).
// For k open weeks each player must have k-2 three-opponent roles left.
Score eval(const Frame &f) {
    nbad = blocked = ge = le = above = below = 0;
    Score s{};
    for (int i = 0; i < 25; i++) {
        int a = 1 << i, b = a, free = 0;
        for (int j = 0; j < 9; j++) {
            if (f.g[j][i])
                a |= f.g[j][i];
            else {
                b |= f.gap[j];
                free |= 1 << j;
            }
        }
        b |= a;
        int h = pc(free) - 2;
        assert(h >= 0 && h <= 2);
        int r = 22 - 3 * h - pc(a), u = 25 - pc(b);
        seen[i] = a;
        reach[i] = b;
        missing[i] = free;
        rep[i] = r;
        absent[i] = u;
        if (r >= u)
            ge |= 1 << i;
        if (u >= r)
            le |= 1 << i;
        if (r == u + 1)
            above |= 1 << i;
        if (u == r + 1)
            below |= 1 << i;
        s.bound += max(r, u);
        s.dup += r;
        s.lost += u;
        if (r || u)
            bad[nbad++] = i;
        if (h)
            blocked |= free & special;
    }
    assert(blocked == special);
    return s;
}
int big[512];
// Check that the remaining high roles can land in the special weeks.
bool legal(int x, int y, int fx, int fy) {
    if (!big[fx] || !big[fy])
        return false;
    int hit = (big[fx] | big[fy]) & special;
    if (hit != special) {
        for (int i = 0; i < 25; i++)
            if (i != x && i != y && pc(missing[i]) > 2)
                hit |= missing[i] & special;
    }
    return hit == special;
}
struct Choice {
    int a = -1, b = -1, w = 0, benefit = -10000, num = 0;
};
void consider(const Frame &f, int x, int y, Choice &best) {
    int both = (1 << x) | (1 << y), choices = 0, base = both, possible = both;
    for (int t = 0; t < 9; t++) {
        if (f.g[t][x] != f.g[t][y])
            choices |= 1 << t;
        else if (f.g[t][x])
            base |= f.g[t][x];
        else
            possible |= f.gap[t];
    }
    if (!choices)
        return;
    int const offset = ((seen[x] >> y) & 1) ? 0 : 1;
    int const off2 = ((reach[x] >> y) & 1) ? 0 : 1;
    // Union the played and still reachable opponents for every subset
    // of weeks. Complementary exchanges differ by a global relabelling.
    struct Set {
        int x, y, a, b;
    };
    Set mask[512];
    mask[0] = {base, base, base | possible, base | possible};
    for (int w = 0; w != choices;) {
        w = (w - choices) & choices;
        int t = low(w);
        auto s = mask[w & (w - 1)];
        int a = f.g[t][x], b = f.g[t][y];
        mask[w] = {s.x | a, s.y | b, s.a | (a ? a : f.gap[t]), s.b | (b ? b : f.gap[t])};
    }
    int prev = max(rep[x], absent[x]) + max(rep[y], absent[y]);
    int d = missing[x] ^ missing[y];
    for (int w = (choices - 1) & choices; w; w = (w - 1) & choices) {
        int k = choices ^ w;
        if (k > w)
            break;
        int fx = missing[x] ^ (w & d), fy = missing[y] ^ (w & d);
        if (!legal(x, y, fx, fy))
            continue;
        auto &a = mask[k], &b = mask[w];
        int rx = 28 - 3 * pc(fx) - pc(a.x | b.y) + offset,
            ry = 28 - 3 * pc(fy) - pc(a.y | b.x) + offset;
        int ux = 25 - pc(a.a | b.b) + off2, uy = 25 - pc(a.b | b.a) + off2;
        int dr = rep[x] + rep[y] - rx - ry, du = absent[x] + absent[y] - ux - uy;
        int gain = 4 * (prev - max(rx, ux) - max(ry, uy)) + (scoremode == 0   ? dr + du
                                                             : scoremode == 1 ? 3 * dr
                                                                              : 3 * du);
        if (exact) {
            // For any other player, contact with at least one endpoint is
            // invariant. Only contact with BOTH can change. The max changes
            // by at most one. When the larger term falls, the other term can
            // offset it if it was only one behind and increases.
            int r0 = seen[x] & seen[y] & ~both, u0 = reach[x] & reach[y] & ~both;
            int r1 = (a.x | b.y) & (a.y | b.x) & ~both, u1 = (a.a | b.b) & (a.b | b.a) & ~both;
            int rp = r0 & ~r1, rm = r1 & ~r0, up = u0 & ~u1, um = u1 & ~u0;
            int inc = pc((rp & ge) | (up & le));
            int dec =
                pc((rm & ~le & ~(up & above)) | (um & ~ge & ~(rp & below)) | (rm & um & ge & le));
            gain += 4 * (dec - inc) + (scoremode == 0 ? dr + du : scoremode == 1 ? 3 * dr : 3 * du);
        }
        if (gain < best.benefit)
            continue;
        if (gain > best.benefit)
            best.num = 0;
        if (!randn(++best.num)) {
            best.a = x;
            best.b = y;
            best.w = pc(w) < pc(k) ? w : k;
            best.benefit = gain;
        }
    }
}
void mutate(Frame &f, int count) {
    for (int i = 0; i < count; i++) {
        eval(f);
        for (int tries = 0; tries < 10; tries++) {
            int x = randn(25), y = randn(25);
            if (x == y)
                continue;
            int w = 1 + randn(510);
            int s = (missing[x] ^ missing[y]) & w;
            if (!legal(x, y, missing[x] ^ s, missing[y] ^ s))
                continue;
            f.swapin(x, y, w);
            break;
        }
    }
}
Score improve(Frame &f, int n, int width) {
    Frame best = f;
    Score value = eval(f);
    int tabu[25][25] = {};
    for (int i = 0; i < n; i++) {
        auto before = eval(f);
        Choice pick;
        for (int j = 0; j < width; j++) {
            int x = nbad ? bad[randn(nbad)] : randn(25);
            int y = (nbad && randn(3) == 0) ? bad[randn(nbad)] : randn(25);
            if (x != y && tabu[x][y] <= i)
                consider(f, x, y, pick);
        }
        if (pick.a < 0)
            continue;
        tabu[pick.a][pick.b] = tabu[pick.b][pick.a] = i + 10;
        f.swapin(pick.a, pick.b, pick.w);
        auto v = eval(f);
        assert(!exact || before.rank() - v.rank() == pick.benefit);
        if (v.rank() <= value.rank()) {
            best = f;
            value = v;
        }
    }
    f = best;
    eval(f);
    return value;
}
// A collision can discard a heuristic candidate. The Python verifier
// uses exact incidence-graph certificates on the emitted survivors.
U key(const Frame &f) {
    U col[25];
    for (int i = 0; i < 25; i++)
        col[i] = mix(1 + rep[i] + 32 * absent[i] + 1024 * pc(missing[i]));
    for (int turn = 0; turn < 3; turn++) {
        U next[25] = {};
        for (int t = 0; t < 9; t++) {
            int left = P;
            while (left) {
                int q = f.g[t][low(left)];
                int v = q ? q : f.gap[t];
                U sum = q ? 1 : 2;
                for (int i = v; i; i &= i - 1)
                    sum += col[low(i)];
                U h = mix(sum);
                for (int i = v; i; i &= i - 1)
                    next[low(i)] += h;
                left ^= v;
            }
        }
        for (int i = 0; i < 25; i++)
            col[i] = mix(col[i] + next[i]);
    }
    U s = 0;
    for (U c : col)
        s += c;
    return s;
}
int distance(const Frame &f, const Frame &base) {
    int d = 0;
    for (int t = 0; t < 9; t++)
        for (int x = 0; x < 25; x++)
            if (f.g[t][x] && f.g[t][x] != base.g[t][x])
                d++;
    return d / 4;
}
// Maximise the number of identical full-group pair scores in their
// respective weeks by greedily swapping whole-season names.
void align(Frame &f, const Frame &src) {
    for (;;) {
        int best = 0, x = -1, y = -1;
        for (int i = 0; i < 25; i++)
            for (int j = 0; j < i; j++) {
                int diff = 0, both = (1 << i) | (1 << j);
                for (int t = 0; t < 9; t++) {
                    const auto &r = f.g[t], &s = src.g[t];
                    int u = (r[i] ^ r[j]) & (s[i] ^ s[j]) & ~both;
                    diff += 2 * pc(u & (r[i] ^ s[i])) - pc(u);
                }
                if (diff > best) {
                    best = diff;
                    x = i;
                    y = j;
                }
            }
        if (!best)
            return;
        f.swapin(x, y, 511);
    }
}
void emit(int gen, Score s, int dist, const Frame &f) {
    printf("%d %d %d %d %d", gen, s.bound, s.dup, s.lost, dist);
    for (int t = 0; t < 9; t++) {
        printf(" %d", f.gap[t]);
        for (int i = 0; i < 25; i++)
            if (f.g[t][i] && low(f.g[t][i]) == i)
                printf(" %d", f.g[t][i]);
    }
    puts("");
    fflush(stdout);
}
struct Entry {
    Frame f;
    Score score;
    int dist;
};
int main(int argc, char **argv) {
    if (argc != 7) {
        fprintf(stderr, "usage: quadpop seed generations parents width changes mode < scores\n");
        return 2;
    }
    rng = atoll(argv[1]);
    int gens = atoi(argv[2]), size = atoi(argv[3]), width = atoi(argv[4]),
        minchange = atoi(argv[5]);
    scoremode = atoi(argv[6]);
    if (!rng || gens < 1 || size < 1 || size > 100000 || width < 1 || minchange < 0 ||
        minchange > 43 || scoremode < 0 || scoremode > 5)
        return 2;
    exact = scoremode >= 3;
    scoremode %= 3;
    Frame src{};
    int input[9][25];
    if (!read_draw(input))
        return 2;
    int fullCount = 0;
    for (int t = 0; t < 9; t++) {
        int r = P;
        for (int i = 0; i < 25; i++) {
            int m = input[t][i] | (1 << i);
            if (pc(m) != 4 || low(m) != i)
                continue;
            bool ok = true;
            for (int j = m; j; j &= j - 1)
                if ((input[t][low(j)] | (j & -j)) != m)
                    ok = false;
            if (ok) {
                fullCount++;
                for (int j = m; j; j &= j - 1)
                    src.g[t][low(j)] = m;
                r ^= m;
            }
        }
        src.gap[t] = r;
        if (pc(r) != 5 && pc(r) != 9 && pc(r) != 13)
            return 2;
        if (pc(r) > 5)
            special |= 1 << t;
    }
    if (fullCount != 43)
        return 2;
    for (int i = 0; i < 512; i++) {
        int h = pc(i) - 2;
        big[i] = h == 0 ? 512 : h > 0 && h <= pc(i & special) ? (i & special) : 0;
    }
    vector<Entry> pop{{src, eval(src), 0}};
    unordered_set<U> seenkeys{key(src)};
    int record = 100;
    for (int j = 0; j < gens; j++) {
        vector<Entry> kids;
        int attempts = 0;
        while (int(kids.size()) < size * 4 && attempts < size * 12) {
            attempts++;
            Frame f = pop[randn(pop.size())].f;
            bool restart = !j || !randn(20);
            if (restart)
                f = src;
            mutate(f, 1 + randn(3) + (restart ? randn(3) : 0));
            auto v = improve(f, 10 + randn(21), width);
            if (exact) {
                align(f, src);
                eval(f);
            }
            int dist = distance(f, src);
            if (dist < minchange || !seenkeys.insert(key(f)).second)
                continue;
            if (v.bound <= (exact ? 15 : 12) || v.bound < record) {
                record = min(record, v.bound);
                emit(j, v, dist, f);
            }
            kids.push_back({f, v, dist});
        }
        if (kids.empty())
            break;
        stable_sort(kids.begin(), kids.end(),
                    [](auto &a, auto &b) { return a.score.rank() < b.score.rank(); });
        fprintf(stderr, "%d %d %zu %d %d %d\n", j, attempts, kids.size(), kids[0].score.bound,
                kids[0].dist, kids[min(size, int(kids.size())) - 1].score.bound);
        kids.resize(min(size, int(kids.size())));
        pop.swap(kids);
    }
}
