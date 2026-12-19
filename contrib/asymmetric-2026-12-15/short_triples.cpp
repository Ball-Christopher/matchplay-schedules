#include <algorithm>
#include <array>
#include <cassert>
#include <cstdio>
#include <cstdlib>
#include <set>
#include <vector>
using namespace std;
int w[56], d[12];
int low(int m) { return __builtin_ctz(m); }
void flip(int x, int y) {
    d[x] ^= 1 << y;
    d[y] ^= 1 << x;
}
using Map = array<int, 12>;
using Week = array<int, 7>;
using Frame = array<Week, 8>;
int K;
vector<Map> perms;
// For K=2 or 3, every triple consumes one singleton week. No
// player has room to be in two triples. Order the triples by column
// of a 3-by-4 array, with final foursomes as rows.
const array<int, 6> fixedweek{17, 34, 260, 520, 1088, 2176};
void init() {
    if (!K) {
        // Every perfect matching has exactly two edges between each pair
        // of final foursomes. Normalise one matching, leaving 48 relabellings.
        array<int, 3> p{0, 1, 2};
        do {
            for (int i = 0; i < 8; i++) {
                Map f;
                int count[3][3] = {};
                for (int g : fixedweek) {
                    int x = low(g), y = low(g & (g - 1)), a = p[x / 4], b = p[y / 4];
                    int k = (a + b - 1) * 2;
                    int swap = (i >> (k / 2)) & 1;
                    auto z = fixedweek[k + (count[a][b]++ ^ swap)];
                    f[x] = low(z & (15 << (4 * a)));
                    f[y] = low(z & (15 << (4 * b)));
                }
                perms.push_back(f);
            }
        } while (next_permutation(p.begin(), p.end()));
        return;
    }

    array<int, 3> r{0, 1, 2};
    do {
        array<int, 4> c{0, 1, 2, 3};
        do {
            for (int h = 0; h < (K == 2 ? 8 : 1); h++) {
                Map f;
                for (int i = 0; i < 12; i++) {
                    int k = i / 4, j = i % 4;
                    int t = j < K ? c[j] : j ^ ((h >> k) & 1);
                    f[i] = 4 * r[k] + t;
                }
                perms.push_back(f);
            }
        } while (next_permutation(c.begin(), c.begin() + K));
    } while (next_permutation(r.begin(), r.end()));
}
bool minimal() {
    Frame base;
    for (int i = 0; i < 8; i++) {
        copy(w + 7 * i, w + 7 * i + 7, base[i].begin());
        sort(base[i].begin(), base[i].end());
    }
    sort(base.begin() + K, base.end());
    for (auto &f : perms) {
        Frame img;
        for (int j = 0; j < 8; j++) {
            int i = j < K ? f[j] % 4 : j;
            for (int h = 0; h < 7; h++) {
                int m = 0;
                for (int t = w[j * 7 + h]; t; t &= t - 1)
                    m |= 1 << f[low(t)];
                img[i][h] = m;
            }
            sort(img[i].begin(), img[i].end());
        }
        sort(img.begin() + K, img.end());
        if (img < base)
            return false;
    }
    return true;
}
long long frames;
// The weeks with no triples are perfect matchings. Sort
// them by the opponent of player zero to remove week permutations.
void matching(int round, int left, int j, int fst) {
    if (!left) {
        if (round == 7) {
            if (K < 4 && !minimal())
                return;
            frames++;

            for (int x : w)
                printf("%d ", x);
            puts("15 240 3840");
            return;
        }
        matching(round + 1, 4095, 0, low(w[round * 7] - 1));
        return;
    }
    int x = low(left);
    for (int t = d[x] & left; t; t &= t - 1) {
        int y = low(t);
        if (j == 0 && y <= fst)
            continue;
        int m = (1 << x) | (1 << y);
        w[7 * round + j] = m;
        flip(x, y);
        matching(round, left ^ m, j + 1, fst);
        flip(x, y);
    }
}
// In each of the other weeks the triple and singletons are fixed.
// Cover the other six people by three remaining edges.
void pairup(int i, int left, int j) {

    if (!left) {
        if (i + 1 == K) {
            matching(K, 4095, 0, -1);
            return;
        }
        pairup(i + 1,
               4095 ^ w[(i + 1) * 7] ^ w[(i + 1) * 7 + 1] ^ w[(i + 1) * 7 + 2] ^ w[(i + 1) * 7 + 3],
               0);
        return;
    }
    int x = low(left);
    for (int t = d[x] & left; t; t &= t - 1) {
        int y = low(t);
        int m = (1 << x) | (1 << y);
        w[7 * i + j + 4] = m;
        flip(x, y);
        pairup(i, left ^ m, j + 1);
        flip(x, y);
    }
}

