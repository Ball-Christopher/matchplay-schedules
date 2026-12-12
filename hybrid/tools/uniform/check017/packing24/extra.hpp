// Enumerate fourth weeks. Relabel so players 0..3 met in the first quartet.
// A new quartet contains at most one of them, so choose four distinguished
// quartets and look up every partition of the remaining eight players.
#pragma once
#include "finish.hpp"

using Codes = array<int, 6>;
struct Extra {
    vector<Group> groups;
    vector<Codes> codes;
    struct Tail {
        int a, b, next;
    };
    static inline int head[1 << 20];

    Extra(const Graph &free) {
        // Group IDs ordered by least player.
        int begin[5];
        for (int a = 0; a < 24; ++a) {
            if (a <= 4)
                begin[a] = groups.size();
            for (Group bs = free[a] & ~((2u << a) - 1); bs; bs &= bs - 1) {
                int b = countr_zero(bs);
                for (Group cs = (bs & (bs - 1)) & free[b]; cs; cs &= cs - 1) {
                    int c = countr_zero(cs);
                    for (Group ds = (cs & (cs - 1)) & free[c]; ds; ds &= ds - 1)
                        groups.push_back((1u << a) | (1u << b) | (1u << c) | (ds & -ds));
                }
            }
        }
        vector<Tail> tails(1);
        for (int i = begin[4]; i < groups.size(); ++i)
            for (int j = begin[4]; j < i; ++j)
                if (!(groups[i] & groups[j])) {
                    int key = (groups[i] | groups[j]) >> 4;
                    tails.push_back({i, j, head[key]});
                    head[key] = tails.size() - 1;
                }
        // Bit masks of disjoint choices for distinguished players 2 and 3.
        codes.reserve(32768);
        for (int c0 = begin[2]; c0 < begin[3]; c0 += 64)
            for (int d0 = begin[3]; d0 < begin[4]; d0 += 64) {
                auto disjoint = [&](int first, int end) {
                    vector<uint64_t> masks(first);
                    for (int i = 0; i < first; ++i)
                        for (int j = first; j < min(first + 64, end); ++j)
                            if (!(groups[i] & groups[j]))
                                masks[i] |= 1ULL << (j - first);
                    return masks;
                };
                auto C = disjoint(c0, begin[3]);
                auto D = disjoint(d0, begin[4]);
                for (int a = 0; a < begin[1]; ++a)
                    for (int b = begin[1]; b < begin[2]; ++b) {
                        if (groups[a] & groups[b])
                            continue;
                        Group rest = everyone ^ groups[a] ^ groups[b];
                        uint64_t ds = D[a] & D[b];
                        for (uint64_t x = C[a] & C[b]; x; x &= x - 1) {
                            int c = c0 + countr_zero(x);
                            Group left = rest ^ groups[c];
                            for (uint64_t y = ds & D[c]; y; y &= y - 1) {
                                int d = d0 + countr_zero(y);
                                int key = (left ^ groups[d]) >> 4;
                                for (int t = head[key]; t; t = tails[t].next)
                                    codes.push_back({a, b, c, d, tails[t].a, tails[t].b});
                            }
                        }
                    }
            }
        for (auto [i, j, next] : tails)
            if (i)
                head[(groups[i] | groups[j]) >> 4] = 0;
    }

    Week week(int i) const {
        Week w;
        for (int id : codes[i])
            w.push_back(groups[id]);
        return w;
    }
};
