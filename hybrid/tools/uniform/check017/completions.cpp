// Retain three published fours weeks. Test all completions with three more
// fours weeks, two trio weeks and one doubles week.
#include <array>
#include <bit>
#include <cstdint>
#include <iostream>
#include <string>
#include <string_view>
#include <vector>

using namespace std;
using Group = uint32_t;
using Week = vector<Group>;
using Graph = array<Group, 24>;
constexpr Group everyone = (1u << 24) - 1;

Graph remove_week(Graph graph, const Week &week) {
    for (Group group : week)
        for (Group bits = group; bits; bits &= bits - 1)
            graph[countr_zero(bits)] &= ~group;
    return graph;
}

// Build a partition in canonical order. Group the least unused player with
// an increasing list of neighbours, checking every edge of the clique.
template<class Callback>
bool partitions(const Graph &graph, int size, Group left, Week &week, Callback &accept) {
    if (!left) return accept(week);
    int a = countr_zero(left);
    for (Group bs = graph[a] & left; bs; bs &= bs - 1) {
        int b = countr_zero(bs);
        for (Group cs = (bs & (bs - 1)) & graph[b]; cs; cs &= cs - 1) {
            int c = countr_zero(cs);
            Group trio = (1u << a) | (1u << b) | (1u << c);
            if (size == 3) {
                week.push_back(trio);
                if (partitions(graph, size, left ^ trio, week, accept)) return true;
                week.pop_back();
            } else {
                for (Group ds = (cs & (cs - 1)) & graph[c]; ds; ds &= ds - 1) {
                    Group four = trio | (ds & -ds);
                    week.push_back(four);
                    if (partitions(graph, size, left ^ four, week, accept)) return true;
                    week.pop_back();
                }
            }
        }
    }
    return false;
}

uint64_t packings = 0, first_trio_factors = 0;

bool completes(const Graph &graph, int fours, int trios, const Week &previous_four) {
    if (!fours && trios == 2) ++packings;
    if (!trios) {
        // The remaining edges must form the doubles week.
        for (Group neighbours : graph)
            if (popcount(neighbours) != 1) return false;
        return true;
    }
    Week week;
    auto accept = [&](const Week &next) {
        if (fours) {
            if (next <= previous_four) return false;
            return completes(remove_week(graph, next), fours - 1, trios, next);
        }
        if (trios == 2) ++first_trio_factors;
        return completes(remove_week(graph, next), 0, trios - 1, {});
    };
    return partitions(graph, fours ? 4 : 3, everyone, week, accept);
}

// After seven clash-free fours weeks the leave is 2-regular. An even
// cycle can be split into two matchings by alternating its edges.
bool has_even_leave(const Graph &graph) {
    Group unseen = everyone;
    while (unseen) {
        Group reached = unseen & -unseen, pending = reached;
        while (pending) {
            int vertex = countr_zero(pending);
            pending &= pending - 1;
            Group fresh = graph[vertex] & ~reached;
            reached |= fresh;
            pending |= fresh;
        }
        if (popcount(reached) % 2) return false;
        unseen &= ~reached;
    }
    return true;
}

bool catalogue_completion(const Graph &graph, int fours, const Week &previous) {
    if (!fours && completes(graph, 0, 2, {})) {
        cerr << "Found a one-doubles, two-trios completion\n";
        return true;
    }
    Week week;
    auto accept = [&](const Week &next) {
        if (next <= previous) return false;
        Graph rest = remove_week(graph, next);
        if (fours) return catalogue_completion(rest, fours - 1, next);
        if (!has_even_leave(rest)) return false;
        cerr << "Found a seven-fours packing with an even-cycle leave\n";
        return true;
    };
    return partitions(graph, 4, everyone, week, accept);
}

Graph complete_graph() {
    Graph graph;
    for (int p = 0; p < 24; ++p) graph[p] = everyone ^ (1u << p);
    return graph;
}

int catalogue() {
    int count;
    if (!(cin >> count)) return 1;
    for (int i = 0; i < count; ++i) {
        Graph graph = complete_graph();
        for (int w = 0; w < 3; ++w) {
            Week week(6);
            for (Group &g : week) if (!(cin >> g)) return 1;
            graph = remove_week(graph, week);
        }
        if (catalogue_completion(graph, 3, {})) {
            cerr << "Retained triple " << i + 1 << " admits a completion\n";
            return 1;
        }
    }
    cout << count << " retained triples; neither target mix has a completion.\n";
    return 0;
}

