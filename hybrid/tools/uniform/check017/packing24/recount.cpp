// Brute force third weeks with no symmetry reduction. For comparison with
// the orbit sizes from canonical.cpp, only count monochromatic triples.
#include "finish.hpp"
#include <array>

using Pattern = array<unsigned, 6>;
struct Candidate {
    Group g;
    unsigned rows, cols;
};
vector<Candidate> choices[24];
Pattern row_holes, col_holes;
long long total = 0, mono = 0;
bool red;

// The unoccupied cells in a column give an edge on the six rows. Follow
// the component of row zero. A repeated edge gives a component of size two.
bool one_cycle(const Pattern &holes) {
    unsigned reached = 1;
    for (int step = 0; step < 5; ++step)
        for (unsigned e : holes)
            if (e & reached)
                reached |= e;
    return reached == 63;
}

void extend(Group left, int depth) {
    if (!left) {
        ++total;
        if (one_cycle(row_holes) == red && one_cycle(col_holes) == red)
            ++mono;
        return;
    }
    for (auto [g, rows, cols] : choices[countr_zero(left)])
        if ((g & left) == g) {
            row_holes[depth] = rows;
            col_holes[depth] = cols;
            extend(left ^ g, depth + 1);
        }
}

int main() {
    // Supply the half-lengths of the cycles by their consecutive row labels.
    for (auto ends : vector<vector<int>>{{2, 4, 6}, {3, 6}, {4, 6}, {6}}) {
        vector<int> row, col;
        int start = 0;
        for (int end : ends) {
            for (int i = start; i < end; ++i)
                for (int j = 0; j < 6; ++j)
                    if (j != i && j != (i + 1 == end ? start : i + 1)) {
                        row.push_back(i);
                        col.push_back(j);
                    }
            start = end;
        }
        for (auto &v : choices)
            v.clear();
        for (Group g = 1; g <= everyone; ++g)
            if (popcount(g) == 4) {
                unsigned a = 0, b = 0;
                for (Group x = g; x; x &= x - 1) {
                    a |= 1u << row[countr_zero(x)];
                    b |= 1u << col[countr_zero(x)];
                }
                if (popcount(a) == 4 && popcount(b) == 4)
                    choices[countr_zero(g)].push_back({g, 63 ^ a, 63 ^ b});
            }
        red = ends.size() == 1;
        total = mono = 0;
        extend(everyone, 0);
        cout << total << " labelled, " << mono << " monochromatic" << endl;
    }
}
