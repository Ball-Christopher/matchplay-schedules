// Enumerate four disjoint starting groups, each with six distinct
// pair orbits of length eight and no pair orbit shared between groups.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdio>
#include <cstdlib>
#include <vector>
using namespace std;
typedef unsigned long long U;
int tag[24][24];
int type;
int mul(int x, int y) {
    if (type == 0)
        return (x + y) & 7;
    int a = x & 3, b = y & 3;
    if (type == 1)
        return (x ^ y) ^ ((a * b && (a - b + 3) % 3 != 2) ? 4 : 0);
    if (type == 2)
        return ((a + b) & 3) | ((x ^ y) & 4);
    if (type == 3)
        return ((a + ((x & 4) ? 4 - b : b)) & 3) | ((x ^ y) & 4);
    return x ^ y;
}
struct Block {
    int m;
    U e;
};
vector<Block> options[24];
int n, starter[4], all;
long long total;
U flags;
U edges(int m) {
    U e = 0;
    for (int a = m; a; a &= a - 1)
        for (int b = a & (a - 1); b; b &= b - 1)
            e |= 1ULL << tag[__builtin_ctz(a)][__builtin_ctz(b)];
    return e;
}
void setup() {
    for (auto &r : tag)
        fill(r, r + 24, -1);
    flags = 0;
    n = 0;
    for (int i = 0; i < 24; i++)
        for (int j = i + 1; j < 24; j++)
            if (tag[i][j] < 0) {
                int len = 0;
                for (int h = 0; h < 8; h++) {
                    int a = i / 8 * 8 + mul(h, i % 8), b = j / 8 * 8 + mul(h, j % 8);
                    len += tag[a][b] < 0;
                    tag[a][b] = tag[b][a] = n;
                }
                if (len == 4)
                    flags |= 1ULL << n;
                n++;
            }
    for (int a = 0; a < 24; a++) {
        options[a].clear();
        for (int b = a + 1; b < 24; b++)
            for (int c = b + 1; c < 24; c++)
                for (int d = c + 1; d < 24; d++) {
                    int m = (1 << a) | (1 << b) | (1 << c) | (1 << d);
                    U e = edges(m);
                    if (!(e & flags) && __builtin_popcountll(e) == 6)
                        options[a].push_back({m, e});
                }
    }
}

void rec(int d, int left, U used) {

    if (d == 4) {
        total++;
        // Pairs forced to wait for week nine, in units of four.
        U miss = (((1ULL << n) - 1) ^ used) & ~edges(all);
        int cost = __builtin_popcountll(miss) * 2 - __builtin_popcountll(miss & flags);

        printf("%d %d %d %d %d %d %d\n", type, all, cost, starter[0], starter[1], starter[2],
               starter[3]);
        return;
    }
    int i = __builtin_ctz(left);
    for (auto [m, e] : options[i]) {
        if ((m & left) != m || e & used)
            continue;
        starter[d] = m;
        rec(d + 1, left ^ m, used | e);
    }
}
int main(int argc, char **argv) {
    assert(argc == 2);
    type = atoi(argv[1]);
    assert(type >= 0 && type < 5);
    setup();
    // Right translations commute with the left action on each row.
    // Sort the three hole masks by size, then value. Every row needs
    // a hole since nobody can have eight full foursomes.
    vector<int> a[9];
    for (int m = 1; m < 256; m++) {
        bool ok = true;
        for (int h = 0; h < 8; h++) {
            int b = 0;
            for (int i = 0; i < 8; i++)
                if (m >> i & 1)
                    b |= 1 << mul(i, h);
            if (b < m)
                ok = false;
        }
        if (ok)
            a[__builtin_popcount(m)].push_back(m);
    }
    for (int i = 1; i <= 2; i++)
        for (int j = i; 2 * j <= 8 - i; j++)
            for (int x : a[i])
                for (int y : a[j])
                    for (int z : a[8 - i - j]) {
                        if ((i == j && y < x) || (j == 8 - i - j && z < y))
                            continue;
                        all = x | (y << 8) | (z << 16);
                        rec(0, 16777215 ^ all, 0);
                    }
    fprintf(stderr, "type %d total %lld\n", type, total);
}
