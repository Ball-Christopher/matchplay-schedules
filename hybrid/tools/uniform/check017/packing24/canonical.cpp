// Identify unordered triples by relabelling two weeks as a standard board.
// Retain one actual input for each distinct key, even if they have different
// choices of symmetry. All completions depend only on the weekly groups.
#include "finish.hpp"
#include <set>

using Key = array<uint64_t, 7>;
using Labels = array<int, 6>;
struct Board {
    Labels row{}, col{};
    int third[6][6]{};
    unsigned holes[6]{}, missing[6]{};
    uint64_t shape = 0;
    Key &best;
    int &ties;
    int &labels;

    // The unoccupied cells are disjoint cycles. Starting at any remaining
    // row with either incident hole fixes an entire component's labels.
    void label(int pos, unsigned left) {
        if (!left) {
            Key key{};
            // Count placements on one standard board. Only the 8+4
            // type has two distinct orders of the component lengths.
            if (shape != 8 * 4 + 2)
                ++labels;
            for (int i = 0; i < 6; ++i)
                for (int j = 0; j < 6; ++j)
                    key[third[row[i]][col[j]]] |= 1ULL << (6 * i + j);
            // Slot zero absorbed all holes. Keep only the ordered cycle lengths.
            key[0] = shape;
            sort(key.begin() + 1, key.end());
            if (key < best) {
                best = key;
                ties = 1;
            } else if (key == best)
                ++ties;
            return;
        }
        for (unsigned rows = left; rows; rows &= rows - 1) {
            int first = countr_zero(rows);
            for (unsigned cols = holes[first]; cols; cols &= cols - 1) {
                unsigned rest = left;
                int n = pos, r = first, c = countr_zero(cols);
                do {
                    rest ^= 1u << r;
                    row[n] = r;
                    col[n++] = c;
                    r = countr_zero(missing[c] ^ (1u << r));
                    c = countr_zero(holes[r] ^ (1u << c));
                } while (r != first);
                shape = 8 * shape + n - pos;
                label(n, rest);
                shape >>= 3;
            }
        }
    }

    Board(const Week &a, const Week &b, const Week &c,
          Key &key, int &ties, int &labels) : best(key), ties(ties), labels(labels) {
        for (int i = 0; i < 6; ++i)
            for (int j = 0; j < 6; ++j) {
                Group p = a[i] & b[j];
                if (p) {
                    for (int k = 0; k < 6; ++k)
                        if (c[k] & p)
                            third[i][j] = k + 1;
                } else {
                    holes[i] |= 1u << j;
                    missing[j] |= 1u << i;
                }
            }
        label(0, 63);
    }
};

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    set<Key> seen;
    int total = 0;
    // For each board type, count the labelled third weeks represented.
    array<long long, 385> mass{};
    vector<Week> weeks(3, Week(6));
    while (cin >> weeks[0][0]) {
        for (int k = 1; k < 18; ++k)
            if (!(cin >> weeks[k / 6][k % 6]))
                return 1;
        remaining(weeks);
        ++total;
        Key key;
        key.fill(UINT64_MAX);
        int ties = 0, labels[3][3]{};
        for (int i = 0; i < 3; ++i)
            for (int j = 0; j < 3; ++j)
                if (i != j)
                    Board(weeks[i], weeks[j], weeks[3 - i - j], key, ties, labels[i][j]);
        if (seen.insert(key).second) {
            // Each labelled triple has exactly |Aut(triple)| = ties
            // preimages, counted across all six ordered board choices.
            for (int size : {384, 72, 32, 12}) {
                int ways = 0;
                for (auto &row : labels)
                    ways += size * count(begin(row), end(row), size);
                if (!ties || ways % ties)
                    throw runtime_error("nonintegral orbit count");
                mass[size] += ways / ties;
            }
            for (auto &w : weeks)
                for (auto g : w)
                    cout << g << ' ';
            cout << '\n';
        }
    }
    for (int size : {384, 72, 32, 12})
        cerr << size << " side-preserving symmetries, " << mass[size]
             << " labelled third weeks\n";
    cerr << total << " triples, " << seen.size() << " distinct up to relabelling\n";
}
