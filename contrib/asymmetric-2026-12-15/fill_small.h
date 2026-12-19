// Complete the remaining seats after all 43 full groups are placed.
// The searches use one translation unit each.
#pragma once
#include <algorithm>
#include <cassert>
#include <cstdio>
using namespace std;
constexpr int ALL = (1 << 25) - 1;
int pc(int a) { return __builtin_popcount(a); }
int bit(int a) { return a & -a; }
int lo(int a) { return __builtin_ctz(a); }
#define EACH(x, v) for (int x = (v); x; x &= x - 1)
int draw[9][25];
int freew[9], high[25], met[25], limit;
long long partials, finals, solutions;
// Track the scored graph and the opponents already met by each player.
// a, b, c are the masks of players with one, two, three scores in this group.
struct Play {
    int t, g, old[4];
    int place(int w, int a, int b, int c) {
        t = w;
        g = a | b | c;
        int loss = 0, j = 0;
        EACH(v, g) {
            int x = lo(v), i = bit(v);
            int m = c;
            if (i & c)
                m = g;
            else if (i & b) {
                if (!c)
                    m = a ? a : b; // Path centre or triangle.
                else if (pc(c) == 1)
                    m |= b; // Paw. In the diamond only the high pair is scored against.
            } else if (!c)
                m = b ? b : a; // Path endpoint or pair.
            m &= ~i;
            assert(pc(m) == ((i & c) ? 3 : (i & b) ? 2 : 1));
            assert(!draw[t][x] && (freew[t] & i));
            draw[t][x] = m;
            old[j++] = met[x];
            loss += pc(m & met[x]);
            met[x] |= m;
        }
        assert(!(loss & 1));
        freew[t] ^= g;
        return loss / 2;
    }
    void pop() {
        int j = 0;
        EACH(v, g) {
            int x = lo(v);
            met[x] = old[j++];
            draw[t][x] = 0;
        }
        freew[t] ^= g;
    }
};
// Count scores already used by subtracting the remaining high and low
// roles. Each player must eventually miss as many opponents as they repeat.
bool can(int budget, int one = ALL, int two = ALL) {
    if (budget < 0)
        return false;
    int cost = 0;
    for (int i = 0; i < 25; i++) {
        int reach = met[i];
        for (int w : freew)
            if (w & (1 << i))
                reach |= w;
        int given = 24 - 3 * high[i] - ((one >> i) & 1) - 2 * ((two >> i) & 1);
        cost += max(given + 1 - pc(met[i]), 25 - pc(reach));
        if (cost > 2 * limit)
            return false;
    }
    return true;
}
void small(int todo, int one, int two, int paths, int budget) {
    if (!todo) {
        assert(!one && !two && !paths);
        solutions++;
        printf("%d\n", 300 - limit + budget);
        for (auto &w : draw) {
            for (int v : w)
                printf("%d ", v);
            puts("");
        }
        fflush(stdout);
        return;
    }
    int best = 100, t = -1;
    EACH(z, todo) {
        int i = lo(z), r = freew[i], f = pc(r & ~two), q = pc(r & one);
        if (q < 2 || f > 4 || (!paths && f > 2))
            return;
        int n = q - f;
        if (n < best) {
            best = n;
            t = i;
        }
    }
    int r = freew[t];
    EACH(x, r & one) EACH(y, x & (x - 1)) {
        int a = bit(x) | bit(y), b = r ^ a;
        if (pc(b & ~two) > 2)
            continue;
        Play p, q;
        int l = budget - p.place(t, a, 0, 0);
        if (l >= 0) {
            if (!(b & ~two) && paths < pc(todo)) {
                int left = l - q.place(t, 0, b, 0);
                if (left >= 0)
                    small(todo ^ (1 << t), one ^ a, two ^ b, paths, left);
                q.pop();
            }
            if (paths)
                EACH(z, b & two) {
                    int c = bit(z);
                    if ((b ^ c) & ~one)
                        continue;
                    int left = l - q.place(t, b ^ c, c, 0);
                    if (left >= 0)
                        small(todo ^ (1 << t), one ^ a ^ (b ^ c), two ^ c, paths - 1, left);
                    q.pop();
                }
        }
        p.pop();
    }
}
// The diamond consumes two high appearances. The remaining appearance
// is the centre of either a star or a paw. It can be the same person as
// a high diamond player if the incomplete groups occur in different weeks.
void special(int budget, int todo = 511, int one = ALL, int two = ALL, int used = 0) {
    partials++;
    int h = 0;
    for (int i = 0; i < 25; i++)
        if (high[i])
            h |= 1 << i;
    for (int t = 0; t < 9; t++)
        if (pc(freew[t]) > 5) {
            EACH(x, h & freew[t]) EACH(y, x & (x - 1)) {
                int c = bit(x) | bit(y);
                int center = h;
                EACH(z, c) if (high[lo(z)] == 1) center ^= bit(z);
                assert(pc(center) == 1);
                EACH(u, freew[t] ^ c) EACH(v, u & (u - 1)) {
                    int b = bit(u) | bit(v);
                    if (b & ~two)
                        continue;
                    Play p;
                    int l = budget - p.place(t, 0, b, c);
                    if (l >= 0) {
                        for (int j = 0; j < 9; j++)
                            if (pc(freew[j]) > 5 && (freew[j] & center)) {
                                EACH(i1, freew[j] ^ center)
                                EACH(i2, i1 & (i1 - 1)) EACH(i3, i2 & (i2 - 1)) {
                                    int m = bit(i1) | bit(i2) | bit(i3);
                                    Play q;
                                    int left = l - q.place(j, m, 0, center);
                                    if (left >= 0 && used <= 2 && !(m & ~one)) {
                                        finals++;
                                        small(todo, one ^ m, two ^ b, 2 - used, left);
                                    }
                                    q.pop();
                                    EACH(i, m) {
                                        int a = bit(i), d = m ^ a;
                                        if ((a & ~one) || (d & (b | ~two)))
                                            continue;
                                        left = l - q.place(j, a, d, center);
                                        if (left >= 0) {
                                            finals++;
                                            small(todo, one ^ a, two ^ b ^ d, 3 - used, left);
                                        }
                                        q.pop();
                                    }
                                }
                            }
                    }
                    p.pop();
                }
            }
        }
}
