// Test all seat exchanges with support at most goal. Run every shard.
// See "How many players must move?" in README.md for the completeness argument.
#include "draw_input.h"
#include <algorithm>

#include <cstdio>
#include <cstdlib>

using namespace std;
int pc(int v) { return __builtin_popcount(v); }
int low(int v) { return __builtin_ctz(v); }
int twin[9][25], mat[9][25], rem[9];
constexpr int mask = 0x1ffffff;
int caps[25], goal, limit, part, stride;
long long calls[26], paths[26], tested[26], tries[26];
int sel[26][9];
struct Step {
    int same, k, heavy, light, left, branch;
    int seats[9], reach[10];
    int arr[9][25];
    void solve(int k, int left);
    void route(int t, int need, int seen, int cost, int actual, int common);
} steps[26];
void Step::route(int t, int need, int seen, int cost, int actual, int common) {
    // Even a route that collects every reachable opponent can incur omissions.
    if (cost > branch ||
        cost + 2 * pc(heavy & ~(reach[t] | seen)) + pc(same & ~(reach[t] | seen)) > branch)
        return;
    if (t == 9) {
        // A route equivalent to a single old player belongs to a smaller support.
        if (need || common)
            return;
        paths[k]++;
        int bits[9];
        for (int h = 0; h < 9; h++) {
            int i = sel[k][h];
            bits[h] = 1 << i;
            rem[h] ^= bits[h];
        }
        steps[k - 1].solve(k - 1, left - actual);
        for (int h = 0; h < 9; h++)
            rem[h] |= bits[h];
        return;
    }
    // Among interchangeable seats take only the lowest available index.
    for (int s = seats[t]; s; s &= s - 1) {
        int i = low(s);
        if (twin[t][i] & seats[t] & ((1 << i) - 1))
            continue;
        int d = pc(mat[t][i]), p = (d == 3 ? 0 : d);
        if ((p & need) != p || pc(need ^ p) > 8 - t)
            continue;
        int v = arr[t][i];
        sel[k][t] = i;
        route(t + 1, need ^ p, seen | v, cost + 2 * pc(light & seen & v) + pc(same & seen & v),
              actual + pc(seen & v), common & twin[t][i]);
    }
}
int original;
void Step::solve(int n, int budget) {
    if (budget < 0)
        return;
    calls[n]++;
    k = n;
    left = budget;
    heavy = light = 0;
    int tot[25] = {}, in = 0;
    // Fixed players retain their names. Label assigned routes by their first seat.
    int owner[9][25] = {};
    for (int t = 0; t < 9; t++) {
        for (int v = mask ^ original; v; v &= v - 1)
            owner[t][low(v)] = v & -v;
        for (int j = pc(original); j > n; j--)
            owner[t][sel[j][t]] = 1 << sel[j][0];
        seats[t] = rem[t];
        for (int v = rem[t]; v; v &= v - 1) {
            int i = low(v), z = mat[t][i], m = 0;
            in += pc(z & rem[t]);
            for (int b = z & ~rem[t]; b; b &= b - 1) {
                int y = owner[t][low(b)];
                m |= y;
                tot[low(y)]++;
            }
            arr[t][i] = m;
        }
    }
    // tot[y] counts remaining edges to y. Internal edges were counted twice.
    int eq = 0;
    int floor = max(0, (in - n * (n - 1)) / 2);
    for (int y = 0; y < 25; y++) {
        if (tot[y] == k)
            eq |= 1 << y;
        if (tot[y] > k) {
            heavy |= 1 << y;
            floor += tot[y] - k;
        } else
            light |= 1 << y;
    }
    if (left < floor)
        return;
    if (n == 0) {
        printf("success %d %d\n", original, left);
        for (int j = 1; j <= pc(original); j++) {
            for (int i : sel[j])
                printf(" %d", i);
            puts("");
        }
        exit(0);
    }
    tries[k]++;
    // At least one remaining route pays no more than the average excess.
    branch = 2 * (left - floor) / n;
    light &= ~eq;
    same = eq;
    reach[9] = 0;
    for (int t = 8; t >= 0; t--) {
        reach[t] = reach[t + 1];
        for (int s = seats[t]; s; s &= s - 1)
            reach[t] |= arr[t][low(s)];
    }
    route(0, 3, 0, 0, 0, original);
}
void test(int a, int n) {
    static long long index[26];
    if (index[n]++ % stride != part)
        return;
    tested[n]++;
    int cost = 0;
    for (int b = mask ^ a; b; b &= b - 1)
        cost += pc(caps[low(b)] & ~a);
    if (cost / 2 > limit)
        return;
    original = a;
    fill(rem, rem + 9, a);
    steps[n].solve(n, limit - cost / 2);
}
void build(int n, int l, int f, int a) {
    if (!l) {
        test(a, n);
        return;
    }
    for (int i = f; i <= 25 - l; i++)
        build(n, l - 1, i + 1, a | (1 << i));
}
int main(int argc, char **argv) {
    if (argc != 5) {
        fprintf(stderr, "usage: exchange_routes max_players min_pairs shard shards < scores\n");
        return 2;
    }
    goal = atoi(argv[1]);
    limit = 300 - atoi(argv[2]);
    part = atoi(argv[3]);
    stride = atoi(argv[4]);
    if (goal < 2 || goal > 25 || part < 0 || part >= stride || limit < 0 || limit > 300 ||
        !read_draw(mat))
        return 2;
    for (int t = 0; t < 9; t++)
        for (int i = 0; i < 25; i++)
            for (int j = 0; j < 25; j++)
                if ((mat[t][i] & ~(1 << j)) == (mat[t][j] & ~(1 << i)))
                    twin[t][i] |= 1 << j;
    for (int i = 0; i < 25; i++) {
        int done = 0;
        for (auto &w : mat) {
            if (caps[i] & w[i]) {
                fprintf(stderr, "seed pair occurs more than twice\n");
                return 2;
            }
            caps[i] |= w[i] & done;
            done |= w[i];
        }
    }
    int repeats = 0;
    for (int c : caps)
        repeats += pc(c);
    if (repeats <= 2 * limit) {
        puts("seed meets target");
        return 0;
    }
    for (int n = 2; n <= goal; n++)
        build(n, n, 0, 0);
    fprintf(stderr, "k subsets nodes viable routes\n");
    for (int i = 2; i <= goal; i++)
        fprintf(stderr, "%d %lld %lld %lld %lld\n", i, tested[i], calls[i], tries[i], paths[i]);
}
