#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <iostream>
#include <string>
#include <unordered_set>
#include <vector>
using namespace std;
// One bit per ordered pair of first-week groups, including loops.
using U = uint64_t;
using A = array<int, 3>;
vector<A> T;
vector<U> masks;
vector<vector<int>> perms;
unordered_set<string> seen;
vector<int> ids;
int num;
// Choose arc-disjoint directed walks of length three in increasing order.
void dfs(int start, U used, int f) {
    if (popcount(used) == 24) {
        for (int i = 0; i < 6; i++)
            if (popcount(used >> (6 * i) & 63) != 4)
                return;
        // Quotient by group renaming and reversing the direction of all walks.
        string key(ids.begin(), ids.end());
        if (seen.contains(key))
            return;
        for (auto &p : perms) {
            string k;
            for (int x : ids)
                k += char(p[x]);
            sort(k.begin(), k.end());
            seen.insert(k);
        }
        num++;
        for (int t = 0; t < 3; t++) {
            int g[6] = {};
            for (int i = 0; i < f; i++)
                g[i] |= 1 << i;
            int a = f;
            for (int x : ids) {
                for (int j = 0; j < 3; j++)
                    g[T[x][j]] |= 1 << (a + (j + t) % 3);
                a += 3;
            }
            for (int x : g)
                cout << x << " ";
        }
        cout << "\n";
        return;
    }
    if (start >= T.size())
        return;
    U banned = used;
    for (int i = 0; i < 6; i++)
        if (popcount(used >> (6 * i) & 63) == 4)
            banned |= U(63) << (6 * i);
    for (int x = start; x < T.size(); x++)
        if (!(masks[x] & banned)) {
            ids.push_back(x);
            dfs(x + 1, used | masks[x], f);
            ids.pop_back();
        }
}
int main() {
    for (int a = 0; a < 6; a++)
        for (int b = 0; b < 6; b++)
            for (int c = 0; c < 6; c++) {
                // Keep only the least cyclic rotation. Constant triples repeat an arc.
                A x = {a, b, c};
                if (x >= A{b, c, a} || x >= A{c, a, b})
                    continue;
                T.push_back(x);
                masks.push_back(1ULL << (6 * a + b) | 1ULL << (6 * b + c) | 1ULL << (6 * c + a));
            }
    for (int f : {0, 3, 6}) {
        perms.clear();
        seen.clear();
        num = 0;
        array<int, 6> p = {0, 1, 2, 3, 4, 5};
        do {
            if (!all_of(p.begin(), p.begin() + f, [&](int x) { return x < f; }))
                continue;
            for (int rev = 0; rev < 2; rev++) {
                vector<int> q;
                for (auto [a, b, c] : T) {
                    int i = p[a], j = p[b], k = p[c];
                    if (rev)
                        swap(j, k);
                    A y = min({A{i, j, k}, A{j, k, i}, A{k, i, j}});
                    q.push_back(find(T.begin(), T.end(), y) - T.begin());
                }
                perms.push_back(q);
            }
        } while (next_permutation(p.begin(), p.end()));
        U used = 0;
        for (int i = 0; i < f; i++)
            used |= 1ULL << (7 * i);
        dfs(0, used, f);
        cerr << f << " fixed: " << num << " reps " << seen.size() << " labelled\n";
    }
}
