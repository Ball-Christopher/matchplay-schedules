#include <algorithm>

#include <cassert>
#include <cstdio>
#include <cstdlib>
#include <random>

using namespace std;
int w[56], d[12], K;
int low(int m) { return __builtin_ctz(m); }
int pc(int m) { return __builtin_popcount(m); }
void flip(int a, int b) {
    d[a] ^= 1 << b;
    d[b] ^= 1 << a;
}
mt19937 rng;
int avail[9], future[9][12], budget;
// Complete a proposed list of triples in random order within each
// week. Prioritise anyone who cannot afford another singleton.
// The node cap is for sampling only. Success never depends on
// finishing a failed proposal.
bool place(int i, int left, int h) {
    if (--budget <= 0)
        return false;
    if (i == 8)
        return true;
    if (h == (i < K ? 3 : 6)) {
        int j = 4;
        for (int t = left; t; t &= t - 1) {
            if (pc(d[low(t)]) > future[i + 1][low(t)])
                return false;
            w[7 * i + j++] = t & -t;
        }
        return place(i + 1, avail[i + 1], 0);
    }
    int x = -1, cnt = 100;
    bool forced = false;
    for (int a = left; a; a &= a - 1) {
        int v = low(a);
        if (pc(d[v]) > future[i + 1][v]) {
            forced = true;
            if (pc(d[v] & left) < cnt) {
                x = v;
                cnt = pc(d[v] & left);
            }
        }
    }
    int pairs[66], n = 0;
    if (forced) {
        for (int t = d[x] & left; t; t &= t - 1)
            pairs[n++] = (1 << x) | (t & -t);
    } else {
        for (int a = left; a; a &= a - 1)
            for (int t = d[low(a)] & a; t; t &= t - 1)
                pairs[n++] = (a & -a) | (t & -t);
    }
    while (n && budget > 0) {
        int ix = rng() % n;
        int m = pairs[ix];
        pairs[ix] = pairs[--n];
        int a = low(m), b = low(m & (m - 1));
        flip(a, b);
        w[i * 7 + h + (i < K)] = m;
        bool ok = place(i, left ^ m, h + 1);
        flip(a, b);
        if (ok)
            return true;
    }
    return false;
}
// Build triples across the three separate foursomes without a
// repeated edge. Each triple appearance also costs one singleton.
bool make() {
    for (int i = 0; i < 12; i++)
        d[i] = 4095 ^ (15 << (4 * (i / 4)));
    int freq[12] = {};
    for (int i = 0; i < 8; i++) {
        avail[i] = 4095;
        if (i >= K)
            continue;
        int tri[64], n = 0;
        for (int x = 0; x < 4; x++)
            for (int a = d[x] & 240; a; a &= a - 1)
                for (int b = d[x] & d[low(a)] & 3840; b; b &= b - 1)
                    if (freq[x] < K / 2 && freq[low(a)] < K / 2 && freq[low(b)] < K / 2)
                        tri[n++] = (1 << x) | (a & -a) | (b & -b);
        if (!n)
            return false;
        int v = tri[rng() % n];
        avail[i] ^= v;
        w[7 * i] = v;
        for (int a = v; a; a &= a - 1) {
            d[low(a)] ^= v ^ (a & -a);
            freq[low(a)]++;
        }
    }
    for (int i = 7; i >= 0; i--)
        for (int x = 0; x < 12; x++)
            future[i][x] = future[i + 1][x] + (avail[i] >> x & 1);
    return true;
}
int main(int argc, char **argv) {
    assert(argc == 5);
    K = atoi(argv[1]);
    assert(K >= 4 && K <= 8);
    rng.seed(atoi(argv[2]));
    int n = atoi(argv[3]), m = atoi(argv[4]);
    assert(n > 0 && m > 0);
    int attempts = 0;
    while (n) {
        attempts++;
        if (!make())
            continue;
        int good = 0;
        for (int k = 0; k < m * 2 && good < m; k++) {
            budget = 1500;
            if (!place(0, avail[0], 0)) {
                if (!good)
                    break;
                continue;
            }
            good++;
            for (int x : w)
                printf("%d ", x);
            puts("15 240 3840");
        }
        if (good)
            n--;
    }
    fprintf(stderr, "%d\n", attempts);
}