// Resolve this graph into the specified uniform weeks. Equal-size weeks
// have a unique increasing order, removing week permutations from the search.
bool resolve(const Graph &graph, int fours, int trios, int doubles,
             vector<Week> &weeks, const Week &previous = {}) {
    if (!fours && !trios) {
        for (Group neighbours : graph)
            if (popcount(neighbours) != doubles) return false;
        if (!doubles) return true;
        if (doubles == 2 && !has_even_leave(graph)) return false;
        // Alternate the two matchings around each even cycle. For one
        // matching the same walk stops immediately after its first edge.
        vector<Week> matchings(doubles);
        Group unseen = everyone;
        while (unseen) {
            int p = countr_zero(unseen), prev = -1, color = 0;
            do {
                unseen &= ~(1u << p);
                Group next = graph[p];
                if (prev >= 0) next &= ~(1u << prev);
                if (!next) break;
                int q = countr_zero(next);
                matchings[color].push_back((1u << p) | (1u << q));
                prev = p;
                p = q;
                color ^= 1;
            } while (unseen & (1u << p));
        }
        weeks.insert(weeks.end(), matchings.begin(), matchings.end());
        return true;
    }
    Week week;
    auto accept = [&](const Week &next) {
        if (next <= previous) return false;
        weeks.push_back(next);
        bool same_size = fours > 1 || (!fours && trios > 1);
        if (resolve(remove_week(graph, next), fours - (fours > 0),
                    trios - (fours == 0), doubles, weeks, same_size ? next : Week{}))
            return true;
        weeks.pop_back();
        return false;
    };
    return partitions(graph, fours ? 4 : 3, everyone, week, accept);
}

bool valid_season(const vector<Week> &weeks, int doubles, int trios, int fours) {
    // Independently recount every player's appearances and opponents.
    Graph unmet = complete_graph();
    array<int, 5> counts{};
    for (const Week &w : weeks) {
        Group seen = 0;
        int size = popcount(w.front());
        for (Group b : w) {
            if ((b & seen) || popcount(b) != size) return false;
            seen |= b;
            for (Group bits = b; bits; bits &= bits - 1) {
                int p = countr_zero(bits);
                Group opponents = b ^ (1u << p);
                if ((unmet[p] & opponents) != opponents) return false;
                unmet[p] ^= opponents;
            }
        }
        if (seen != everyone) return false;
        ++counts[size];
    }
    return unmet == Graph{} && counts == array{0, 0, doubles, trios, fours};
}

int transitive(int keep) {
    if (keep != 3 && keep != 4) return 1;
    int total = 0, resolved = 0, hybrid = 0, even = 0, control = 0;
    string line;
    while (cin >> line) {
        if (line.size() != 47 || line.front() != 'W') return 1;
        Graph graph{}, rest = complete_graph();
        int bit = 0;
        for (int j = 1; j < 24; ++j) {
            for (int i = 0; i < j; ++i, ++bit) {
                int value = line[1 + bit / 6] - 63;
                if (value < 0 || value >= 64) return 1;
                if (value & (32 >> (bit % 6))) {
                    graph[i] |= 1u << j;
                    graph[j] |= 1u << i;
                }
            }
        }
        for (int i = 0; i < 24; ++i) {
            if (popcount(graph[i]) != 3 * keep) return 1;
            rest[i] ^= graph[i];
        }
        ++total;
        vector<Week> core;
        if (!resolve(graph, keep, 0, 0, core)) continue;
        ++resolved;
        for (auto [doubles, trios, fours] : {array{1, 2, 6}, array{2, 0, 7}, array{0, 1, 7}}) {
            vector<Week> weeks = core;
            if (!resolve(rest, fours - keep, trios, doubles, weeks)) continue;
            if (!valid_season(weeks, doubles, trios, fours)) return 1;
            if (!doubles) { ++control; continue; }
            if (doubles == 1) ++hybrid;
            else ++even;
            cout << "Witness for " << doubles << '/' << trios << '/' << fours << ' ' << line << '\n';
            for (const Week &w : weeks) {
                for (Group b : w) cout << b << ' ';
                cout << '\n';
            }
        }
    }
    cout << keep << " fours weeks: " << total << " graphs, " << resolved
         << " resolvable, " << hybrid << " completed 1/2/6; completed 2/0/7=" << even
         << ", completed 0/1/7=" << control << '\n';
    int expected = keep == 3 ? 1473 : 2064;
    return total == expected && control > 0 ? 0 : 1;
}

#ifndef COMPLETIONS_NO_MAIN
int main(int argc, char **argv) {
    if (argc == 3 && string_view(argv[1]) == "--transitive") return transitive(stoi(argv[2]));
    if (argc == 2 && string_view(argv[1]) == "--catalogue") return catalogue();
    array<Week, 7> published;
    for (Week &week : published) {
        week.resize(6);
        for (Group &group : week)
            if (!(cin >> group)) return 1;
    }
    for (unsigned keep = 0; keep < 128; ++keep) {
        if (popcount(keep) != 3) continue;
        Graph graph = complete_graph();
        for (int w = 0; w < 7; ++w)
            if ((keep >> w) & 1u) graph = remove_week(graph, published[w]);
        if (completes(graph, 3, 2, {})) {
            cerr << "Found a completion for retained-week mask " << keep << '\n';
            return 1;
        }
    }
    if (!first_trio_factors) return 1;
    cout << "35 retained triples, " << packings << " six-week packings counted across them, "
         << first_trio_factors << " choices of first trio week, no disjoint second trio week.\n";
}
#endif
