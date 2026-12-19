// Read seeds26.py masks. Develop two more weeks into six, leaving 36
// unplayed pairs among the movers and one pair between the fixed players.
#include <algorithm>
#include <array>
#include <cassert>
#include <ctime>
#include <iostream>
#include <map>
#include <vector>
using namespace std;
using B = __uint128_t;
const int ALL = (1 << 26) - 1;
int bit(int x) { return 1 << x; }
int low(int m) { return __builtin_ctz(m); }
int rot(int x, int i) { return x >= 24 ? x : x / 3 * 3 + (x + i) % 3; }
B edge[26][26], fixedEdges, ban;
int n;
// All 324 edges other than the fixed pair have orbit length three.
void init() {
    for (int x = 0; x < 24; x++)
        for (int y = x + 1; y < 26; y++)
            if (!edge[x][y]) {
                B b = B(1) << n++;
                if (y >= 24)
                    fixedEdges |= b;
                for (int h = 0; h < 3; h++) {
                    int a = rot(x, h), z = rot(y, h);
                    edge[a][z] = edge[z][a] = b;
                }
            }
    assert(n == 108);
}
B edges(int m, bool strict = true) {
    B b = 0;
    for (int a = m; a; a &= a - 1)
        for (int c = a & (a - 1); c; c &= c - 1) {
            B v = edge[low(a)][low(c)];
            if (!v || (strict && (b & v)))
                return 0;
            b |= v;
        }
    return b;
}
struct Row {
    int m;
    B e;
};
struct Start {
    array<int, 6> w;
    B e;
};
array<int, 10> seed;
vector<Row> groups[26];
map<B, vector<Start>> by;
int starter[2] = {bit(12) | bit(15), bit(18) | bit(21)};
Start a;
long long counta, countb, pairs;
int h;
void extend(int left, B taken, int step) {
    if (!left) {
        a.e = taken;
        // Each fixed player meets all 24 movers in eight weeks. Look up the
        // complementary fixed-player edge orbits before testing mover clashes.
        if (!h) {
            by[taken & fixedEdges].push_back(a);
            counta++;
        } else {
            countb++;
            B key = fixedEdges & ~(taken | ban);
            auto it = by.find(key);
            if (it == by.end())
                return;
            for (auto &b : it->second)
                if (!(b.e & taken)) {
                    pairs++;
                    for (auto m : seed)
                        cout << m << ' ';
                    for (auto m : b.w)
                        cout << m << ' ';
                    for (int j = 0; j < 6; j++)
                        cout << a.w[j] << (j == 5 ? "" : " ");
                    cout << '\n';
                }
        }
        return;
    }
    // After seating the fixed players, cover the first remaining mover.
    int i = (step == 0 ? 24 : step == 1 ? 25 : low(left));
    if (step == 5) {
        B e = edges(left);
        if (e && !(e & (taken | ban))) {
            a.w[step] = left;
            extend(0, taken | e, step + 1);
        }
        return;
    }
    for (auto &g : groups[i])
        if (!(g.m & ~left) && !(g.e & taken)) {
            a.w[step] = g.m;
            extend(left ^ g.m, taken | g.e, step + 1);
        }
}
int main() {
    init();
    int idx = 0;
    long long one = 0, two = 0, total = 0;
    while (cin >> seed[0]) {
        for (int i = 1; i < 10; i++)
            cin >> seed[i];
        assert(cin);
        by.clear();
        counta = countb = pairs = 0;
        ban = 0;
        for (int g : seed)
            ban |= edges(g, false);
        for (int i = 0; i < 24; i += 6)
            ban |= edge[i][i + 3];
        assert(__builtin_popcountll(ban) + __builtin_popcountll(ban >> 64) == 24);
        for (h = 0; h < 2; h++) {
            for (auto &g : groups)
                g.clear();
            for (int i = 0; i < 23; i++)
                for (int j = i + 1; j < 24; j++)
                    for (int k = j + 1; k < 25; k++)
                        for (int l = k + 1; l < 26; l++) {
                            int m = bit(i) | bit(j) | bit(k) | bit(l);
                            if (m & starter[h])
                                continue;
                            B b = edges(m);
                            if (b && !(b & ban))
                                groups[l >= 24 ? l : i].push_back({m, b});
                        }
            extend(ALL ^ starter[h], 0, 0);
            cerr << idx << ' ' << h << ' ' << counta << ' ' << countb << ' ' << pairs << ' '
                 << double(clock()) / CLOCKS_PER_SEC << endl;
        }
        one += counta;
        two += countb;
        total += pairs;
        idx++;
    }
    cerr << "Total " << idx << " " << one << " " << two << " " << total << endl;
}
