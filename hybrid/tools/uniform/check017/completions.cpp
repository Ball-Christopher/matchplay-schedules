// Retain three published fours weeks. Test all completions with three more
// fours weeks, two trio weeks and one doubles week.
#include <array>
#include <bit>
#include <cstdint>
#include <iostream>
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

int main(int argc, char **argv) {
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
