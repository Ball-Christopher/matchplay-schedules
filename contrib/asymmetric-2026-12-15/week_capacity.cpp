#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <sstream>
#include <string>
#include <vector>
using namespace std;
using U = uint64_t;
int low(int m) { return __builtin_ctz(m); }
int bit(int m) { return 1 << m; }
int count(int m) { return __builtin_popcount(m); }
constexpr int ALL = (1 << 25) - 1;
int adj[25], quad[43];
U ok[43];
struct Week {
    U blocks;
    int one, two, cost;
};
vector<Week> options;
long long histogram[9], inputs[2], numweeks[2], totalweeks[2], witnesses[2];
int fixedCount;
// Try all scores on the remaining five players. Even a triangle
// may be scored as a path with any one of its three centres.
void check(int left, U groups) {
    int n = options.size();
    for (int a = left; a; a &= a - 1) {
        int x = low(a);
        for (int b = (a & (a - 1)) & adj[x]; b; b &= b - 1) {
            int y = low(b), pair = bit(x) | bit(y);
            int triple = left ^ pair;
            for (int c = triple; c; c &= c - 1) {
                int z = low(c), ends = triple ^ bit(z);
                if ((adj[z] & ends) != ends)
                    continue;
                options.push_back({groups, pair | ends, bit(z), 1});
                if (c == triple && count(adj[low(ends)] & ends)) {
                    options.push_back({groups, pair, triple, 0});
                }
            }
        }
    }
    if ((int)options.size() > n)
        numweeks[fixedCount == 4]++;
}
// Add full groups in increasing order until five have been chosen.
void generate(U choices, U used, int players, int depth) {
    if (!depth) {
        check(ALL ^ players, used);
        return;
    }
    while (choices) {
        int i = __builtin_ctzll(choices);
        choices &= choices - 1;
        generate(choices & ok[i], used | (U(1) << i), players | quad[i], depth - 1);
    }
}
int best;
// The only conflicts enforced between weeks are reusing a full group,
// exceeding three paths, and spending an individual low appearance twice.
void dfs(int j, int n, U blocks, int one, int two, int cost) {
    best = max(best, n);
    if (best == 7)
        return;
    for (int i = j; i < (int)options.size(); i++) {
        auto &w = options[i];
        if (w.blocks & blocks || w.one & one || w.two & two || w.cost + cost > 3)
            continue;
        dfs(i + 1, n + 1, blocks | w.blocks, one | w.one, two | w.two, cost + w.cost);
        if (best == 7)
            return;
    }
}
int main(int argc, char **argv) {
    assert(argc <= 2);
    bool releases = argc > 1 && string(argv[1]) == "--releases";
    assert(releases || argc == 1);
    string row;
    while (getline(cin, row)) {
        istringstream s(row);
        s >> fixedCount;
        if (releases) {
            fixedCount = 0;
            for (int &g : quad)
                s >> g;
        } else {
            assert(fixedCount == 1 || fixedCount == 4);
            for (int i = 0; i < 10; i++) {
                int m;
                s >> m;
                for (int k = 0; k < 3; k++) {
                    int r = 0;
                    for (int j = m; j; j &= j - 1) {
                        int x = low(j);
                        r |= bit(x >= 25 - fixedCount ? x : x / 3 * 3 + (x + k) % 3);
                    }
                    quad[i * 3 + k] = r;
                }
            }
            for (int i = 30; i < 43; i++)
                s >> quad[i];
        }
        assert(s);
        int spare;
        assert(!(s >> spare));
        for (int i = 0; i < 25; i++)
            adj[i] = ALL ^ bit(i);
        for (int i = 0; i < 43; i++) {
            int g = quad[i];
            assert(count(g) == 4);
            for (int a = g; a; a &= a - 1) {
                int x = low(a);
                assert((adj[x] & g) == (g ^ bit(x)));
                adj[x] ^= g ^ bit(x);
            }
            ok[i] = 0;
            for (int j = i + 1; j < 43; j++)
                if (!(quad[j] & g))
                    ok[i] |= U(1) << j;
        }
        options.clear();
        generate((U(1) << 43) - 1, 0, 0, 5);
        int key = !releases && fixedCount == 4;
        inputs[key]++;
        totalweeks[key] += options.size();
        best = 0;
        dfs(0, 0, 0, 0, 0, 0);
        histogram[best]++;
        if (best == 7)
            witnesses[key]++;
        if (best >= 2 || releases)
            cout << best << " " << row << "\n";
    }
    for (int i = 0; i < (releases ? 1 : 2); i++)
        cerr << (releases ? "trial" : (i ? "fixed 4" : "fixed 1"))
             << " cases " << inputs[i] << " weeks " << numweeks[i] << " options " << totalweeks[i]
             << " pass " << witnesses[i] << endl;
    for (auto n : histogram)
        cerr << n << ' ';
    cerr << endl;
    return histogram[7] ? 1 : 0;
}
