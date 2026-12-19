// Enumerate starts for five ordinary weeks under a permutation of order five.
// The last four weeks and all small-group scores are left undecided.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdio>
#include <cstdlib>
#include <map>
#include <vector>
using namespace std;
using Row = array<int, 5>;
using Matrix = vector<Row>;
Row sizes;
int rows;
long long tables, starts;
int shift(int v, int k) { return ((v << k) | (v >> (5 - k))) & 31; }
Row normalize(Row v) {
    Row best = v;
    for (int k = 1; k < 5; k++) {
        Row t;
        for (int i = 0; i < 5; i++)
            t[i] = shift(v[i], k);
        best = min(best, t);
    }
    return best;
}
map<Row, Matrix> cache;
// One assignment of coordinates per cyclic shift class.
const Matrix &choices(Row pattern) {
    if (cache.count(pattern))
        return cache.at(pattern);
    auto &dest = cache[pattern];
    Row a = {};
    int n = 0;
    for (int i = 0; i < 5; i++)
        for (int k = 0; k < pattern[i]; k++)
            a[n++] = i;
    while (n < 5)
        a[n++] = 5;
    do {
        Row v = {};
        int diffs = 0;
        bool ok = true;
        for (int i = 0; i < 5; i++)
            if (a[i] < 5) {
                for (int j = 0; j < i; j++)
                    if (a[i] == a[j]) {
                        int d = 1 << min(i - j, 5 - i + j);
                        if (diffs & d)
                            ok = false;
                        diffs |= d;
                    }
                v[a[i]] |= 1 << i;
            }
        if (ok && normalize(v) == v)
            dest.push_back(v);
    } while (next_permutation(a.begin(), a.end()));
    return dest;
}
// A given difference between two rows can occur at most once.
bool compatible(Row a, Row b) {
    for (int d = 0; d < 5; d++) {
        int total = 0;
        for (int j = 0; j < 5; j++)
            total += __builtin_popcount(a[j] & shift(b[j], d));
        if (total > 1)
            return false;
    }
    return true;
}
Matrix sorted_rows(Matrix m) {
    int i = 0;
    while (i < rows) {
        int j = i + 1;
        while (j < rows && sizes[i] == sizes[j])
            j++;
        sort(m.begin() + i, m.begin() + j);
        i = j;
    }
    return m;
}
struct Action {
    Row column, source;
};
vector<Action> actions;
Matrix shape, chosen;
// For each group permutation preserving the count matrix, restore row
// order. Identical count rows can be sorted after normalizing phases.
bool canonical() {
    for (auto a : actions)
        for (int k = 1; k < 5; k++) {
            Matrix out(rows);
            for (int i = 0; i < rows; i++) {
                Row v = {};
                for (int j = 0; j < 5; j++) {
                    int mask = chosen[a.source[i]][a.column[j]];
                    for (int z = 0; z < 5; z++)
                        if (mask >> z & 1)
                            v[j] |= 1 << ((z * k) % 5);
                }
                out[i] = normalize(v);
            }
            for (int i = 0, j; i < rows; i = j) {
                for (j = i + 1; j < rows && shape[j] == shape[i]; j++) {
                }
                sort(out.begin() + i, out.begin() + j);
            }
            if (out < chosen)
                return false;
        }
    return true;
}
void assign(int i) {
    if (i == rows) {
        if (!canonical())
            return;
        starts++;
        for (int k = 0; k < 5; k++)
            for (int j = 0; j < 5; j++) {
                int m = rows == 4 ? 1 << (20 + j) : 0;
                for (int t = 0; t < rows; t++)
                    m |= shift(chosen[t][j], k) << (5 * t);
                printf("%d%c", m, k == 4 && j == 4 ? '\n' : ' ');
            }
        return;
    }
    for (auto v : choices(shape[i])) {
        if (i && shape[i - 1] == shape[i] && v < chosen[i - 1])
            continue;
        bool ok = true;
        for (int j = 0; j < i; j++)
            if (!compatible(v, chosen[j])) {
                ok = false;
                break;
            }
        if (ok) {
            chosen[i] = v;
            assign(i + 1);
        }
    }
}
// Keep the least matrix under permuting columns and equal-total rows.
void matrix() {
    Row col = {0, 1, 2, 3, 4};
    actions.clear();
    do {
        Matrix t(rows);
        for (int i = 0; i < rows; i++)
            for (int j = 0; j < 5; j++)
                t[i][j] = shape[i][col[j]];
        Matrix s = sorted_rows(t);
        if (s < shape)
            return;
        if (s == shape) {
            Row src = {};
            int used = 0;
            for (int i = 0; i < rows; i++) {
                int x = 0;
                while (x < rows && ((used >> x & 1) || t[x] != shape[i]))
                    x++;
                assert(x < rows);
                src[i] = x;
                used |= 1 << x;
            }
            actions.push_back({col, src});
        }
    } while (next_permutation(col.begin(), col.end()));
    tables++;
    assign(0);
}
// Compare columns only once their previously assigned entries agree.
void enumerate(int i, Row cap) {
    if (i == rows) {
        matrix();
        return;
    }
    for (auto &r : cache) {
        auto a = r.first;
        int total = 0;
        for (int x : a)
            total += x;
        if (total != sizes[i] || r.second.empty())
            continue;
        if (i && sizes[i] == sizes[i - 1] && a < shape[i - 1])
            continue;
        Row b = cap;
        bool ok = true;
        for (int j = 0; j < 5; j++) {
            if ((b[j] -= a[j]) < 0)
                ok = false;
            if (j && a[j] < a[j - 1]) {
                bool tie = true;
                for (int k = 0; k < i; k++)
                    if (shape[k][j] != shape[k][j - 1])
                        tie = false;
                if (tie)
                    ok = false;
            }
        }
        if (ok) {
            shape[i] = a;
            enumerate(i + 1, b);
        }
    }
}
int main(int argc, char **argv) {
    if (argc != 2)
        return 2;
    int n = atoi(argv[1]), sum = 0;
    for (rows = 0; n > 0 && rows < 5; rows++, n /= 10) {
        int d = n % 10;
        sum += d;
        sizes[rows] = d;
        if (d < 3 || d > 5 || (rows && sizes[rows - 1] < d))
            return 2;
    }
    if (n || (rows != 4 && rows != 5) || sum != 5 * (rows - 1))
        return 2;
    shape.resize(rows);
    chosen.resize(rows);
    int m = rows == 5 ? 3 : 2;
    for (int i = 0; i < m * m * m * m * m; i++) {
        int k = i, s = 0;
        Row a;
        for (auto &x : a)
            x = k % m, k /= m, s += x;
        if (s >= 3 && s <= 5)
            choices(a);
    }
    Row cap;
    cap.fill(rows - 1);
    enumerate(0, cap);
    fprintf(stderr, "%s %lld %lld\n", argv[1], tables, starts);
}
