#include <algorithm>
#include <cassert>
#include <cstdlib>
#include <iostream>
#include <string>
#include <vector>
// Read a priced six-week prefix from three_weeks.py. A group contains
// three disjoint player masks, indexed by scoring degree. Group kinds
// in order are pair, path, triangle, full, diamond and star or paw.
using namespace std;
constexpr int ALL = (1 << 25) - 1;
int bit(int i) { return 1 << i; }
int low(int v) { return __builtin_ctz(v); }
struct Group {
    int m, one, two, high, k, cost;
    int e[6]{}, n = 0;
};
struct Choice {
    int cost, id;
    bool operator<(const Choice &o) const { return cost < o.cost; }
};
bool allAnswers = false;
vector<Group> opts;
int penalty[625], seen[625], sol[3][7];
vector<Choice> ordered;
struct Stage {
    int one, two, high, required[6], h[25], limit, budget, at;
    int order[25];
    vector<Choice> by[25];
    Stage &next();
    // required already excludes the seven groups chosen at this stage.
    // Remove their degree quotas and remember the newly covered pairs.
    void nextstage(Stage &t, int avail) {
        t.at = at + 1;
        t.one = one;
        t.two = two;
        t.budget = avail;
        copy(required, required + 6, t.required);
        copy(h, h + 25, t.h);
        for (auto i : sol[at]) {
            auto &g = opts[i];
            t.one ^= g.one;
            t.two ^= g.two;
            for (int m = g.high; m; m &= m - 1)
                t.h[low(m)]--;
            for (int j = 0; j < g.n; j++)
                seen[g.e[j]]++;
        }
        t.run();
        for (auto i : sol[at]) {
            auto &g = opts[i];
            for (int j = 0; j < g.n; j++)
                seen[g.e[j]]--;
        }
    }
    // Cover the first available player, using one pair slot (bit 0)
    // and one trio slot (bit 1). Weeks are built one at a time.
    void generate(int mask, int left, int d, int small) {

        if (d == 7) {
            assert(!mask && small == 3);

            if (at == 2) {
                // All the group costs and repeat charges are now paid.
                // Add the discounts for every missing edge left uncovered.
                int miss = 0;
                for (int i : sol[2])
                    for (int j = 0; j < opts[i].n; j++)
                        seen[opts[i].e[j]]++;
                for (int x = 0; x < 25; x++)
                    for (int y = x + 1; y < 25; y++) {
                        int e = 25 * x + y;
                        if (penalty[e] >= 0 && !seen[e])
                            miss += 1000000 - penalty[e];
                    }
                for (int i : sol[2])
                    for (int j = 0; j < opts[i].n; j++)
                        seen[opts[i].e[j]]--;
                if (miss > left)
                    return;

                for (int t = 0; t < 3; t++) {
                    for (int i : sol[t])
                        cout << i << " ";
                    cout << "\n";
                }
                if (allAnswers)
                    return;
                cout << flush;
                exit(0);
            }
            auto &nxt = next();
            nextstage(nxt, budget - (limit - left));
            return;
        }
        if (!mask)
            return;
        int j = 0;
        while (!(bit(order[j]) & mask))
            j++;
        int x = order[j];
        for (auto [c, i] : by[x]) {
            if (c > left)
                break;
            auto &g = opts[i];
            if ((g.m & mask) != g.m || !required[g.k])
                continue;
            int b = g.k == 0 ? 1 : g.k < 3 ? 2 : 0;
            if (small & b)
                continue;
            sol[at][d] = i;
            required[g.k]--;
            generate(mask ^ g.m, left - c, d + 1, small | b);
            required[g.k]++;
        }
    }
    void run() {
        // Charge each remaining week for its own groups and for repeats
        // of scores already taken. These costs sum to at most the budget,
        // so at least one week fits the average. Try each such week next.
        limit = budget / (3 - at);
        high = 0;
        for (int x = 0; x < 25; x++) {
            by[x].clear();
            order[x] = x;
            if (h[x])
                high |= bit(x);
        }
        int n[25] = {};
        for (auto [cost, i] : ordered) {
            if (cost > limit)
                break;
            auto &g = opts[i];
            if ((g.one & ~one) || (g.two & ~two) || (g.high & ~high) || !required[g.k])
                continue;
            int c = g.cost;
            if (at)
                for (int j = 0; j < g.n; j++)
                    if (seen[g.e[j]])
                        c += max(0, penalty[g.e[j]]);
            if (c > limit)
                continue;
            for (int m = g.m; m; m &= m - 1) {
                int x = low(m);
                by[x].push_back({c, i});
                n[x] += 1 + (c <= limit / 4) * 5 + (c <= limit / 8) * 10;
            }
        }
        for (int x = 0; x < 25; x++) {
            if (by[x].empty())
                return;
            sort(by[x].begin(), by[x].end());
        }
        sort(order, order + 25, [&](int x, int y) { return n[x] < n[y]; });
        generate(ALL, limit, 0, 0);
    }
} stage[3];
Stage &Stage::next() { return stage[at + 1]; }
int main(int argc, char **argv) {
    allAnswers = argc == 2 && string(argv[1]) == "--all";
    assert(argc == 1 || allAnswers);
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    auto &s = stage[0];
    cin >> s.budget;
    for (int &i : s.required)
        cin >> i;
    for (int x = 0, v; x < 25; x++) {
        cin >> v;
        s.one |= v << x;
    }
    for (int x = 0, v; x < 25; x++) {
        cin >> v;
        s.two |= v << x;
    }
    for (int &v : s.h)
        cin >> v;
    for (int x = 0; x < 25; x++)
        for (int y = x + 1; y < 25; y++)
            cin >> penalty[x * 25 + y];
    assert(cin);
    Group g{};
    while (cin >> g.cost >> g.k >> g.one >> g.two >> g.high) {
        g.m = g.one | g.two | g.high;
        g.n = 0;
        for (int a = g.m; a; a &= a - 1)
            for (int b = a & (a - 1); b; b &= b - 1) {
                int p = bit(low(a)) | bit(low(b));
                if ((p & g.high) || !g.k || g.k == 2 || (g.k == 1 && (p & g.two)) ||
                    (g.k == 5 && !(p & g.one)))
                    g.e[g.n++] = 25 * low(a) + low(b);
            }
        assert(g.cost >= 0 && g.k >= 0 && g.k < 6);
        ordered.push_back({g.cost, int(opts.size())});
        opts.push_back(g);
    }
    assert(cin.eof());
    sort(ordered.begin(), ordered.end());
    s.run();
    cout << (allAnswers ? "done\n" : "excluded\n");
}
