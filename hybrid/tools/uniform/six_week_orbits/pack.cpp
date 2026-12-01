// Cover all 24 players with six disjoint groups using each opponent-pair orbit at most once.
#include <array>
#include <bit>
#include <cstdint>
#include <iostream>
#include <vector>

struct Group {
    std::uint32_t players;
    std::uint64_t pair_orbits;
};

std::array<std::vector<Group>, 24> starting_at;
std::vector<Group> best, current;

bool pack(std::uint32_t remaining, std::uint64_t used) {
    if (current.size() > best.size()) best = current;
    if (!remaining) return true;
    // In any completion the least remaining player belongs to exactly one
    // group, and is also the least member of that group.
    for (auto group : starting_at[std::countr_zero(remaining)]) {
        if ((group.players & ~remaining) || (group.pair_orbits & used)) continue;
        current.push_back(group);
        if (pack(remaining ^ group.players, used | group.pair_orbits)) return true;
        current.pop_back();
    }
    return false;
}

int main() {
    Group group{};
    while (std::cin >> group.players >> group.pair_orbits)
        starting_at[std::countr_zero(group.players)].push_back(group);
    pack((1u << 24) - 1, 0);
    for (auto g : best) std::cout << g.players << ' ';
    std::cout << '\n';
}
