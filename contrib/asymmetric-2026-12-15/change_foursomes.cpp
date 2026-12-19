// Release exactly k original full foursomes in their original weeks.
// Rebuild all missing groups, allowing both incomplete foursomes in one week.
#include "draw_input.h"
#include "fill_small.h"
#include <algorithm>
#include <cassert>
#include <cstdio>
#include <cstdlib>

using namespace std;
int orig[9][25], saved[9][25], shard, shards;
long long subsets, tests, nodes;
struct Block {
    int t, g;
};
Block seed[43];
// open contains weeks whose full groups are undecided. left is the
// remaining number of slots that can be reserved for incomplete groups.
// In each week, build full groups in increasing order of their player masks.
void fillfull(int k, int open, int left, int budget, int active = -1, int prev = 0) {
    if (!can(budget))
        return;
    nodes++;
    if (!k) {
        special(budget);
        return;
    }
    int t = active;
    if (t < 0) {
        int n = 100;
        EACH(z, open) {
            int i = lo(z), m = 0;
            EACH(p, freew[i]) m += high[lo(p)] > 0;
            if (m < n) {
                t = i;
                n = m;
            }
        }
    }
    assert(t >= 0);
    int r = freew[t], slots = (pc(r) - 5) / 4;
    int rest = open ^ (1 << t);
    if (slots <= left)
        fillfull(k, rest, left - slots, budget);
    int seats = 0;
    EACH(x, r) if (high[lo(x)] > 0) seats |= bit(x);
    EACH(x, seats) EACH(y, x & (x - 1)) EACH(z, y & (y - 1)) EACH(u, z & (z - 1)) {
        int g = bit(x) | bit(y) | bit(z) | bit(u);
        if (g <= prev || orig[t][lo(x)] == g)
            continue;
        Play p;
        int l = budget - p.place(t, 0, 0, g);
        if (l >= 0) {
            EACH(a, g) high[lo(a)]--;
            if (slots == 1)
                fillfull(k - 1, rest, left, l);
            else
                fillfull(k - 1, open, left, l, t, g);
            EACH(a, g) high[lo(a)]++;
        }
        p.pop();
    }
}
void test(int k, unsigned long long skip) {
    if (subsets++ % shards != shard)
        return;
    tests++;
    fill(freew, freew + 9, ALL);
    fill(high, high + 25, 7);
    for (int x = 0; x < 25; x++)
        met[x] = 1 << x;
    for (auto &w : draw)
        fill(w, w + 25, 0);
    int money = limit;
    for (int i = 0; i < 43; i++)
        if (!(skip >> i & 1)) {
            auto [t, g] = seed[i];
            Play p;
            money -= p.place(t, 0, 0, g);
            EACH(z, g) high[lo(z)]--;
        }
    int open = 0;
    for (int t = 0; t < 9; t++)
        if (pc(freew[t]) > 5)
            open |= 1 << t;
    fillfull(k, open, 2, money);
}
void build(int k, int left, int i, unsigned long long s) {
    if (!left) {
        test(k, s);
        return;
    }
    for (int x = i; x <= 43 - left; x++)
        build(k, left - 1, x + 1, s | (1ULL << x));
}
int main(int argc, char **argv) {
    if (argc != 5) {
        fprintf(stderr, "usage: change_foursomes changes target shard shards < scores\n");
        return 2;
    }
    int k = atoi(argv[1]);
    limit = 300 - atoi(argv[2]);
    shard = atoi(argv[3]);
    shards = atoi(argv[4]);
    if (k < 0 || k > 43 || limit < 0 || limit > 300 || shard < 0 || shard >= shards ||
        !read_draw(saved))
        return 2;
    int count = 0;
    for (int t = 0; t < 9; t++)
        for (int x = 0; x < 25; x++) {
            int g = saved[t][x] | (1 << x);
            if (pc(g) != 4 || lo(g) != x)
                continue;
            bool full = true;
            EACH(i, g) if ((saved[t][lo(i)] | bit(i)) != g) full = false;
            if (full) {
                EACH(i, g) orig[t][lo(i)] = g;
                if (count >= 43)
                    return 2;
                seed[count++] = {t, g};
            }
        }
    if (count != 43)
        return 2;
    build(k, k, 0, 0);
    fprintf(stderr, "%d %lld %lld %lld %lld %lld\n", k, tests, nodes, partials, finals, solutions);
}
