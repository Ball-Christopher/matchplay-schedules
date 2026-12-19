// Fill the vacant seats in frame16.cpp with nine unlabelled routes.
#include <algorithm>
#include <cassert>
#include <cstdlib>
#include <iostream>
#include <vector>
using namespace std;
using U = unsigned long long;
int count(U x) { return __builtin_popcountll(x); }
int first(U x) { return __builtin_ctzll(x); }
int line;
bool batch;
int limit, target, groups[56], tt[8];
// Bit 7*w+i denotes part i in week w. can[k] contains
// precisely those parts with at least k+1 seats still vacant.
U can[4], col[8];
long long nodes[10], found[20];
struct Route {
    U v;
    int cost;
};
vector<Route> pool;
// Unseen opponents plus excess meetings with the 16. Over nine
// routes, this totals twice the cross-set repeats.
int bad(int seen, int total) { return 16 + total - 2 * count(seen); }
void make(int w, U row, int seen, int total, int singles, int doubles) {
    if (total - count(seen) > 2 * limit / 3)
        return;
    if (w == 8) {
        int z = bad(seen, total);
        if (z <= 2 * limit / 3)
            pool.push_back({row, z});
        return;
    }
    for (U t = col[w] & can[0]; t; t &= t - 1) {
        int i = first(t);
        int a = singles + (tt[w] == i && count(groups[i]) <= 1),
            b = doubles + (tt[w] == i && count(groups[i]) == 2);
        if (a + b > 2 || b > 1)
            continue;
        make(w + 1, row | (t & -t), seen | groups[i], total + count(groups[i]), a, b);
    }
}
U route[9];

int weight(U v) {
    int seen = 0, total = 0, a = 0, b = 0;
    for (U t = v; t; t &= t - 1) {
        int i = first(t);
        seen |= groups[i];
        int k = count(groups[i]);
        total += k;
        if (i == tt[i / 7]) {
            a += k <= 1;
            b += k == 2;
        }
    }
    if (a + b > 2 || b > 1)
        return 100;
    return bad(seen, total);
}
// With two players left, each week is forced or offers a swap.
// Canonicalise the final two by mask. Both have to follow route 7.
void endgame(int i, U a, U b, int sum, int mincost, U last) {
    if (i == 8) {
        if (a > b)
            return;
        int ra = weight(a), rb = weight(b);
        if (ra < mincost || rb < mincost || sum + ra + rb > 2 * limit)
            return;
        if ((ra == mincost && a < last) || (rb == mincost && b < last))
            return;
        assert((sum + ra + rb) % 2 == 0);
        int rep = (sum + ra + rb) / 2;
        found[rep]++;
        route[7] = a;
        route[8] = b;
        int distinct = 0;
        for (int j = 1; j < 9; j++)
            for (int k = 0; k < j; k++)
                distinct += !!(route[j] & route[k]);
        if (distinct + 10 < target + rep - 264)
            return;
        if (batch)
            cout << line << " ";
        cout << rep << " " << distinct;
        for (U x : route)
            cout << " " << x;
        cout << "\n";
        return;
    }
    U u = can[0] & col[i];
    U x = u & -u;
    if (x == u)
        endgame(i + 1, a | x, b | x, sum, mincost, last);
    else {
        endgame(i + 1, a | x, b | (u ^ x), sum, mincost, last);
        endgame(i + 1, a | (u ^ x), b | x, sum, mincost, last);
    }
}
// Select the first seven in nondecreasing (weight, mask) order.
// Even the seventh costs at most a third of the total budget.
void rec(int n, int lo, int left) {
    nodes[n]++;
    if (n == 7) {
        endgame(0, 0, 0, 2 * limit - left, pool[lo].cost, pool[lo].v);
        return;
    }
    U forced = 0;
    if (n == 5)
        forced = can[3];
    if (n == 6)
        forced = can[2];
    for (int j = lo; j < int(pool.size()); j++) {
        auto [v, c] = pool[j];
        if (c * (9 - n) > left)
            break;
        if (v & ~can[0] || forced & ~v)
            continue;
        U old[] = {can[0], can[1], can[2], can[3]};
        can[0] ^= v & ~can[1];
        can[1] ^= v & can[1] & ~can[2];
        can[2] ^= v & can[2] & ~can[3];
        can[3] &= ~v;
        route[n] = v;
        rec(n + 1, j, left - c);
        copy(old, old + 4, can);
    }
}
int main(int argc, char **argv) {
    assert(argc == 3 || argc == 4);
    batch = argc == 4;
    limit = atoi(argv[1]);
    target = atoi(argv[2]);
    assert(0 <= limit && limit <= 8 && target >= 292 && target <= 300);
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    while (cin >> ws && !cin.eof()) {
        fill(can, can + 4, 0);
        pool.clear();
        for (int i = 0; i < 8; i++) {
            int a, b;
            cin >> a >> b;
            tt[i] = 7 * i + b;
            for (int j = 0; j < 7; j++) {
                int k = 7 * i + j;
                cin >> groups[k];
                assert(cin);
                int n = 4 - count(groups[k]) - 2 * (j == a) - (j == b);
                assert(n >= 0 && n <= 4);
                for (int h = 0; h < n; h++)
                    can[h] |= 1ULL << k;
                col[i] |= 1ULL << k;
            }
        }
        make(0, 0, 0, 0, 0, 0);
        sort(pool.begin(), pool.end(),
             [](auto a, auto b) { return a.cost != b.cost ? a.cost < b.cost : a.v < b.v; });
        rec(0, 0, 2 * limit);
        line++;
    }
    if (batch)
        cerr << line;
    for (int i = 0; i <= limit; i++)
        cerr << " " << found[i];
    cerr << endl;
}
