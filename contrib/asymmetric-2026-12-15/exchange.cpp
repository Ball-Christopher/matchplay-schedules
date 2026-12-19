// Move a chosen subset of players independently each week, retaining the
// scored seat graph. A route is one player's nine seats in the new draw.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <ctime>
#include <iostream>
#include <vector>
using namespace std;
using U = uint64_t;
int bit(int i) { return 1 << i; }
int low(int m) { return __builtin_ctz(m); }
int count(int m) { return __builtin_popcount(m); }
int k, who[8], graph[9][25], external[9][8], level[9][8], budget, part, parts;
U links[9][8];
long long cases, tried, nodes, paths;
struct Route {
    U seats, matches;
    int cost;
};
vector<Route> candidates[8];
Route chosen[8];
// Accumulate repeat scores against the players outside the selected set.
// Store by the first seat, which also fixes the route owner's name.
void routes(int t, int one, int two, int used, int cost, U seats, U meets) {
    if (t == 9) {
        if (one && two) {
            paths++;
            candidates[__builtin_ctzll(seats)].push_back({seats, meets, cost});
        }
        return;
    }
    for (int i = 0; i < k; i++) {
        int d = level[t][i];
        if ((one && d == 1) || (two && d == 2) || (9 - t == 2 - one - two && d == 3))
            continue;
        int newcost = cost + count(used & external[t][i]);
        if (newcost > budget)
            continue;
        routes(t + 1, one + (d == 1), two + (d == 2), used | external[t][i], newcost,
               seats | (U(1) << (t * k + i)), meets | links[t][i]);
    }
}
// Count internal repeats exactly once, when the second route is chosen.
// In the event of an improvement print the source seats, in player order.
bool assemble(int j, U seats, int remain) {
    nodes++;
    if (j == k) {
        cout << k << " " << budget - remain << " |";
        for (int i = 0; i < k; i++)
            cout << " " << who[i];
        cout << " |";
        for (int t = 0; t < 9; t++)
            for (int i = 0; i < k; i++)
                cout << " " << who[__builtin_ctzll(chosen[i].seats >> (k * t))];
        cout << endl;
        return true;
    }
    for (auto &c : candidates[j]) {
        if (c.cost > remain)
            break;
        if (c.seats & seats)
            continue;
        int free = remain - c.cost;
        for (int i = 0; i < j; i++) {
            int n = __builtin_popcountll(c.seats & chosen[i].matches);
            if (n > 1)
                free -= n - 1;
        }
        if (free < 0)
            continue;
        chosen[j] = c;
        if (assemble(j + 1, seats | c.seats, free))
            return true;
    }
    return false;
}
int startcost, used[25], dup[25];
void test(int active) {
    if (cases++ % parts != part)
        return;
    // Every external opponent with more than k matches against these players
    // forces repeats, independently of which of them takes each seat.
    // The variable part of the old score must improve by at least one.
    int cap = -1, extra = 0, internalCount = 0;
    for (int i = 0; i < k; i++) {
        int x = who[i];
        cap += count(dup[x]);
        cap -= count(dup[x] & active & (bit(x) - 1));
    }
    for (int y = 0; y < 25; y++)
        if (!(active & bit(y)))
            extra += max(0, count(used[y] & active) + count(dup[y] & active) - k);
    if (cap < extra)
        return;
    for (int t = 0; t < 9; t++)
        for (int i = 0; i < k; i++) {
            int a = graph[t][who[i]];
            level[t][i] = count(a);
            external[t][i] = a & ~active;
            links[t][i] = 0;
            if (a & active)
                for (int j = 0; j < k; j++)
                    if (a & bit(who[j])) {
                        links[t][i] |= U(1) << (t * k + j);
                        internalCount++;
                    }
        }
    int forced = max(0, internalCount / 2 - k * (k - 1) / 2);
    if (cap < forced + extra)
        return;
    budget = cap - forced;
    tried++;
    for (auto &l : candidates)
        l.clear();
    routes(0, 0, 0, 0, 0, 0, 0);
    int least = 0;
    for (int i = 0; i < k; i++) {
        auto &l = candidates[i];
        if (l.empty())
            return;
        sort(l.begin(), l.end(), [](auto a, auto b) { return a.cost < b.cost; });
        least += l.front().cost;
    }
    if (least > budget)
        return;
    budget = cap;
    if (assemble(0, 0, budget))
        exit(1);
}
void subsets(int i, int start, int active) {
    if (i == k) {
        test(active);
        return;
    }
    for (int x = start; x <= 25 - (k - i); x++) {
        who[i] = x;
        subsets(i + 1, x + 1, active | bit(x));
    }
}
int main(int argc, char **argv) {
    assert(argc == 2 || argc == 4);
    k = atoi(argv[1]);
    assert(k >= 2 && k <= 7);
    part = argc == 4 ? atoi(argv[2]) : 0;
    parts = argc == 4 ? atoi(argv[3]) : 1;
    assert(part >= 0 && part < parts);
    for (auto &w : graph)
        for (int &x : w) {
            cin >> x;
            assert(cin);
        }
    for (int i = 0; i < 25; i++) {
        int one = 0, two = 0;
        for (auto &w : graph) {
            assert(w[i] > 0 && w[i] < bit(25) && count(w[i]) <= 3 && !(w[i] & bit(i)));
            assert(!(dup[i] & w[i]));
            dup[i] |= used[i] & w[i];
            used[i] |= w[i];
            one += count(w[i]) == 1;
            two += count(w[i]) == 2;
            for (int j = 0; j < 25; j++)
                assert(((w[i] >> j) & 1) == ((w[j] >> i) & 1));
        }
        assert(one == 1 && two == 1);
        startcost += count(dup[i]);
    }
    assert(startcost == 18);
    subsets(0, 0, 0);
    cerr << k << " " << cases << " " << tried << " " << paths << " " << nodes << " "
         << double(clock()) / CLOCKS_PER_SEC << endl;
}