using Row = array<int, 4>;
using Type = array<Row, 3>;
int id = 0, shard, total;
int quota[4], mask[12];
// If the four triples are disjoint, relabelling the weeks acts
// simultaneously on the columns of players and their singleton weeks.
bool first_singletons() {
    Type a;
    for (int j = 0; j < 4; j++)
        for (int i = 1; i <= 3; i++) {
            int v = low(w[7 * j + i]);
            a[v / 4][v % 4] = j;
        }
    Row perm{0, 1, 2, 3};
    do {
        Type b;
        for (int k = 0; k < 3; k++)
            for (int i = 0; i < 4; i++)
                b[k][perm[i]] = perm[a[k][i]];
        sort(b.begin(), b.end());
        if (b < a)
            return false;
    } while (next_permutation(perm.begin(), perm.end()));
    return true;
}
bool distinct_triples;
// Choose a singleton week for each triple appearance of a player.
// A singleton may only use a week in which they have no triple.
void complete(int j) {
    if (j == 12) {
        if (distinct_triples && !first_singletons())
            return;
        if (id++ % total != shard)
            return;
        pairup(0, 4095 ^ w[0] ^ w[1] ^ w[2] ^ w[3], 0);
        return;
    }
    for (int m = 0; m < (1 << K); m++)
        if (!(m & mask[j]) && __builtin_popcount(m) == __builtin_popcount(mask[j])) {
            bool ok = true;
            for (int t = m; t; t &= t - 1)
                if (quota[low(t)] == 3)
                    ok = false;
            if (!ok)
                continue;
            for (int t = m; t; t &= t - 1) {
                int i = low(t);
                w[7 * i + (++quota[i])] = 1 << j;
            }
            complete(j + 1);
            for (int t = m; t; t &= t - 1)
                --quota[low(t)];
        }
}
Row norm(Row a) {
    int d[4] = {};
    int k = 0;
    for (int &v : a) {
        if (!d[v])
            d[v] = ++k;
        v = d[v] - 1;
    }
    return a;
}
// Each row records which member of a final foursome takes each
// triple place. Normalise player names by first occurrence.
bool reduced(Type a) {
    Row perm{0, 1, 2, 3};
    do {
        Type b;
        for (int k = 0; k < 3; k++)
            for (int i = 0; i < 4; i++)
                b[k][i] = a[k][perm[i]];
        for (auto &r : b)
            r = norm(r);
        sort(b.begin(), b.end());
        if (b < a)
            return false;
    } while (next_permutation(perm.begin(), perm.end()));
    return true;
}
void four(int disjoint) {
    set<Row> all;
    for (int i = 0; i < 256; i++) {
        Row x;
        for (int j = 0; j < 4; j++)
            x[j] = i >> (2 * j) & 3;
        x = norm(x);
        if (*max_element(x.begin(), x.end()) <= 2) {
            bool ok = true;
            for (int j = 0; j < 4; j++)
                if (count(x.begin(), x.end(), j) > 2)
                    ok = false;
            if (ok)
                all.insert(x);
        }
    }
    all.insert({0, 1, 2, 3});
    for (auto a : all)
        for (auto b : all)
            for (auto c : all) {
                if (a > b || b > c || !reduced({a, b, c}) || (a[3] == 3) != disjoint)
                    continue;
                fill(mask, mask + 12, 0);
                for (int i = 0; i < 12; i++)
                    d[i] = 4095 ^ (15 << (4 * (i / 4)));
                bool ok = true;
                for (int j = 0; j < 4; j++) {
                    int x = a[j], y = 4 + b[j], z = 8 + c[j];
                    w[7 * j] = (1 << x) | (1 << y) | (1 << z);
                    for (int h : {x, y, z}) {
                        if ((d[h] & w[7 * j]) != (w[7 * j] ^ (1 << h)))
                            ok = false;
                        d[h] ^= w[7 * j] ^ (1 << h);
                        mask[h] |= 1 << j;
                    }
                }
                if (!ok)
                    continue;
                complete(0);
            }
}
// K gives the number of triple weeks. For K=4, split the run by
// whether all four triples are disjoint (1) or not (0).
int main(int argc, char **argv) {
    assert(argc >= 2);
    K = atoi(argv[1]);
    total = 1;
    if (K == 4) {
        assert(argc == 3 || argc == 5);
        int disjoint = atoi(argv[2]);
        if (argc == 5) {
            shard = atoi(argv[3]);
            total = atoi(argv[4]);
        }
        assert((disjoint == 0 || disjoint == 1) && shard >= 0 && shard < total);
        distinct_triples = disjoint;
        four(disjoint);
    } else {
        assert(argc == 2 && (K == 0 || K == 2 || K == 3));
        init();
        for (int i = 0; i < 12; i++) {
            d[i] = 4095 ^ (15 << (4 * (i / 4)));
            if (i % 4 < K) {
                d[i] ^= (273 << (i % 4)) ^ (1 << i);
                mask[i] = 1 << (i % 4);
            }
        }
        for (int i = 0; i < K; i++)
            w[7 * i] = 273 << i;
        if (K)
            complete(0);
        else {
            for (int j = 0; j < 6; j++) {
                int v = w[j] = fixedweek[j];
                flip(low(v), low(v & (v - 1)));
            }
            matching(1, 4095, 0, 4);
        }
    }
    fprintf(stderr, "%lld cases\n", frames);
}
