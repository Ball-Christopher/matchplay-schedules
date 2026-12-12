// Enumerate all final-lane-exact assignments for the 19 fixed weeks.
// Input: five 20-bit group masks per week. Output: five lane words per line.
#include <array>
#include <cstdint>
#include <iostream>
#include <string>
#include <vector>

constexpr int weeks = 19, lanes = 5;
constexpr unsigned all = (1u << 20) - 1;
unsigned groups[weeks][lanes];

struct Lane {
    std::string word;
    // One bit per group, followed by one per bowler visiting just three times.
    // The 95 + 20 bits fit in two 64-bit words.
    uint64_t low, high;
};

using Options = std::vector<Lane>;
std::array<Options, lanes> candidates;
std::string word(weeks, '0');

void enumerate(int week, unsigned one, unsigned two, unsigned three, unsigned four) {
    // Masks record the bowlers with at least 1, 2, 3, 4 visits on this lane.
    int remaining = weeks - week;
    int missing = __builtin_popcount(all ^ one) + __builtin_popcount(all ^ two)
                + __builtin_popcount(all ^ three);
    if (missing > 4 * remaining) return;
    if (!remaining) {
        Lane lane{word, 0, uint64_t(all ^ four) << 31};
        for (int w = 0; w < weeks; ++w) {
            int bit = w * lanes + word[w] - '0';
            if (bit < 64) lane.low |= uint64_t(1) << bit;
            else lane.high |= uint64_t(1) << (bit - 64);
        }
        candidates[word[0] - '0'].push_back(lane);
        return;
    }
    unsigned required = remaining == 1 ? all ^ three : remaining == 2 ? all ^ two
                      : remaining == 3 ? all ^ one : 0;
    for (int i = 0; i < lanes; ++i) {
        unsigned g = groups[week][i];
        if ((g & four) || (g & required) != required) continue;
        word[week] = '0' + i;
        enumerate(week + 1, one | g, two | (one & g), three | (two & g), four | (three & g));
    }
}

using Lists = std::array<std::vector<const Lane*>, lanes>;
std::array<const Lane*, lanes> selected;

void cover(int depth, const Lists& options) {
    if (depth == lanes) {
        for (auto lane : selected) std::cout << lane->word << ' ';
        std::cout << '\n';
        return;
    }
    Lists next;
    for (auto lane : options[depth]) {
        bool possible = true;
        for (int j = depth + 1; j < lanes; ++j) {
            next[j].clear();
            for (auto other : options[j])
                if (!(lane->low & other->low) && !(lane->high & other->high))
                    next[j].push_back(other);
            if (next[j].empty()) { possible = false; break; }
        }
        if (!possible) continue;
        selected[depth] = lane;
        cover(depth + 1, next);
    }
}

int main() {
    for (auto& week : groups) {
        unsigned seen = 0;
        for (auto& g : week) {
            if (!(std::cin >> g) || __builtin_popcount(g) != 4 || (seen & g)) return 1;
            seen |= g;
        }
        if (seen != all) return 1;
    }
    enumerate(0, 0, 0, 0, 0);
    // Name the lanes by the groups they take in the first input week.
    Lists options;
    for (int i = 0; i < lanes; ++i) {
        std::cerr << candidates[i].size() << " lanes starting with group " << i << '\n';
        for (auto& lane : candidates[i]) options[i].push_back(&lane);
    }
    cover(0, options);
}
