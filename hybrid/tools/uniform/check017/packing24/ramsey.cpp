// Generate enough starting triples to cover every six-week packing.
// A pair is red if its board has one cycle of holes, blue otherwise.
#include "finish.hpp"
using Perm = array<int, 24>;
Week rows(6), columns(6), third;
struct Choice {
    Group group, least;
};
vector<Choice> choices[24];
bool red;
long long total = 0, mono = 0;

bool connected(const Week &a, const Week &b) {
    unsigned holes[6]{};
    for (int i = 0; i < 6; ++i)
        for (int j = 0; j < 6; ++j)
            if (!(a[i] & b[j]))
                holes[i] |= 1u << j;
    unsigned cols = holes[0], before;
    do {
        before = cols;
        for (int i = 1; i < 6; ++i)
            if (cols & holes[i])
                cols |= holes[i];
    } while (before != cols);
    return cols == 63;
}

void extend(Group left, Group first) {
    if (!left) {
        ++total;
        if (connected(rows, third) != red || connected(columns, third) != red)
            return;
        ++mono;
        for (const Week *w : {&rows, &columns, &third})
            for (Group g : *w)
                cout << g << ' ';
        cout << '\n';
        return;
    }
    for (auto [g, least] : choices[countr_zero(left)]) {
        if (least < first || (left & g) != g)
            continue;
        third.push_back(g);
        extend(left ^ g, first);
        third.pop_back();
    }
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    while (cin >> n) {
        for (Week *w : {&rows, &columns})
            for (auto &g : *w)
                if (!(cin >> g))
                    return 1;
        auto free = remaining({rows, columns});
        red = connected(rows, columns);
        vector<Perm> aut(n);
        for (auto &p : aut) {
            Group all = 0;
            for (int &i : p) {
                if (!(cin >> i) || i < 0 || i >= 24)
                    return 1;
                all |= 1u << i;
            }
            if (all != everyone)
                return 1;
            for (int i = 0; i < 24; ++i)
                for (int j = 0; j < 24; ++j)
                    if (((free[i] >> j) & 1) != ((free[p[i]] >> p[j]) & 1))
                        return 1;
        }
        vector<Group> reps;
        for (auto &list : choices)
            list.clear();
        for (Group g = 1; g <= everyone; ++g) {
            if (popcount(g) != 4)
                continue;
            bool ok = true;
            for (Group bits = g; bits; bits &= bits - 1)
                if (popcount(free[countr_zero(bits)] & g) != 3)
                    ok = false;
            if (!ok)
                continue;
            Group least = g;
            for (const auto &p : aut) {
                Group image = 0;
                for (Group bits = g; bits; bits &= bits - 1)
                    image |= 1u << p[countr_zero(bits)];
                least = min(least, image);
            }
            if (g == least)
                reps.push_back(g);
            choices[countr_zero(g)].push_back({g, least});
        }
        // Some image of the third week contains its smallest possible
        // quartet under the board group. The other five cannot be smaller
        // even after a (possibly different) board relabelling.
        total = mono = 0;
        for (Group g : reps) {
            third = {g};
            extend(everyone ^ g, g);
        }
        cerr << n << " board symmetries, " << total << " candidates, "
             << mono << " monochromatic\n";
    }
}
