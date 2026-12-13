// Complete seeds from triples.py, writing one design per line for weeks.cpp.
// The 104 columns index edge orbits. Each seed covers 32 of them. A row
// represents three full quartets and covers six of the 72 remaining columns.
#include <array>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <vector>

using namespace std;
using Bits = __uint128_t;
using Word = uint64_t;
using Seed = array<int, 29>;  // 16 quartets followed by 13 pairs

struct Row {
    array<int, 3> groups;
    array<int, 6> columns;
    Bits mask = 0;
};

int low(Bits m) {
    return Word(m) ? __builtin_ctzll(Word(m)) : 64 + __builtin_ctzll(Word(m >> 64));
}

long long solutions = 0;

// Store the active rows as a small array of machine words. Specializing
// the loop bounds makes the many intersections in branch selection cheaper.
template<int width>
struct Search {
    using Set = array<Word, width>;
    array<Set, 104> inColumn{};
    array<Set, 64*width> conflicts{};
    array<const Row *, 12> chosen{};
    const vector<const Row *> &rows;
    const Seed &seed;

    Search(const vector<const Row *> &r, const Seed &s) : rows(r), seed(s) {
        for (size_t i = 0; i < rows.size(); ++i)
            for (int c : rows[i]->columns)
                inColumn[c][i/64] |= Word(1) << (i%64);
        for (size_t i = 0; i < rows.size(); ++i)
            for (int c : rows[i]->columns)
                for (int k = 0; k < width; ++k)
                    conflicts[i][k] |= inColumn[c][k];
    }

    void visit(Bits left, const Set &active, int depth) {
        if (!left) {
            if (depth != 12) throw runtime_error("wrong depth");
            ++solutions;
            cout << 26;
            for (const Row *row : chosen)
                for (int m : row->groups) cout << ' ' << m;
            for (int m : seed) cout << ' ' << m;
            cout << '\n';
            return;
        }
        int best = 64*width + 1;
        Set branch{};
        for (Bits m = left; m; m &= m-1) {
            const Set &options = inColumn[low(m)];
            Set choices;
            int count = 0;
            for (int k = 0; k < width; ++k) {
                choices[k] = active[k] & options[k];
                count += __builtin_popcountll(choices[k]);
            }
            if (!count) return;
            if (count < best) {
                best = count;
                branch = choices;
                if (best == 1) break;
            }
        }
        for (int k = 0; k < width; ++k) {
            for (Word m = branch[k]; m; m &= m-1) {
                int i = 64*k + __builtin_ctzll(m);
                Set next;
                for (int j = 0; j < width; ++j)
                    next[j] = active[j] & ~conflicts[i][j];
                chosen[depth] = rows[i];
                visit(left ^ rows[i]->mask, next, depth+1);
            }
        }
    }
};

template<int width = 8>
void solve(const vector<const Row *> &rows, const Seed &seed, Bits left) {
    if (rows.size() > 64*width) {
        if constexpr (width < 16) return solve<width+1>(rows, seed, left);
        throw runtime_error("increase search width");
    }
    Search<width> search(rows, seed);
    typename Search<width>::Set active;
    active.fill(~Word(0));
    search.visit(left, active, 0);
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    if (!(cin >> n) || n != 2520) throw runtime_error("missing rows");
    vector<Row> rows(n);
    for (auto &row : rows) {
        for (auto &g : row.groups) cin >> g;
        for (int &c : row.columns) {
            if (!(cin >> c) || c < 0 || c >= 104 || (row.mask >> c & 1))
                throw runtime_error("bad row");
            row.mask |= Bits(1)<<c;
        }
    }

    Seed seed;
    int seeds = 0;
    while (cin >> seed[0]) {
        ++seeds;
        for (int i = 1; i < 29; ++i) cin >> seed[i];
        Bits left = (Bits(1)<<104)-1;
        for (int i = 0, c; i < 32; ++i) {
            if (!(cin >> c) || c < 0 || c >= 104 || !(left >> c & 1))
                throw runtime_error("bad seed");
            left ^= Bits(1)<<c;
        }
        vector<const Row *> allowed;
        for (const auto &row : rows)
            if (!(row.mask & ~left)) allowed.push_back(&row);
        solve(allowed, seed, left);
    }
    cerr << "seeds " << seeds << " complete block lists " << solutions << endl;
    if (!cin.eof() || seeds != 13179 || solutions != 17023) return 1;
}
