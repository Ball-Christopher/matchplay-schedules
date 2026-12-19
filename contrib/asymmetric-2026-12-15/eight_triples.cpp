
#include <algorithm>
#include <cassert>
#include <cstdio>
using namespace std;
int w[56], d[12];
int low(int m) { return __builtin_ctz(m); }
void flip(int x, int y) {
    d[x] ^= 1 << y;
    d[y] ^= 1 << x;
}
long long total;
int avail[8];

int available[9][12];
int nperms, L[2048][8], R[2048][12];
// Compare with every symmetry of the eight triples and final
// foursomes. The key for a week is the set of players in pairs,
// then the three pair masks in increasing order.
bool minimal() {
    for (int k = 0; k < nperms; k++) {
        for (int i = 0; i < 8; i++) {
            int j = i;
            int src = L[k][j];
            int p = 0;
            for (int l = 1; l <= 3; l++) {
                int x = w[7 * src + l];

                p |= 1 << R[k][low(x)];
                p |= 1 << R[k][low(x & (x - 1))];
            }
            int u = w[7 * j + 1] | w[7 * j + 2] | w[7 * j + 3];
            if (p < u)
                return false;
            if (p > u)
                break;
            int a[3], b[3];
            for (int l = 0; l < 3; l++) {
                int x = w[7 * src + 1 + l];
                a[l] = (1 << R[k][low(x)]) | (1 << R[k][low(x & (x - 1))]);
                b[l] = w[7 * j + 1 + l];
            }
            sort(a, a + 3);
            sort(b, b + 3);
            int h = 0;
            while (h < 3 && a[h] == b[h])
                h++;
            if (h == 3)
                continue;
            if (a[h] < b[h])
                return false;
            break;
        }
    }
    return true;
}
// Choose three disjoint pairs. All skipped players are singletons.
// A player with more outstanding edges than later available weeks
// must take a pair now.
void rec(int i, int free, int h, int begin) {
    if (i == 8) {
        if (!minimal())
            return;
        for (int x : w)
            printf("%d ", x);
        puts("15 240 3840");
        total++;
        return;
    }
    if (h == 3) {
        int j = 4;
        for (int t = free; t; t &= t - 1) {
            if (__builtin_popcount(d[low(t)]) > available[i + 1][low(t)])
                return;
            w[7 * i + j++] = t & -t;
        }
        rec(i + 1, avail[(i + 1) % 8], 0, 0);
        return;
    }
    for (int a = free & (4095 << begin); a; a &= a - 1) {
        int x = low(a);
        for (int b = d[x] & a; b; b &= b - 1) {
            int y = low(b);
            flip(x, y);
            int v = (1 << x) | (1 << y);
            w[i * 7 + 1 + h] = v;
            rec(i, free ^ v, h + 1, x + 1);
            flip(x, y);
        }
        if (__builtin_popcount(d[x]) > available[i + 1][x])
            break;
    }
}
int main() {
    int q[8];
    while (scanf("%d", q) == 1) {
        for (int i = 1; i < 8; i++)
            if (scanf("%d", q + i) != 1)
                return 1;
        if (scanf("%d", &nperms) != 1)
            return 1;
        assert(nperms >= 0 && nperms <= 2048);
        for (int k = 0; k < nperms; k++) {
            for (int i = 0; i < 8; i++) {
                int p;
                if (scanf("%d", &p) != 1)
                    return 1;
                L[k][p] = i;
            }
            for (int i = 0; i < 12; i++) {
                if (scanf("%d", R[k] + i) != 1)
                    return 1;
                R[k][i] -= 8;
            }
        }
        for (int i = 0; i < 12; i++)
            d[i] = 4095 ^ (15 << (4 * (i / 4)));
        for (int i = 0; i < 8; i++) {
            int v = q[i];
            w[7 * i] = v;
            avail[i] = 4095 ^ v;
            for (int t = v; t; t &= t - 1) {
                assert((d[low(t)] & v) == (v ^ (t & -t)));
                d[low(t)] ^= v ^ (t & -t);
            }
        }
        total = 0;
        for (int i = 7; i >= 0; i--)
            for (int x = 0; x < 12; x++)
                available[i][x] = available[i + 1][x] + (avail[i] >> x & 1);
        rec(0, avail[0], 0, 0);
        fprintf(stderr, "%lld\n", total);
    }
}
