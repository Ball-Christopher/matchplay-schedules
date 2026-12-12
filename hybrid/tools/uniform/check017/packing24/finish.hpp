// Unrestricted completions, including an independent recount of 0/1/7 controls.
#pragma once
#define COMPLETIONS_NO_MAIN
#include "../completions.cpp"
#include <algorithm>
#include <cstdlib>
#include <stdexcept>

uint64_t tested = 0, six = 0, seven = 0, controls = 0;

void finish(Graph graph, vector<Week> &prefix, const Week &previous = {}) {
    if (prefix.size() == 6) {
        ++six;
        if (completes(graph, 0, 2, {}))
            throw runtime_error("1/2/6 completion");
    }
    Week week;
    auto accept = [&](const Week &next) {
        if (next <= previous)
            return false;
        Graph rest = remove_week(graph, next);
        prefix.push_back(next);
        if (prefix.size() == 7) {
            ++seven;
            if (has_even_leave(rest))
                throw runtime_error("2/0/7 completion");
            // In a 2-regular graph, a triangle partition is an exact trio finish.
            if (resolve(rest, 0, 1, 0, prefix)) {
                if (!valid_season(prefix, 0, 1, 7))
                    throw runtime_error("invalid control");
                ++controls;
                prefix.pop_back();
            }
        } else
            finish(rest, prefix, next);
        prefix.pop_back();
        return false;
    };
    partitions(graph, 4, everyone, week, accept);
}

Graph remaining(const vector<Week> &prefix) {
    auto graph = complete_graph();
    for (auto &week : prefix) {
        Group seen = 0;
        for (auto g : week) {
            if ((seen & g) || (g & ~everyone) || popcount(g) != 4)
                throw runtime_error("bad foursome");
            seen |= g;
            for (Group h = g; h; h &= h - 1)
                if (popcount(graph[countr_zero(h)] & g) != 3)
                    throw runtime_error("repeated pair");
        }
        if (seen != everyone)
            throw runtime_error("incomplete week");
        graph = remove_week(graph, week);
    }
    return graph;
}
void test(vector<Week> prefix) {
    ++tested;
    finish(remaining(prefix), prefix);
}
void report() {
    cout << tested << " starts, " << six << " six-week packings, " << seven
         << " seven-week packings, " << controls << " 0/1/7 controls; no 1/2/6 or 2/0/7.\n";
}
