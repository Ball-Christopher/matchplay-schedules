// Enumerate the possible eleven groups on one lane, then cover all groups with ten lanes.
#include <array>
#include <cstdint>
#include <cstdio>
#include <vector>

constexpr int blocks = 11, pairs = 10;
using Mask = std::uint64_t;
using Lane = std::array<int, blocks>;
using Draw = std::array<std::array<Mask, pairs>, blocks>;

struct LaneSearch {
    Draw groups{};
    Lane current{};
    std::vector<Lane> lanes;
    std::array<std::vector<int>, blocks * pairs> containing;
    std::array<bool, blocks * pairs> used{};

    void enumerate(int block, Mask seen, Mask repeated, int extra) {
        if (block == blocks) {
            // 44 places minus at most four extra visits covers all 40 bowlers.
            for (int group : current) containing[group].push_back(lanes.size());
            lanes.push_back(current);
            return;
        }
        for (int i = 0; i < pairs; ++i) {
            Mask group = groups[block][i];
            Mask overlap = seen & group;
            int total = extra + __builtin_popcountll(overlap);
            if ((group & repeated) || total > 4) continue;
            current[block] = block * pairs + i;
            enumerate(block + 1, seen | group, repeated | overlap, total);
        }
    }

    bool cover(int depth) {
        if (depth == pairs) return true;
        std::vector<int> best;
        for (int g = 0; g < blocks * pairs; ++g) {
            if (used[g]) continue;
            std::vector<int> options;
            for (int index : containing[g]) {
                bool free = true;
                for (int group : lanes[index]) {
                    if (used[group]) { free = false; break; }
                }
                if (free) options.push_back(index);
                if (!best.empty() && options.size() >= best.size()) break;
            }
            if (options.empty()) return false;
            if (best.empty() || options.size() < best.size()) best.swap(options);
        }
        for (int index : best) {
            for (int group : lanes[index]) used[group] = true;
            if (cover(depth + 1)) return true;
            for (int group : lanes[index]) used[group] = false;
        }
        return false;
    }
};

int main() {
    int cases;
    if (std::scanf("%d", &cases) != 1) return 1;
    for (int i = 0; i < cases; ++i) {
        LaneSearch search;
        for (auto &block : search.groups) {
            Mask seen = 0;
            for (Mask &group : block) {
                for (int j = 0; j < 4; ++j) {
                    int p;
                    if (std::scanf("%d", &p) != 1 || p < 0 || p >= 40) return 1;
                    Mask bit = Mask{1} << p;
                    if (seen & bit) return 1;
                    seen |= bit;
                    group |= bit;
                }
            }
        }
        search.enumerate(0, 0, 0, 0);
        std::puts(search.cover(0) ? "feasible" : "impossible");
    }
}
