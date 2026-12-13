// For each deletion from parents.py, release t intact groups in every
// relevant way. Enumerate all packings of the required new full groups.
// Only the upper triangle of the available-pair graph is stored.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <vector>

using namespace std;
using Mask = uint64_t;
using Block = array<int, 4>;
using Triple = array<int, 3>;

Mask bit(int x) { return Mask(1) << x; }
int first(Mask set) { return __builtin_ctzll(set); }

bool disjoint(const vector<Mask> &triangles, int start, Mask used, int need) {
    if (!need) return true;
    for (int i = start; i <= int(triangles.size())-need; ++i)
        if (!(triangles[i] & used) &&
            disjoint(triangles, i+1, used | triangles[i], need-1))
            return true;
    return false;
}

struct Case {
    int v, minimum, limit;
    vector<Block> original;
    vector<Triple> prefixes;
    Mask adj[40]{};
    int capacity[40]{}, owner[40][40]{};
    long long tests = 0, packings = 0;

    Case(int n, int count, int num) : v(n), original(count), prefixes(num) {
        if (v != 25 && v != 26 && v != 37) throw runtime_error("bad size");
        minimum = v == 25 ? 43 : v == 26 ? 52 : 100;
        limit = v == 25 ? 5 : v == 26 ? 7 : 4;
        for (int i = 0; i < v; ++i) {
            capacity[i] = v == 25 ? 7 : v == 26 ? 8 : 11;
            adj[i] = bit(v)-bit(i+1);
            fill(owner[i], owner[i]+v, -1);
        }
        for (int i = 0; i < count; ++i) {
            auto &g = original[i];
            for (auto &x : g) cin >> x;
            if (!cin || !is_sorted(g.begin(), g.end()) || g[0] < 0 || g[3] >= v)
                throw runtime_error("bad group");
            for (int a : g)
                for (int b : g) if (a < b) owner[a][b] = i;
            toggle(g, -1);
        }
        for (auto &triple : prefixes) {
            for (auto &x : triple) cin >> x;
            if (!cin || triple[0] < 0 || triple[2] >= count ||
                triple[0] >= triple[1] || triple[1] >= triple[2])
                throw runtime_error("bad prefix");
        }
    }

    void toggle(const Block &g, int delta) {
        auto [a,b,c,d] = g;
        for (int x : g) capacity[x] += delta;
        adj[a] ^= bit(b) | bit(c) | bit(d);
        adj[b] ^= bit(c) | bit(d);
        adj[c] ^= bit(d);
    }

    bool available(const Block &g) const {
        auto [a,b,c,d] = g;
        return capacity[a] && capacity[b] && capacity[c] && capacity[d] &&
               (adj[a] & bit(b)) && (adj[a] & bit(c)) && (adj[a] & bit(d)) &&
               (adj[b] & bit(c)) && (adj[b] & bit(d)) && (adj[c] & bit(d));
    }

    void checkLeave() {
        ++packings;
        if (v == 26) throw runtime_error("full packing at 26");
        vector<Mask> triangles;
        for (int a = 0; a < v; ++a)
            for (Mask y = adj[a]; y; y &= y-1) {
                int b = first(y);
                for (Mask z = y & adj[b]; z; z &= z-1)
                    triangles.push_back(bit(a) | bit(b) | bit(first(z)));
            }
        if (disjoint(triangles, 0, 0, v == 25 ? 6 : 8))
            throw runtime_error("packing with enough disjoint triangles");
    }

    // Pass down only candidates compatible with the last choice. Each
    // level owns its list so the parent can continue after undoing a move.
    vector<Block> choices[20];
    void pack(int depth, int need) {
        if (!need) {
            checkLeave();
            return;
        }
        const auto &current = choices[depth];
        auto &next = choices[depth+1];
        for (int i = 0; i <= int(current.size())-need; ++i) {
            toggle(current[i], -1);
            next.clear();
            for (int j = i+1; j < int(current.size()); ++j)
                if (available(current[j])) next.push_back(current[j]);
            if (int(next.size()) >= need-1) pack(depth+1, need-1);
            toggle(current[i], 1);
        }
    }

    void test(int released) {
        ++tests;
        Mask positive = 0;
        for (int i = 0; i < v; ++i) {
            if (capacity[i] < 0) return;
            if (capacity[i]) positive |= bit(i);
        }
        auto &blocks = choices[0];
        blocks.clear();
        int times[40]{};
        for (Mask p = positive; p; p &= p-1) {
            int a = first(p);
            for (Mask q = p & adj[a]; q; q &= q-1) {
                int b = first(q);
                for (Mask r = q & adj[b]; r; r &= r-1) {
                    int c = first(r);
                    for (Mask s = r & adj[c]; s; s &= s-1) {
                        int d = first(s);
                        // A reintroduced original belongs to a smaller t.
                        if (owner[a][b] >= 0 && owner[a][b] == owner[c][d]) continue;
                        blocks.push_back({a,b,c,d});
                        ++times[a]; ++times[b]; ++times[c]; ++times[d];
                    }
                }
            }
        }
        int need = minimum - int(original.size()) + released;
        if (int(blocks.size()) < need) return;
        int possible = 0;
        for (int i = 0; i < v; ++i) possible += min(times[i], capacity[i]);
        if (possible >= 4*need) pack(0, need);
    }

    void release(int from, int depth, int last) {
        test(depth);
        if (depth == last) return;
        for (int i = from; i < int(original.size()); ++i) {
            toggle(original[i], 1);
            release(i+1, depth+1, last);
            toggle(original[i], -1);
        }
    }

    void run() {
        release(0, 0, 2);
        for (auto p : prefixes) {
            for (int i : p) toggle(original[i], 1);
            release(p[2]+1, 3, limit);
            for (int i : p) toggle(original[i], -1);
        }
        cout << v << " released 0-" << limit << " tested " << tests
             << " packings " << packings << " survivors 0" << endl;
    }
};

int main() {
    int v, groups, prefixes, cases = 0;
    while (cin >> v >> groups >> prefixes) {
        Case(v, groups, prefixes).run();
        ++cases;
    }
    if (!cin.eof() || cases != 9) return 1;
}
