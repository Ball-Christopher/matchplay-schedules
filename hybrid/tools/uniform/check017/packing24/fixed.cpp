// The starting two weeks are exchanged or individually fixed.
// Enumerate four further individually fixed weeks.
#include "finish.hpp"
vector<Week> weeks;
int sig[24];
vector<Week> start;
struct Option {
    Group a, b;
};
vector<Option> opts[24];
void extend(const Graph &graph, Group left, Week &w) {
    if (!left) {
        weeks.push_back(w);
        return;
    }
    for (auto [a, b] : opts[countr_zero(left)]) {
        if (((a | b) & left) != (a | b))
            continue;
        bool ok = true;
        for (Group g = a; g; g &= g - 1)
            if (popcount(graph[countr_zero(g)] & a) != 3) {
                ok = false;
                break;
            }
        if (!ok)
            continue;
        w.push_back(a);
        if (a != b)
            w.push_back(b);
        extend(graph, left ^ (a | b), w);
        if (a != b)
            w.pop_back();
        w.pop_back();
    }
}
// One bit per orbit of unused pairs. A fixed week contains either
// the entire orbit or none of it. Test all descending four-cliques.
void check(const Graph &graph) {
    using U = __uint128_t;
    U edge[24][24] = {};
    int n = 0;
    for (int i = 0; i < 24; i++)
        for (int j = 0; j < i; j++)
            if ((graph[i] >> j & 1) && !edge[i][j]) {
                if (n >= 128)
                    abort();
                edge[i][j] = edge[j][i] = edge[sig[i]][sig[j]] = edge[sig[j]][sig[i]] = U(1) << n++;
            }
    vector<U> codes;
    vector<vector<int>> adj;

    for (auto &w : weeks) {
        U mask = 0;
        for (auto g : w)
            for (Group x = g; x; x &= x - 1)
                for (Group y = x & (x - 1); y; y &= y - 1)
                    mask |= edge[countr_zero(x)][countr_zero(y)];
        int i = codes.size();
        codes.push_back(mask);
        adj.emplace_back();
        for (int j = 0; j < i; j++)
            if (!(codes[j] & mask)) {
                adj[i].push_back(j);
                for (int k : adj[j])
                    if (!(codes[k] & mask)) {
                        for (int l : adj[k])
                            if (!(codes[l] & (mask | codes[j]))) {
                                auto prefix = start;
                                for (int t : {i, j, k, l})
                                    prefix.push_back(weeks[t]);
                                test(prefix);
                            }
                    }
            }
    }
}
int main() {
    while (cin >> sig[0]) {
        for (int i = 1; i < 24; i++)
            if (!(cin >> sig[i]))
                return 1;
        for (int i = 0; i < 24; i++)
            if (sig[i] < 0 || sig[i] >= 24 || sig[sig[i]] != i || sig[i] == i)
                return 1;
        start.assign(2, Week(6));
        for (auto &w : start)
            for (auto &g : w)
                if (!(cin >> g))
                    return 1;
        auto graph = remaining(start);
        for (int i = 0; i < 24; i++)
            for (int j = 0; j < 24; j++)
                if (((graph[i] >> j) & 1) != ((graph[sig[i]] >> sig[j]) & 1))
                    return 1;
        for (auto &v : opts)
            v.clear();
        for (int i = 0; i < 24; i++)
            for (int j = 0; j < i; j++)
                for (int k = 0; k < j; k++)
                    for (int l = 0; l < k; l++) {
                        Group a = 1 << i | 1 << j | 1 << k | 1 << l,
                              b = 1 << sig[i] | 1 << sig[j] | 1 << sig[k] | 1 << sig[l];
                        if ((a & b) && a != b)
                            continue;
                        bool ok = true;
                        for (Group g = a; g; g &= g - 1)
                            if (popcount(graph[countr_zero(g)] & a) != 3)
                                ok = false;
                        if (ok)
                            opts[l].push_back({a, b});
                    }
        weeks.clear();
        Week w;
        extend(graph, everyone, w);
        check(graph);
    }
    report();
}
