// Rebuild full foursomes, allowing them all to move to arbitrary weeks.
// See README.md, "Reassigning every week". Input from trial_quads.py.
#include "fill_small.h"
#include <bitset>
#include <cstdint>
#include <cstdlib>
#include <vector>
using U = uint64_t;
constexpr U ALLQ = (U(1) << 43) - 1;
int first(U u) { return __builtin_ctzll(u); }
#define GROUPS(z, mask) for (U z = (mask); z; z &= z - 1)
int g[43], seed[43], shard, shards;
U together[43], week[9];
long long subsets, tests, packs, rows, arrangements;
struct Choice {
    U q;
    int cost;
};
vector<Choice> choices;
// A triangle can drop one edge to make a path. Price the cheapest
// pair and path on the spare five players without regard to roles.
int rowcost(int free) {
    int best = 3;
    EACH(x, free) EACH(y, x & (x - 1)) {
        int r = free ^ bit(x) ^ bit(y);
        int a = lo(r);
        r &= r - 1;
        int b = lo(r), c = lo(r & (r - 1));
        int used = ((met[a] >> b) & 1) + ((met[a] >> c) & 1) + ((met[b] >> c) & 1);
        best = min(best, ((met[lo(x)] >> lo(y)) & 1) + max(0, used - 1));
        if (!best)
            return 0;
    }
    return best;
}
void generate(U left, U chosen, int n, int free, int budget) {
    GROUPS(z, left) {
        int i = first(z);
        U h = chosen | (U(1) << i);
        int f = free ^ g[i];
        if (n == 1) {
            int cost = rowcost(f);
            if (cost <= budget)
                choices.push_back({h, cost});
        } else {
            U opts = (z & (z - 1)) & together[i];
            if (__builtin_popcountll(opts) >= n - 1)
                generate(opts, h, n - 1, f, budget);
        }
    }
}
int money;
void test() {
    arrangements++;
    for (int t = 0; t < 9; t++) {
        freew[t] = ALL;
        GROUPS(z, week[t]) freew[t] ^= g[first(z)];
    }
    if (!can(money))
        return;
    for (int t = 0; t < 9; t++) {
        fill(draw[t], draw[t] + 25, 0);
        GROUPS(z, week[t]) {
            int m = g[first(z)];
            EACH(x, m) draw[t][lo(x)] = m ^ bit(x);
        }
    }
    special(money);
}
void divide(U left, U a, U b, int m1, int m2, int k) {
    if (!left) {
        if (!k) {
            week[7] = a;
            week[8] = b;
            test();
        }
        return;
    }
    int i = first(left), v = g[i];
    U h = left & -left;
    if (k && !(m1 & v))
        divide(left ^ h, a | h, b, m1 | v, m2, k - 1);
    if (__builtin_popcountll(left) > k && !(m2 & v))
        divide(left ^ h, a, b | h, m1, m2 | v, k);
}
void combine(U free, int depth, int start, int budget) {
    if (depth == 7) {
        // Either the two incomplete groups are in separate weeks, or one week
        // holds both and the eighth ordinary week is last in our chosen order.
        int i = first(free);
        divide(free & (free - 1), free & -free, 0, g[i], 0, 3);
        for (int j = start; j < int(choices.size()); j++) {
            auto [v, c] = choices[j];
            if ((free & v) != v || c > budget)
                continue;
            int m = 0;
            bool valid = true;
            GROUPS(z, free ^ v) {
                int s = g[first(z)];
                if (s & m)
                    valid = false;
                m |= s;
            }
            if (valid) {
                week[7] = v;
                week[8] = free ^ v;
                test();
            }
        }
        return;
    }
    for (int j = start; j <= int(choices.size()) - (7 - depth); j++) {
        auto [v, c] = choices[j];
        if ((free & v) != v || c > budget)
            continue;
        week[depth] = v;
        combine(free ^ v, depth + 1, j + 1, budget - c);
    }
}
long long feasible;
// The two high seats in a diamond must meet each other and both meet
// two other players. Misses must balance repeats at every vertex.
bool screen(int budget) {
    int h = 0, bad = 0;
    for (int i = 0; i < 25; i++) {
        if (high[i])
            h |= 1 << i;
        if (pc(met[i]) < 22 - 3 * high[i])
            bad |= 1 << i;
    }
    bool match = false;
    EACH(x, h) EACH(y, x & (x - 1)) {
        int i = lo(x), j = lo(y);
        int score = (met[i] >> j) & 1;
        int room = pc(ALL & ~(met[i] | met[j]));
        if (score + max(0, 2 - room) <= budget)
            match = true;
    }
    if (!match)
        return false;
    // Each deficit among current repeaters must be paired with an omission
    // outside that set. A further repeat supplies at most two such endpoints.
    int deficit = 0;
    EACH(x, bad) {
        int i = lo(x);
        int r = 22 - 3 * high[i] - pc(met[i]);
        deficit += max(0, r - pc(bad & ~met[i]));
    }
    return deficit <= 2 * budget;
}
void record(int budget) {
    packs++;
    if (!screen(budget))
        return;
    feasible++;
    money = budget;
    for (int i = 0; i < 43; i++) {
        U r = 0;
        for (int j = i + 1; j < 43; j++)
            if (!(g[i] & g[j]))
                r |= U(1) << j;
        together[i] = r;
    }
    choices.clear();
    generate(ALLQ, 0, 5, ALL, budget);
    rows += choices.size();
    if (choices.size() >= 7)
        combine(ALLQ, 0, 0, budget);
}
int add(int m, int old[4]) {
    int cost = 0, k = 0;
    EACH(x, m) {
        int i = lo(x);
        high[i]--;
        old[k++] = met[i];
        cost += pc((m ^ bit(x)) & met[i]);
        met[i] |= m;
    }
    return cost / 2;
}
void undo(int m, int old[4]) {
    int k = 0;
    EACH(x, m) {
        high[lo(x)]++;
        met[lo(x)] = old[k++];
    }
}
int reserved[25];
bitset<1 << 25> omitted;

