// Verify each input design from scratch and look for a resolution into weeks.
// Input rows contain v, then one bit mask per block, quartets before pairs.
#include <algorithm>
#include <array>
#include <bitset>
#include <cstdint>
#include <iostream>
#include <map>
#include <stdexcept>
#include <vector>

using Mask = uint64_t;
using Selection = std::bitset<133>;
using namespace std;

void require(bool pass) {
    if (!pass) throw runtime_error("invalid block list");
}

struct Design {
    int v, rounds, quartets, size, maxPairs;
    Mask roster;
    vector<Mask> block;
    vector<vector<int>> through;
    vector<Selection> weeks;
    vector<vector<int>> containing;
    int longest = 0;

    Design(int n) : v(n), rounds((v+1)/3), quartets(v*(v-2)/12),
                    size(quartets + v/2), maxPairs(v/2 - rounds + 1),
                    roster((Mask(1)<<v)-1), block(size), through(v), containing(size) {
        vector<Mask> met(v);
        for (int i = 0; i < size; ++i) {
            require(bool(cin >> block[i]));
            require(!(block[i] & ~roster));
            require(__builtin_popcountll(block[i]) == (i < quartets ? 4 : 2));
            for (Mask m = block[i]; m; m &= m-1) {
                int x = __builtin_ctzll(m);
                Mask others = block[i] ^ (Mask(1)<<x);
                require(!(met[x] & others));
                met[x] |= others;
                through[x].push_back(i);
            }
        }
        for (int x = 0; x < v; ++x) {
            require(met[x] == (roster ^ (Mask(1)<<x)));
            require(int(through[x].size()) == rounds);
        }
    }

    void generate(Mask left, int pairs, Selection chosen) {
        if (!left) {
            weeks.push_back(chosen);
            return;
        }
        int x = __builtin_ctzll(left);
        for (int i : through[x]) {
            if (block[i] & ~left) continue;
            int next = pairs + (i >= quartets);
            if (next > maxPairs) continue;
            chosen.set(i);
            generate(left ^ block[i], next, chosen);
            chosen.reset(i);
        }
    }

    // Small lists at 26. Also record the maximum number of disjoint weeks.
    bool pack(size_t first, int depth, Selection used) {
        longest = max(longest, depth);
        if (depth == rounds) return true;
        for (size_t j = first; j < weeks.size(); ++j)
            if ((used & weeks[j]).none() && pack(j+1, depth+1, used | weeks[j]))
                return true;
        return false;
    }

    bool cover(int depth, Selection used) {
        if (depth == rounds) return true;
        size_t best = weeks.size()+1;
        int pivot = -1;
        for (int i = 0; i < size; ++i) if (!used[i]) {
            size_t choices = 0;
            for (int w : containing[i])
                if ((used & weeks[w]).none() && ++choices >= best) break;
            if (!choices) return false;
            if (choices < best) {
                best = choices;
                pivot = i;
            }
        }
        require(pivot >= 0);
        for (int w : containing[pivot])
            if ((used & weeks[w]).none() && cover(depth+1, used | weeks[w]))
                return true;
        return false;
    }

    bool solve() {
        generate(roster, 0, {});
        if (v == 26) return pack(0, 0, {});
        for (int i = 0; i < size; ++i)
            for (size_t w = 0; w < weeks.size(); ++w)
                if (weeks[w][i]) containing[i].push_back(w);
        return cover(0, {});
    }
};

struct Stats {
    int count = 0, minWeeks = 1000000, maxWeeks = 0, total = 0;
    map<int, int> histogram;
};

int main() {
    map<int, Stats> bySize;
    int v;
    while (cin >> v) {
        require(v == 26 || v == 38);
        Design design(v);
        auto &s = bySize[v];
        ++s.count;
        if (design.solve()) {
            cerr << "resolution for " << v << ", design " << s.count << endl;
            return 1;
        }
        int n = int(design.weeks.size());
        s.total += n;
        s.minWeeks = min(s.minWeeks, n);
        s.maxWeeks = max(s.maxWeeks, n);
        if (v == 26) ++s.histogram[design.longest];
    }
    require(cin.eof() && !bySize.empty());
    for (const auto &[n, s] : bySize) {
        cout << n << " designs " << s.count << " candidate weeks " << s.total
             << " range " << s.minWeeks << "-" << s.maxWeeks << " resolutions 0\n";
        for (auto [k, count] : s.histogram)
            cout << "  maximum " << k << " compatible weeks in " << count << " designs\n";
    }
}
