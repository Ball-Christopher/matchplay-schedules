// Given three invariant weeks, test the remaining six without imposing
// symmetry on weeks. Keep symmetry on the set of scored groups.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <map>
#include <string>
#include <stdexcept>
#include <vector>

using namespace std;
using Edges = uint64_t;  // 55 unordered pairs of distinct axes
constexpr int N = 11, ALL = (1 << N) - 1;
constexpr Edges ALL_EDGES = (Edges(1) << 55) - 1;
int sizeOf(int m) { return __builtin_popcount(m); }
int first(int m) { return __builtin_ctz(m); }
int bit(int m) { return m & -m; }

struct Capacity {
    Edges once = 0, twice = 0;  // at least one, or both, edge orbits used

    bool allows(Edges e) const { return !(twice & e); }
    Capacity add(Edges e) const { return {once | e, twice | (once & e)}; }
};

Edges pairs[ALL+1], incident[N];
vector<int> setsOfSize[5];

void init() {
    int i = 0;
    for (int q = 1; q <= ALL; ++q) {
        if (sizeOf(q) <= 4) setsOfSize[sizeOf(q)].push_back(q);
        if (sizeOf(q) == 2) {
            Edges e = Edges(1) << i++;
            for (int r = q; r; r -= bit(r)) incident[first(r)] |= e;
            for (int m = q; m <= ALL; ++m)
                if ((m & q) == q) pairs[m] |= e;
        }
    }
}

// The nine axes still to meet one fixed player, split into three triples.
struct Three {
    array<int, 3> groups;
    Edges edges;
};

struct Counts {
    long long inputs = 0, fours = 0, mixed = 0, lists = 0, weeks = 0, survivors = 0;
    void report() const {
        cout << "inputs " << inputs << " pure fours " << fours << " all high " << mixed
             << " complete lists " << lists << " candidate weeks " << weeks
             << " survivors " << survivors << endl;
    }
};

struct Search {
    Counts &count;
    int extraPairs, extraFours; // invariant groups outside the first three weeks
    int single[6], whole[2];    // axes of these groups
    int low[2], seen[3], need[N]{};
    vector<int> options[N];
    vector<Three> partitions[3];
    int order[3] = {0, 1, 2};
    bool triple[ALL+1]{};
    int four[6];              // up to six orbits of moving full fours without fixed players
    array<int, 3> other[5];   // three fixed players, trios, pairs

    explicit Search(Counts &c) : count(c) {}

    // No triple may be in two projected cliques. The two matchings
    // between each pair of axes would have to be opposite on all 3 edges.
    void mark(int q, bool value) {
        for (int r = q; r; r -= bit(r)) triple[q ^ bit(r)] = value;
    }

    bool clash(int q) const {
        for (int r = q; r; r -= bit(r))
            if (triple[q ^ bit(r)]) return true;
        return false;
    }

    // All choices of one group for each fixed player, one trio and one
    // pair. "used" and "twice" track seat counts for the eleven axes.
    // "selected" and "covered" are masks of group orbits.
    int covered;
    void fillWeek(int d, int used, int twice, int selected, int offset) {
        int limit = d == 4 ? 3 + extraPairs/2 : 3;
        for (int i = 0; i < limit; ++i) {
            int j = i - (3 - extraPairs/2);
            bool fixedPair = d == 4 && j >= 0;
            int m = fixedPair ? single[j] : other[d][i];
            if ((m & twice) || (fixedPair && (m & used))) continue;
            int chosen = selected | (1 << (offset + 3*d + i));
            int both = twice | (m & used) | (fixedPair ? m : 0);
            if (d == 4) {
                if (both != ALL) throw logic_error("wrong seat count");
                ++count.weeks;
                covered |= chosen;
            } else {
                fillWeek(d+1, used | m, both, chosen, offset);
            }
        }
    }