// Choose a player with few fresh opponents in the remaining pool. Either
// reserve all their remaining high roles for the partial groups or take
// the next full group through them, in increasing order of masks.
void choose(int n, int free, int budget, int spare, int active = -1, int prev = 0) {
    if (!n) {
        for (int i = 0; i < 25; i++)
            high[i] += reserved[i];
        record(budget);
        for (int i = 0; i < 25; i++)
            high[i] -= reserved[i];
        return;
    }
    // The last group leaves exactly three high roles for the partial groups.
    // If it contains the current pivot it must still obey the ordering.
    if (n == 1) {
        if (pc(free) < 4)
            return;
        EACH(a, free) {
            int y = lo(a);
            int free2 = a & (a - 1);
            EACH(b, budget ? free2 : free2 & ~met[y]) {
                int z = lo(b);
                int l = budget - ((met[y] >> z) & 1);
                int v = met[y] | met[z], free3 = b & (b - 1);
                EACH(c, l ? free3 : free3 & ~v) {
                    int i = lo(c);
                    int left = l - ((met[y] >> i) & 1) - ((met[z] >> i) & 1);
                    if (left < 0)
                        continue;
                    int r = c & (c - 1);
                    if (!left)
                        r &= ~(v | met[i]);
                    EACH(d, r) {
                        int t = lo(d), m = bit(a) | bit(b) | bit(c) | bit(d);
                        if (active >= 0 && (m >> active & 1) && m <= prev)
                            continue;
                        int cost = ((met[y] >> t) & 1) + ((met[z] >> t) & 1) + ((met[i] >> t) & 1);
                        if (cost > left || omitted[m])
                            continue;
                        int old[4];
                        int paid = add(m, old);
                        g[42] = m;
                        choose(0, 0, budget - paid, 0);
                        undo(m, old);
                    }
                }
            }
        }
        return;
    }
    int x = active;
    if (x < 0) {
        int largest = -1;
        EACH(j, free) {
            int i = lo(j), value = pc(met[i] & free);
            if (value > largest)
                largest = value, x = i;
        }
    }
    if (high[x] <= spare) {
        reserved[x] = high[x];
        high[x] = 0;
        choose(n, free ^ (1 << x), budget, spare - reserved[x]);
        high[x] = reserved[x];
        reserved[x] = 0;
    }
    int others = free ^ (1 << x);
    if (!budget)
        others &= ~met[x];
    EACH(a, others) {
        int y = lo(a);
        int l = budget - ((met[x] >> y) & 1);
        if (l < 0)
            continue;
        int v = met[x] | met[y];
        int q = a & (a - 1);
        if (!l)
            q &= ~v;
        EACH(b, q) {
            int z = lo(b);
            int left = l - ((met[x] >> z) & 1) - ((met[y] >> z) & 1);
            if (left < 0)
                continue;
            int r = b & (b - 1);
            if (!left)
                r &= ~(v | met[z]);
            EACH(c, r) {
                int t = lo(c);
                int m = (1 << x) | bit(a) | bit(b) | bit(c);
                if (m <= prev)
                    continue;
                int cost = ((met[x] >> t) & 1) + ((met[y] >> t) & 1) + ((met[z] >> t) & 1);
                if (cost > left || omitted[m])
                    continue;
                int old[4];
                int paid = add(m, old);
                assert(budget - paid == left - cost);
                int f = free;
                EACH(j, m) if (!high[lo(j)]) f ^= bit(j);
                g[43 - n] = m;
                if (high[x])
                    choose(n - 1, f, budget - paid, spare, x, m);
                else
                    choose(n - 1, f, budget - paid, spare);
                undo(m, old);
            }
        }
    }
}
void tryset(U dropped, int k) {
    if (subsets++ % shards != shard)
        return;
    tests++;
    fill(high, high + 25, 7);
    for (int i = 0; i < 25; i++)
        met[i] = 1 << i;
    int budget = limit, j = 0;
    GROUPS(z, ALLQ ^ dropped) {
        int old[4];
        int v = seed[first(z)];
        g[j++] = v;
        budget -= add(v, old);
    }
    if (budget < 0)
        return;
    int f = 0;
    for (int i = 0; i < 25; i++)
        if (high[i])
            f |= 1 << i;
    choose(k, f, budget, 3);
}
void build(int n, int left, int start, U dropped) {
    if (!left) {
        tryset(dropped, n);
        return;
    }
    for (int i = start; i <= 43 - left; i++)
        build(n, left - 1, i + 1, dropped | (U(1) << i));
}
int main(int argc, char **argv) {
    if (argc != 5) {
        fprintf(stderr, "usage: repack groups_changed target shard shards < masks\n");
        return 2;
    }
    int k = atoi(argv[1]);
    limit = 300 - atoi(argv[2]);
    shard = atoi(argv[3]);
    shards = atoi(argv[4]);
    if (k < 0 || k > 43 || limit < 0 || (limit > 6) || shard < 0 ||
        shard >= shards)
        return 2;
    for (int &m : seed)
        if (scanf("%d", &m) != 1 || m < 0 || m > ALL || pc(m) != 4)
            return 2;
    sort(seed, seed + 43);
    for (int m : seed)
        omitted.set(m);
    int spent[25] = {};
    for (int m : seed)
        EACH(i, m) if (++spent[lo(i)] > 7) return 2;
    if (adjacent_find(seed, seed + 43) != seed + 43)
        return 2;
    build(k, k, 0, 0);
    fprintf(stderr, "%d %lld %lld %lld %lld %lld %lld %lld %lld\n", k, tests, packs, feasible, rows,
            arrangements, partials, finals, solutions);
}
