#include <algorithm>
#include <array>
#include <cassert>
#include <cstdio>
#include <cstdlib>

using namespace std;
using Week = array<int, 7>;
Week f[8], h[8];
int setid[8], d[12];
int pc(int x) { return __builtin_popcount(x); }
int low(int x) { return __builtin_ctz(x); }
void toggle(int g) {
    for (int v = g; v; v &= v - 1)
        d[low(v)] ^= g ^ (v & -v);
}
long long cnt;
int K;
// d is the graph of still uncovered pairs. For each new week, take
// the smallest unused player and try all cliques through them. Order
// weeks by the first edge. The final week is forced by its components.
void gen(int k, int left, int ng, int least, int first) {
    if (!left) {
        if (k == K - 1) {
            for (int j = 0; j < 8; j++)
                for (int x : h[j])
                    printf("%d ", x);
            puts("15 240 3840");
            cnt++;
        } else
            gen(k + 1, 4095, 0, first, -1);
        return;
    }
    int v = low(left), b = 1 << v;
    int avail = d[v] & left;
    auto pick = [&](int g) {
        int e = first;
        if (e == -1 && g != b) {
            e = v * 12 + low(g - b);
            if (e <= least)
                return;
        }
        if (pc(d[v]) - (pc(g) - 1) > 2 * (K - k - 1))
            return;
        auto &part = h[setid[k]][ng];
        part = g;
        toggle(g);
        gen(k, left ^ g, ng + 1, least, e);
        toggle(g);
        part = 0;
    };
    if (ng == 7 || pc(left) > 3 * (7 - ng))
        return;
    if (k == K - 1) {
        if (d[v] != avail || pc(avail) > 2)
            return;
        for (int t = avail; t; t &= t - 1)
            if (d[low(t)] != ((b | avail) ^ (t & -t)))
                return;
        pick(b | avail);
        return;
    }
    pick(b);
    for (int u = avail; u; u &= u - 1) {
        int w = u & -u;
        pick(b | w);
        for (int t = d[low(w)] & u; t; t &= t - 1)
            pick(b | w | (t & -t));
    }
}
int main(int argc, char **argv) {
    assert(argc == 2);
    K = atoi(argv[1]);
    assert(K >= 2 && K <= 4);
    while (scanf("%d", &f[0][0]) == 1) {
        for (int i = 1; i < 56; i++)
            if (scanf("%d", &f[i / 7][i % 7]) != 1)
                return 1;
        int tmp;
        for (int i = 0; i < 3; i++)
            if (scanf("%d", &tmp) != 1 || tmp != (15 << (i * 4)))
                return 1;
        cnt = 0;
        for (int mask = 0; mask < 256; mask++)
            if (pc(mask) == K) {
                fill(d, d + 12, 0);
                int k = 0;
                for (int i = 0; i < 8; i++)
                    if (mask >> i & 1) {
                        setid[k++] = i;
                        h[i].fill(0);
                        for (int g : f[i])
                            toggle(g);
                    } else
                        h[i] = f[i];
                gen(0, 4095, 0, -1, -1);
            }
        fprintf(stderr, "%lld\n", cnt);
    }
}