    void weeks() {
        ++count.lists;
        covered = 0;
        // Start with the two foursomes without fixed players. Even two
        // exchanged copies of the same group orbit may share a week.
        struct Seats { int used, twice; };
        vector<Seats> options;
        int moving = 6 - extraFours/2;
        for (int i = 0; i < moving; ++i) options.push_back({four[i], 0});
        for (int i = 0; i < extraFours; ++i) options.push_back({whole[i], whole[i]});
        int n = int(options.size());
        for (int i = 0; i < n; ++i) for (int j = 0; j <= i; ++j) {
            auto [u, a] = options[i];
            auto [v, b] = options[j];
            if ((a & v) || (b & u)) continue;
            fillWeek(0, u | v, a | b | (u & v), (1 << i) | (1 << j), n);
        }
        // Necessary even for a completely asymmetric resolution.
        if (covered == (1 << (n + 15 + extraPairs/2)) - 1) ++count.survivors;
    }

    void match(Capacity c, int free) {
        // Only a matching remains. Every missing edge orbit is forced.
        if (c.once != ALL_EDGES) return;
        int n = 0;
        for (int p : setsOfSize[2]) {
            if (c.allows(pairs[p])) {
                if ((p & free) != p) return;
                free ^= p;
                other[4][n++] = p;
            }
        }
        if (!free) weeks();
    }

    // Two triangles and a path, or three triangles. Their degree-two
    // vertices are exactly the axes still needing that degree.
    void lows(Capacity c) {
        ++count.mixed;
        for (int x : setsOfSize[3]) {
            if ((x & low[1]) || !c.allows(pairs[x])) continue;
            int rest = ALL ^ low[1] ^ x;
            for (int y = rest; y > x; y = (y-1) & rest) {
                if (sizeOf(y) != 3 || !c.allows(pairs[y])) continue;
                Capacity after = c.add(pairs[x] | pairs[y]);
                int z = rest ^ y;
                if (sizeOf(z) == 3) {
                    if (y < z && after.allows(pairs[z])) {
                        other[3] = {x, y, z};
                        match(after.add(pairs[z]), ALL ^ low[0]);
                    }
                } else {
                    for (int leaves : setsOfSize[2]) {
                        if (leaves & (low[0] | z)) continue;
                        Edges path = pairs[leaves | z] ^ pairs[leaves];
                        if (!after.allows(path)) continue;
                        other[3] = {x, y, leaves | z};
                        match(after.add(path), ALL ^ low[0] ^ leaves);
                    }
                }
            }
        }
    }

    // Each fixed player must meet the nine remaining axes in three triples.
    void mixed(int i, Capacity c) {
        if (i == 3) return lows(c);
        for (const Three &p : partitions[order[i]]) {
            if (!c.allows(p.edges)) continue;
            auto [x, y, z] = p.groups;
            if (triple[x] || triple[y] || triple[z]) continue;
            other[i] = p.groups;
            triple[x] = triple[y] = triple[z] = true;
            mixed(i+1, c.add(p.edges));
            triple[x] = triple[y] = triple[z] = false;
        }
    }

    // Exhaust one axis at a time. Within its branch take fours in
    // increasing order to avoid generating all permutations.
    void fours(int depth, int available, Capacity c, int axis = -1, int start = 0) {
        if (depth == 6 - extraFours/2) {
            if (available) throw logic_error("unfilled axis");
            ++count.fours;
            return mixed(0, c);
        }
        if (axis < 0) {
            int best = -1;
            for (int r = available; r; r -= bit(r)) {
                int i = first(r);
                int score = 11*need[i] + __builtin_popcountll(incident[i] & c.twice);
                if (score > best) best = score, axis = i;
            }
        }
        const auto &choices = options[axis];
        for (int j = start; j < int(choices.size()); ++j) {
            int q = choices[j];
            if ((q & available) != q || !c.allows(pairs[q]) || clash(q)) continue;
            four[depth] = q;
            mark(q, true);
            int next = available;
            for (int r = q; r; r -= bit(r))
                if (!--need[first(r)]) next ^= bit(r);
            if (need[axis]) fours(depth+1, next, c.add(pairs[q]), axis, j+1);
            else fours(depth+1, next, c.add(pairs[q]));
            for (int r = q; r; r -= bit(r)) ++need[first(r)];
            mark(q, false);
        }
    }

