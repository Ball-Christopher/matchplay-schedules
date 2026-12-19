// Generate two four-week developments of seven nonempty parts on 16 players.
#include <algorithm>
#include <cassert>
#include <cstdio>
#include <cstdlib>
#include <unordered_map>
#include <vector>
using namespace std;

int pc(int m) { return __builtin_popcount(m); }
int low(int m) { return __builtin_ctz(m); }
int bit(int i) { return 1 << i; }
// Kind zero is the Klein four group. For the cyclic cases 1 to 3,
// kind minus one pairs of rows supply mixed final foursomes.
int kind;
int moveby(int x, int i) { return kind ? (x & ~3) | ((x + i) & 3) : x ^ i; }
int shift(int m, int i) {
    int n = 0;
    for (; m; m &= m - 1)
        n |= bit(moveby(low(m), i));
    return n;
}
int endq[4], orbit[16][16], cost[65536];
vector<int> group[16];
int full = 65535;
// Number the 24 edge orbits outside the final four foursomes.
// Each starting part must use each orbit at most once.
void init() {
    for (int i = 0; i < 4; i++)
        endq[i] = 15 << (4 * i);
    for (int i = 0; i < kind - 1; i++) {
        endq[2 * i] = 85 << (8 * i);
        endq[2 * i + 1] = 170 << (8 * i);
    }
    for (auto &row : orbit)
        fill(row, row + 16, -2);
    int k = 0;
    for (int u : endq)
        for (int a = u; a; a &= a - 1)
            for (int b = u; b; b &= b - 1)
                orbit[low(a)][low(b)] = -1;
    for (int x = 0; x < 16; x++)
        for (int y = x + 1; y < 16; y++)
            if (orbit[x][y] == -2) {
                for (int h = 0; h < 4; h++) {
                    int a = moveby(x, h), b = moveby(y, h);
                    assert(orbit[a][b] == -2);
                    orbit[a][b] = orbit[b][a] = k;
                }
                k++;
            }
    assert(k == 24);
    for (int m = 1; m <= full; m++) {
        if (pc(m) > 4)
            continue;
        bool ok = true;
        for (int a = m; a; a &= a - 1)
            for (int b = a & (a - 1); b; b &= b - 1) {
                int k = orbit[low(a)][low(b)];
                if (k < 0 || cost[m] & bit(k))
                    ok = false;
                else
                    cost[m] |= bit(k);
            }
        if (ok)
            group[low(m)].push_back(m);
    }
}
struct Week {
    unsigned short g[7];
};
Week row;
bool canonical() {
    for (int k = 1; k < 4; k++) {
        int other[7];
        for (int i = 0; i < 7; i++)
            other[i] = shift(row.g[i], k);
        sort(other, other + 7, [](int a, int b) { return low(a) < low(b); });
        if (lexicographical_compare(other, other + 7, row.g, row.g + 7))
            return false;
    }
    return true;
}
long long seen[14], pairs[14];
unordered_map<int, vector<Week>> by;
const int ALL = (1 << 24) - 1;
int groups[8][7];
long long checked, passed;
int pairIndex[8];
// First each player must be in exactly one pair. Then allow
// singleton, double or triple parts for the physical trios.
bool trios(int j, int mask, bool singleton) {
    if (j == 8)
        return !mask && singleton;
    for (int i = 0; i < 7; i++) {
        int m = groups[j][i];
        if (i == pairIndex[j] || (mask & m) != m || pc(m) == 4)
            continue;
        if (trios(j + 1, mask ^ m, singleton || pc(m) == 1))
            return true;
    }
    return false;
}
bool choose(int j, int mask) {
    if (j == 8)
        return trios(0, full, false);
    for (int i = 0; i < 7; i++) {
        int m = groups[j][i];
        if (pc(m) != 2 || (mask & m) != m)
            continue;
        pairIndex[j] = i;
        if (choose(j + 1, mask ^ m))
            return true;
    }
    return false;
}
bool alive(Week a, Week b) {
    for (int i = 0; i < 8; i++) {
        Week w = i < 4 ? a : b;
        for (int j = 0; j < 7; j++)
            groups[i][j] = shift(w.g[j], i % 4);
    }
    return choose(0, full);
}
void store(int used, int singles) {
    int p = pc(used);
    if (p < 11 || p > 13 || !canonical())
        return;
    seen[p]++;
    if (p < 12 || (p == 12 && !singles)) {
        by[used].push_back(row);
        return;
    }
    if (p == 12 || p == 13) {
        auto it = by.find(ALL ^ used);
        if (it == by.end())
            return;
        pairs[p] += it->second.size();
        for (auto r : it->second) {
            checked++;
            if (!alive(r, row))
                continue;
            passed++;
            printf("%d", kind);
            for (int g : r.g)
                printf(" %d", g);
            for (int g : row.g)
                printf(" %d", g);
            for (int g : endq)
                printf(" %d", g);
            puts("");
        }
    }
}
// Eleven and thirteen edges must be paired. For twelve plus
// twelve, one starting week must have a singleton for a path.
// Visit weeks without a singleton first so both orders are covered.
int phase;
void build(int i, int left, int used, int singles, int npairs) {
    if (i == 7) {
        if (left || !npairs)
            return;
        int p = pc(used);
        bool later = p == 13 || (p == 12 && singles);
        if (later != phase)
            return;
        store(used, singles);
        if (p == 12 && singles && canonical())
            by[used].push_back(row);
        return;
    }
    int n = pc(left);
    if (n < 7 - i || n > 4 * (7 - i) || pc(used) > 13)
        return;
    for (int g : group[low(left)]) {
        if ((g & left) != g || cost[g] & used)
            continue;
        row.g[i] = g;
        build(i + 1, left ^ g, used | cost[g], singles + (pc(g) == 1), npairs + (pc(g) == 2));
    }
}
int main(int argc, char **argv) {
    assert(argc == 2);
    kind = atoi(argv[1]);
    assert(kind >= 0 && kind <= 3);
    init();
    build(0, 65535, 0, 0, 0);
    phase = 1;
    build(0, 65535, 0, 0, 0);
    fprintf(stderr, "%d %lld %lld %lld pairs %lld %lld checked %lld passed %lld\n", kind, seen[11],
            seen[12], seen[13], pairs[12], pairs[13], checked, passed);
}
