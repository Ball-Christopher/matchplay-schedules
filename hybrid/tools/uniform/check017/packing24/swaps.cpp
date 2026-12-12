// Two pairs of weeks exchanged by the same involution. A bowler is an
// occupied cell in a symmetric 6-by-6 matrix. The involution transposes it.
#include "finish.hpp"
int sig[24];
Group apply_mask(Group m, int *p) {
    Group out = 0;
    for (; m; m &= m - 1)
        out |= 1u << p[countr_zero(m)];
    return out;
}
Week image(Week const &w, int *p) {
    Week y;
    for (Group g : w)
        y.push_back(apply_mask(g, p));
    sort(y.begin(), y.end());
    return y;
}
Week first, second;
vector<array<int, 24>> aut;
long long raw, rep;
struct Option {
    Group a, b;
};
vector<Option> opts[24];
// Choose the third week in least-uncovered-player order. Its image
// gives the fourth. Compare with images under the starting pair stabilizer.
void dfs(Group left, Week &w, Week &other) {
    if (!left) {
        raw++;
        Week sorted = w;
        sort(sorted.begin(), sorted.end());
        for (auto &p : aut)
            if (image(w, p.data()) < sorted)
                return;
        rep++;
        for (auto &W : {first, second, w, other})
            for (auto g : W)
                cout << g << " ";
        cout << "\n";
        return;
    }
    int i = w.size();
    for (auto [a, b] : opts[countr_zero(left)]) {
        if ((left & a) != a)
            continue;
        int j = 0;
        for (; j < i; j++)
            if (popcount(a & other[j]) > 1)
                break;
        if (j < i)
            continue;
        w.push_back(a);
        other.push_back(b);
        dfs(left ^ a, w, other);
        w.pop_back();
        other.pop_back();
    }
}
void run(unsigned long long mask) {
    int at[6][6] = {}, n = 0;
    first.assign(6, 0);
    second.assign(6, 0);
    aut.clear();
    for (int i = 0; i < 6; i++)
        for (int j = 0; j < 6; j++)
            if (mask >> (6 * i + j) & 1) {
                at[i][j] = n;
                first[i] |= 1 << n;
                second[j] |= 1 << n;
                n++;
            }
    array<int, 6> p{0, 1, 2, 3, 4, 5};
    do {
        bool good = true;
        array<int, 24> q;
        for (int i = 0; i < 6; i++)
            for (int j = 0; j < 6; j++)
                if (mask >> (6 * i + j) & 1) {
                    sig[at[i][j]] = at[j][i];
                    if (!(mask >> (6 * p[i] + p[j]) & 1))
                        good = false;
                    else
                        q[at[i][j]] = at[p[i]][p[j]];
                }
        if (good) {
            aut.push_back(q);
            for (int &x : q)
                x = sig[x];
            aut.push_back(q);
        }
    } while (next_permutation(p.begin(), p.end()));
    // Only use groups compatible with both starting weeks.
    Graph free = remove_week(remove_week(complete_graph(), first), second);
    for (auto &v : opts)
        v.clear();
    for (Group a = 0; a < (1 << 24); a++)
        if (popcount(a) == 4) {
            Group b = apply_mask(a, sig);
            if (popcount(a & b) > 1)
                continue;
            bool ok = true;
            for (Group h = a; h; h &= h - 1)
                if (popcount(free[countr_zero(h)] & a) != 3)
                    ok = false;
            if (ok)
                opts[countr_zero(a)].push_back({a, b});
        }
    raw = rep = 0;
    Week w, y;
    dfs(everyone, w, y);
    cerr << mask << " aut " << aut.size() << " raw " << raw << " reps " << rep << endl;
}
int main() {
    unsigned long long m;
    while (cin >> m)
        run(m);
}