    int read(int size) {
        int m;
        if (!(cin >> m) || m <= 0 || m > ALL || sizeOf(m) != size)
            throw runtime_error("bad axis set");
        return m;
    }

    void run(int ep, int ef) {
        extraPairs = ep;
        extraFours = ef;
        int inside, transverse;
        if (!(cin >> inside >> transverse) || (inside != 1 && inside != 3)
            || (transverse != 5 && transverse != 6))
            throw runtime_error("invalid fixed weeks");
        ++count.inputs;
        bool path = extraPairs % 4 == 0;
        low[0] = read((path ? 3 : 5) + extraPairs);
        low[1] = read(path ? 4 : 2);
        for (int &m : seen) m = read(2);
        Capacity c;
        for (int i = 0; i < extraPairs; ++i) single[i] = read(1);
        for (int i = 0; i < extraFours + inside; ++i) {
            int q = read(2);
            if (i < extraFours) whole[i] = q;
            Edges e = pairs[q];
            if (!c.allows(e)) throw runtime_error("repeated internal group");
            c = c.add(e).add(e);
        }
        for (int i = 0; i < transverse; ++i) {
            int q = read(4);
            if (clash(q) || !c.allows(pairs[q])) throw runtime_error("bad fixed week");
            mark(q, true);
            c = c.add(pairs[q]);
        }
        int support = 0, total = 0;
        for (int i = 0; i < N; ++i) {
            // Six appearances less two lows and three fixed opponents,
            // crediting those already dealt with in stationary groups.
            need[i] = 1;
            for (int m : low) need[i] += (m >> i) & 1;
            for (int m : seen) need[i] += (m >> i) & 1;
            for (int j = 0; j < extraPairs; ++j) need[i] -= (single[j] >> i) & 1;
            for (int j = 0; j < extraFours; ++j) need[i] -= (whole[j] >> i) & 1;
            if (need[i] < 0) return;
            if (need[i]) support |= 1 << i;
            total += need[i];
        }
        if (total != 4*(6 - extraFours/2)) throw logic_error("bad four count");
        for (int q : setsOfSize[4]) if (!clash(q) && c.allows(pairs[q]))
            for (int r = q; r; r -= bit(r)) options[first(r)].push_back(q);
        for (int i = 0; i < 3; ++i) {
            int axes = ALL ^ seen[i];
            for (int a = axes; a; a = (a-1) & axes) {
                if (sizeOf(a) != 3 || triple[a]) continue;
                int rest = axes ^ a;
                for (int b = rest; b > a; b = (b-1) & rest) {
                    int d = rest ^ b;
                    if (sizeOf(b) != 3 || b > d || triple[b] || triple[d]) continue;
                    Edges e = pairs[a] | pairs[b] | pairs[d];
                    if (c.allows(e)) partitions[i].push_back({{a, b, d}, e});
                }
            }
        }
        sort(order, order+3, [&](int a, int b) {
            return partitions[a].size() < partitions[b].size();
        });
        fours(0, support, c);
    }
};

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    init();
    map<string, Counts> totals;
    int paw, ep, ef;
    while (cin >> paw) {
        if (!(cin >> ep >> ef) || ep < 0 || ep > 6 || ep % 2 || (ef != 0 && ef != 2)
            || (paw != 0 && paw != 1)) throw runtime_error("invalid header");
        string name = paw ? "paw" : "star";
        if (ep || ef) name = "extra " + to_string(ep) + "/" + to_string(ef);
        Search(totals[name]).run(ep, ef);
    }
    bool failed = !cin.eof() || totals.empty();
    for (const auto &[name, counts] : totals) {
        cout << name << " ";
        counts.report();
        if (counts.survivors) failed = true;
    }
    return failed;
}
