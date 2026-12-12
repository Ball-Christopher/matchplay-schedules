// Exact-cover certificate check for the published eight-week 24-bowler design.
#include <array>
#include <bit>
#include <cstdint>
#include <iostream>
#include <limits>
#include <vector>

using Players = std::uint32_t;
using Columns = std::uint64_t;
using namespace std;

constexpr int player_count = 24;
constexpr int group_count = 42;
array<array<Players, 6>, 7> weeks;
array<Players, 8> trios;
vector<unsigned char> possible(1u << player_count);
array<vector<Columns>, 50> options;

// At most one foursome from each week can use this lane pair.
// At a leaf, append its trio and mark all players visiting exactly once.
void lane_visitors(int week, Players once, Players multiple) {
    if (week == 7) {
        for (int lane = 0; lane < 8; ++lane) {
            Players exactly_once = (once ^ trios[lane]) & ~multiple;
            possible[exactly_once] |= 1u << lane;
        }
        return;
    }
    lane_visitors(week + 1, once, multiple);
    for (Players group : weeks[week]) {
        lane_visitors(week + 1, (once ^ group) & ~multiple, multiple | (once & group));
    }
}

// Each option covers one lane column and the week/group columns it takes.
void lane_options(int week, Players target, Players seen, Columns columns) {
    if (week == 7) {
        if (seen == target) {
            for (Columns bits = columns; bits; bits &= bits - 1)
                options[countr_zero(bits)].push_back(columns);
        }
        return;
    }
    lane_options(week + 1, target, seen, columns);
    for (int g = 0; g < 6; ++g) {
        Players added = weeks[week][g] & target;
        if (added && !(added & seen))
            lane_options(week + 1, target, seen | added, columns | (1ULL << (6 * week + g)));
    }
}

bool cover(Columns left) {
    if (!left) return true;
    size_t fewest = numeric_limits<size_t>::max();
    int branch = -1;
    for (Columns bits = left; bits; bits &= bits - 1) {
        int col = countr_zero(bits);
        size_t n = 0;
        for (Columns option : options[col])
            if (!(option & ~left) && ++n >= fewest) break;
        if (!n) return false;
        if (n < fewest) {
            fewest = n;
            branch = col;
            if (n == 1) break;
        }
    }
    for (Columns option : options[branch])
        if (!(option & ~left) && cover(left ^ option)) return true;
    return false;
}

bool feasible(Players target) {
    if (possible[target] != 255) return false;
    for (auto &list : options) list.clear();
    Columns needed = 255ULL << group_count;
    for (int w = 0; w < 7; ++w)
        for (int g = 0; g < 6; ++g)
            if (weeks[w][g] & target) needed |= 1ULL << (6 * w + g);
    for (int lane = 0; lane < 8; ++lane)
        lane_options(0, target, trios[lane] & target, 1ULL << (group_count + lane));
    // Groups disjoint from the target can use any remaining lanes of their week.
    return cover(needed);
}

Players shift(Players set) {
    Players result = set & (7u << 21);
    for (int origin : {0, 7, 14}) {
        Players row = (set >> origin) & 127u;
        result |= (((row << 1) & 127u) | (row >> 6)) << origin;
    }
    return result;
}

void prepare_lanes() {
    lane_visitors(0, 0, 0);
    // Downward closure: possible[target] lists lanes that can cover every
    // target player exactly once, irrespective of visits by other players.
    for (size_t bit = 1; bit < possible.size(); bit *= 2)
        for (size_t base = 0; base < possible.size(); base += 2 * bit)
            for (size_t i = base; i < base + bit; ++i) possible[i] |= possible[i + bit];
}

#ifndef CHECK017_NO_MAIN
int main() {
    for (auto &week : weeks)
        for (auto &group : week) cin >> group;
    for (auto &trio : trios) cin >> trio;
    Players control;
    if (!(cin >> control)) return 1;

    prepare_lanes();
    if (!feasible(control)) {
        cerr << "Positive control failed\n";
        return 1;
    }
    int checked = 0;
    for (Players set = 0; set < possible.size(); ++set) {
        if (popcount(set) != 13 || possible[set] != 255) continue;
        Players translated = shift(set);
        while (translated > set) translated = shift(translated);
        if (translated < set) continue;
        ++checked;
        if (feasible(set)) {
            cerr << "Found a feasible 13-player set: " << set << '\n';
            return 1;
        }
    }
    cout << popcount(control) << " exact feasible; 13 exact impossible (" << checked
         << " surviving target sets up to translation).\n";
}
#endif
