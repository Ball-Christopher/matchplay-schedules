// Complete the group orbits from stationary.py. No week need be preserved.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <map>
#include <memory>
#include <stdexcept>
#include <string>
#include <vector>

using namespace std;
using Edges = uint64_t; // 55 unordered pairs of distinct axes
constexpr int N = 11, MAX = (1 << N) - 1;
int ALL;
Edges ALL_EDGES;
int sizeOf(int m) { return __builtin_popcount(m); }
int first(int m) { return __builtin_ctz(m); }
int bit(int m) { return m & -m; }

struct Capacity {
    Edges once = 0, twice = 0; // at least one, or both, edge orbits used

    bool allows(Edges e) const { return !(twice & e); }
    Capacity add(Edges e) const { return {once | e, twice | (once & e)}; }
};

int endpoints[55];
Edges pairs[MAX + 1], incident[N];
vector<int> setsOfSize[5];

void init(int n) {
    ALL = (1 << n) - 1;
    ALL_EDGES = (Edges(1) << (n * (n - 1) / 2)) - 1;
    int i = 0;
    for (int q = 1; q <= ALL; ++q) {
        if (sizeOf(q) <= 4) setsOfSize[sizeOf(q)].push_back(q);
        if (sizeOf(q) == 2) {
            endpoints[i] = q;
            Edges e = Edges(1) << i++;
            for (int r = q; r; r -= bit(r)) incident[first(r)] |= e;
            for (int m = q; m <= ALL; ++m)
                if ((m & q) == q) pairs[m] |= e;
        }
    }
}

// A partition of at most nine axes into triples.
struct Partition {
    array<int, 3> groups{};
    Edges edges = 0;
};

vector<Partition> splits[MAX + 1];

void build(int m, int left, int depth, Partition p) {
    if (!left) {
        splits[m].push_back(p);
        return;
    }
    int a = bit(left);
    for (int r = left ^ a; r; r -= bit(r))
        for (int t = r ^ bit(r); t; t -= bit(t)) {
            int q = a | bit(r) | bit(t);
            p.groups[depth] = q;
            build(m, left ^ q, depth + 1, {p.groups, p.edges | pairs[q]});
        }
}

// A set of nine axes has 280 partitions. Precompute which partitions
// avoid a given byte of the saturated-edge mask. The intersection of
// these sets replaces the innermost loop over 280 candidate partitions.
struct Filter {
    using Bits = array<uint64_t, 5>;
    Bits ok[7][256]{};

    explicit Filter(const vector<Partition> &choices) {
        for (int j = 0; j < int(choices.size()); ++j) {
            for (int i = 0; i < 7; ++i) {
                auto byte = (choices[j].edges >> (8 * i)) & 255;
                for (int b = 0; b < 256; ++b)
                    if (!(b & byte)) ok[i][b][j / 64] |= uint64_t(1) << (j % 64);
            }
        }
    }

    Bits allowed(Edges e) const {
        Bits out = ok[0][e & 255];
        for (int i = 1; i < 7; ++i) {
            e >>= 8;
            for (int b = 0; b < 5; ++b) out[b] &= ok[i][e & 255][b];
        }
        return out;
    }
};
map<int, Filter> filters;

struct Group {
    int size, fixed, axes;
};

struct Counts {
    long long inputs = 0, fours = 0, mixed = 0, lists = 0, survivors = 0;
    void report() const {
        cout << "inputs " << inputs << " pure fours " << fours << " all high " << mixed
             << " complete lists " << lists << " survivors " << survivors << endl;
    }
};

// A batch shares the mover-only search. Each branch follows the
// axes still to meet for the next fixed player. Its leaves retain
// every input separately, including all invariant groups.
struct Tail {
    int low1, low2, pairs, paths, triangles;
    vector<Group> stationary;
};

struct Branch {
    int axes;
    const Filter *filter;
    vector<Branch> children;
    vector<Tail> tails;
};
struct Search {
    Branch root{};
    int prefix = 0, shard = 0, shards = 1, support = 0;
    Capacity initial;

    Counts &count;
    int f, n, one, pure, pairCount, pathCount, triCount;
    int low[2], seen[7]{}, need[N]{};
    vector<int> options[N];
    int order[7]{};

    bool triple[MAX + 1]{};
    int four[12]{};
    // Earlier interchangeable axes, stabilising each chosen four.
    int earlier[13][N]{};
    int fresh[13]{}; // smaller axis of each still unused isolated pair of axes
    bool reduce = false;
    array<int, 3> other[7]{};
    int trio[4]{}, matchPair[4]{};
    vector<Group> stationary;

    explicit Search(Counts &c, int fixed) : count(c), f(fixed), n((25 - f) / 2) {}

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

    // A week must cover every fixed player, one pair slot and one trio
    // slot, each once. Each axis must supply two seats. A stationary
    // group occupies both seats of every axis it touches.
    struct Row {
        int slots, axes, both;
    };
    Row rows[63]{};
    using Mask = uint64_t;
    Mask choices[10]{}, covered = 0;
    int length = 0;

    void put(Group g, bool fixed) {
        int slots = g.fixed;
        if (g.size < 4) slots |= 1 << (f + g.size - 2);
        rows[length] = {slots, g.axes, fixed ? g.axes : 0};
        Mask id = Mask(1) << length++;
        for (int r = slots; r; r -= bit(r)) choices[first(r)] |= id;
        if (!slots) choices[f + 2] |= id;
    }

    // Try all weeks containing an as yet uncovered group orbit. Once a
    // week is found its other orbits need no separate witness.
    bool fill(int depth, int left, int used, int both, Mask selected, Mask fours) {
        if (!depth) {
            if (left || both != ALL) return false;
            covered |= selected;
            return true;
        }
        Mask opts = left ? choices[first(left)] : fours;
        while (opts) {
            int j = __builtin_ctzll(opts);
            Row g = rows[j];
            if (!(g.slots & ~left) && !(g.axes & both) && !(g.both & used)) {
                int full = both | g.both | (g.axes & used);
                if (fill(depth - 1, left ^ g.slots, used | g.axes, full, selected | (Mask(1) << j),
                         left ? fours : opts))
                    return true;
            }
            opts &= opts - 1;
        }
        return false;
    }

    void weeks() {
        ++count.lists;
        length = 0;
        fill_n(choices, 10, 0);
        for (Group g : stationary) put(g, true);
        for (int i = 0; i < f; ++i)
            for (int m : other[i])
                if (m) put({4, 1 << i, m}, false);
        for (int i = 0; i < pure; ++i) put({4, 0, four[i]}, false);
        for (int i = 0; i < triCount + pathCount; ++i) put({3, 0, trio[i]}, false);
        for (int i = 0; i < pairCount; ++i) put({2, 0, matchPair[i]}, false);
        if (2 * length - int(stationary.size()) != 63) throw logic_error("wrong group total");
        covered = 0;
        for (int j = 0; j < length; ++j) {
            Mask id = Mask(1) << j;
            if (covered & id) continue;
            Row g = rows[j];
            if (!fill(6, ((1 << (f + 2)) - 1) ^ g.slots, g.axes, g.both, id, choices[f + 2]))
                return;
        }
        ++count.survivors;
        cout << "survivor";
        for (int j = 0; j < length; ++j) cout << " " << rows[j].slots << "," << rows[j].axes;
        cout << endl;
    }
    void matching(Capacity c, int free) {
        if (c.once != ALL_EDGES) return;
        int k = 0;
        Edges left = ALL_EDGES ^ c.twice;
        while (free) {
            int a = first(free);
            Edges e = incident[a] & left;
            if (!e || (e & (e - 1))) return;
            left ^= e;
            int p = endpoints[__builtin_ctzll(e)];
            if ((p & free) != p) return;
            free ^= p;
            matchPair[k++] = p;
        }
        if (!left) weeks();
    }

    // After the high groups each axis still needs at most three
    // scores. Try only its unsaturated neighbours in a triangle or path.
    void triangles(Capacity c, int axes, int free, int depth) {
        if (!axes) return matching(c, free);
        int a = first(axes);
        Edges adjacent = incident[a] & ~c.twice;
        for (Edges r = adjacent; r; r &= r - 1) {
            int ab = endpoints[__builtin_ctzll(r)];
            if (ab & ~axes) continue;
            for (Edges t = r & (r - 1); t; t &= t - 1) {
                int q = ab | endpoints[__builtin_ctzll(t)];
                if ((q & ~axes) || !c.allows(pairs[q]) || triple[q]) continue;
                trio[depth] = q;
                triangles(c.add(pairs[q]), axes ^ q, free, depth + 1);
            }
        }
    }

    void lows(Capacity c) {
        ++count.mixed;
        int axes = ALL ^ low[1], free = ALL ^ low[0];
        if (!pathCount) return triangles(c, axes, free, 0);
        for (int center = axes; center; center -= bit(center)) {
            int z = bit(center);
            Edges adjacent = incident[first(z)] & ~c.twice;
            for (Edges r = adjacent; r; r &= r - 1) {
                int ab = endpoints[__builtin_ctzll(r)];
                for (Edges t = r & (r - 1); t; t &= t - 1) {
                    int q = ab | endpoints[__builtin_ctzll(t)];
                    int leaves = q ^ z;
                    if (leaves & ~free) continue;
                    trio[triCount] = q;
                    triangles(c.add(pairs[q] ^ pairs[leaves]), axes ^ z, free ^ leaves, 0);
                }
            }
        }
    }

    void mixed(int i, Capacity c, Branch &node) {
        if (i == f) {
            for (Tail &t : node.tails) {
                low[0] = t.low1;
                low[1] = t.low2;
                pairCount = t.pairs;
                pathCount = t.paths;
                triCount = t.triangles;
                stationary.swap(t.stationary);
                lows(c);
                stationary.swap(t.stationary);
            }
            return;
        }
        int j = order[i];
        for (Branch &child : node.children) {
            const auto &parts = splits[child.axes];
            auto extend = [&](const Partition &p) {
                auto [x, y, z] = p.groups;
                if (triple[x] || triple[y] || triple[z]) return;
                other[j] = p.groups;
                for (int g : p.groups)
                    if (g) triple[g] = true;
                mixed(i + 1, c.add(p.edges), child);
                for (int g : p.groups) triple[g] = false;
            };
            if (!child.filter) {
                for (const auto &p : parts)
                    if (c.allows(p.edges)) extend(p);
            } else {
                auto allowed = child.filter->allowed(c.twice);
                for (int b = 0; b < 5; ++b)
                    for (auto bits = allowed[b]; bits; bits &= bits - 1)
                        extend(parts[64 * b + __builtin_ctzll(bits)]);
            }
        }
    }

    // Exhaust one axis at a time. Within its branch take fours in
    // increasing order to avoid generating all permutations.
    void fours(int depth, int available, Capacity c, int axis = -1, int start = 0) {
        if (depth == pure) {
            if (available) throw logic_error("unfilled axis");
            ++count.fours;
            return mixed(0, c, root);
        }
        if (axis < 0) {
            int best = -1;
            for (int r = available; r; r -= bit(r)) {
                int i = first(r);
                int score = 11 * need[i] + __builtin_popcountll(incident[i] & c.twice);
                if (score > best) best = score, axis = i;
            }
        }
        const auto &choices = options[axis];
        for (int j = start; j < int(choices.size()); ++j) {
            int q = choices[j];
            if ((q & available) != q || !c.allows(pairs[q]) || clash(q)) continue;
            // Partition the same depth-two prefixes across all workers.
            if (shards > 1 && depth == 1 && (prefix++) % shards != shard) continue;
            // Within each class of still interchangeable axes choose
            // the smallest labels first. The pivot is the first in its
            // class because the pivot score ties and we scan upwards.
            if (reduce) {
                int required = 0;
                for (int r = q; r; r -= bit(r)) required |= earlier[depth][first(r)];
                if (required & ~q) continue;
                // An isolated pair can first be touched only at its
                // smaller axis. Introduce those axes in increasing order.
                int rest = fresh[depth] & ~q;
                if (rest && (fresh[depth] & q) >= bit(rest)) continue;
                fresh[depth + 1] = rest;
                for (int i = 0; i < n; ++i)
                    earlier[depth + 1][i] = earlier[depth][i] & ((q >> i & 1) ? q : ~q);
            }
            four[depth] = q;
            mark(q, true);
            int next = available;
            for (int r = q; r; r -= bit(r))
                if (!--need[first(r)]) next ^= bit(r);
            if (need[axis])
                fours(depth + 1, next, c.add(pairs[q]), axis, j + 1);
            else
                fours(depth + 1, next, c.add(pairs[q]));
            for (int r = q; r; r -= bit(r)) ++need[first(r)];
            mark(q, false);
        }
    }

    void read(bool batch) {
        int num;
        if (!(cin >> one >> pure >> pairCount >> pathCount >> triCount >> low[0] >> low[1]))
            throw runtime_error("bad header");
        if (sizeOf(low[0]) + 2 * (pairCount + pathCount) != n ||
            sizeOf(low[1]) + 3 * triCount + pathCount != n || pathCount > 1 || pairCount > 4 ||
            triCount > 3 || pure > 12)
            throw runtime_error("incorrect group counts");
        int mixedCount = 0;
        for (int i = 0; i < f; ++i) {
            if (!(cin >> seen[i]) || (seen[i] & ~ALL)) throw runtime_error("bad axis mask");
            int axes = ALL ^ seen[i];

            mixedCount += sizeOf(axes) / 3;
            order[i] = i;
            if (splits[ALL ^ seen[i]].empty()) throw runtime_error("bad mixed groups");
        }
        if (!batch)
            sort(order, order + f, [&](int a, int b) {
                if (sizeOf(seen[a]) != sizeOf(seen[b])) return sizeOf(seen[a]) > sizeOf(seen[b]);
                return seen[a] > seen[b];
            });
        if (!(cin >> num) || 2 * mixedCount != one ||
            num + one + 2 * (pure + triCount + pathCount + pairCount) != 63)
            throw runtime_error("bad group total");
        Capacity c;
        for (int i = 0; i < num; ++i) {
            Group g;
            if (!(cin >> g.size >> g.fixed >> g.axes) || (g.fixed >> f) || (g.axes & ~ALL) ||
                g.size != sizeOf(g.fixed) + 2 * sizeOf(g.axes))
                throw runtime_error("invalid group");
            if (!c.allows(pairs[g.axes])) throw runtime_error("axis score repeated");
            c = c.add(pairs[g.axes]).add(pairs[g.axes]);
            stationary.push_back(g);
        }
        ++count.inputs;
        initial = c;
        int total = 0;
        for (int i = 0; i < n; ++i) {
            need[i] = 7 - f;
            for (int m : low) need[i] += (m >> i) & 1;
            for (int j = 0; j < f; ++j) need[i] += (seen[j] >> i) & 1;
            for (Group g : stationary) need[i] -= (g.axes >> i) & 1;
            if (need[i] < 0 || need[i] > pure) throw runtime_error("axis quota");
            if (need[i]) support |= 1 << i;
            total += need[i];
        }
        if (total != 4 * pure) throw runtime_error("pure appearance total");
    }

    void append(const Search &s) {
        if (pure != s.pure || !equal(need, need + n, s.need) || initial.once != s.initial.once ||
            initial.twice != s.initial.twice)
            throw runtime_error("incompatible inputs");
        Branch *node = &root;
        for (int k = 0; k < f; ++k) {
            int axes = ALL ^ s.seen[order[k]];
            auto &children = node->children;
            auto it = find_if(children.begin(), children.end(),
                              [axes](const Branch &b) { return b.axes == axes; });
            if (it == children.end()) {
                const Filter *filter = nullptr;
                if (sizeOf(axes) == 9)
                    filter = &filters.try_emplace(axes, splits[axes]).first->second;
                children.push_back({axes, filter, {}, {}});
                node = &children.back();
            } else
                node = &*it;
        }
        node->tails.push_back(
            {s.low[0], s.low[1], s.pairCount, s.pathCount, s.triCount, s.stationary});
    }

    bool interchangeable(int i, int j) const {
        int ij = (1 << i) | (1 << j);
        auto swapAxes = [ij](int m) { return sizeOf(m & ij) == 1 ? m ^ ij : m; };
        for (int m : low)
            if (swapAxes(m) != m) return false;
        for (int k = 0; k < f; ++k)
            if (swapAxes(seen[k]) != seen[k]) return false;
        map<array<int, 3>, int> delta;
        for (Group g : stationary) {
            ++delta[{g.size, g.fixed, g.axes}];
            --delta[{g.size, g.fixed, swapAxes(g.axes)}];
        }
        for (const auto &item : delta)
            if (item.second) return false;
        return true;
    }

    void run(bool useTwins) {
        Capacity c = initial;
        for (int q : setsOfSize[4])
            if ((q & support) == q && c.allows(pairs[q]))
                for (int r = q; r; r -= bit(r)) options[first(r)].push_back(q);
        if (useTwins) {
            // Two axes in a single invariant mover foursome can
            // exchange roles as a pair with any other such isolated
            // pair. Neither axis has any further distinguishing data.
            int used = low[0] | low[1];
            for (int j = 0; j < f; ++j) used |= seen[j];
            for (const Group &g : stationary) {
                if (sizeOf(g.axes) != 2 || (g.axes & used)) continue;
                bool isolated = true;
                for (const Group &h : stationary)
                    if (&h != &g && (g.axes & h.axes)) isolated = false;
                if (isolated) fresh[0] |= bit(g.axes);
            }
            for (int i = 0; i < n; ++i)
                for (int j = 0; j < i; ++j) {
                    if (interchangeable(i, j)) {
                        earlier[0][i] |= 1 << j;
                        reduce = true;
                    }
                }
        }
        fours(0, support, c);
    }
};

int main(int argc, char **argv) {
    bool twins = argc == 2 && string(argv[1]) == "--twins";
    bool batch = (argc == 2 || argc == 4) && string(argv[1]) == "--batch";
    if (argc != 1 && !twins && !batch)
        throw runtime_error("usage: search [--twins | --batch [index total]]");
    unique_ptr<Search> shared;
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    map<int, Counts> totals;
    int f;
    while (cin >> f) {
        if (f != 3 && f != 5 && f != 7) throw runtime_error("invalid fixed count");
        if (!ALL) {
            init((25 - f) / 2);
            for (int q = 0; q <= ALL; ++q)
                if (sizeOf(q) % 3 == 0 && sizeOf(q) <= 9) build(q, q, 0, {});
        }
        if (f != 25 - 2 * sizeOf(ALL)) throw runtime_error("different player counts");
        int kind;
        if (!(cin >> kind) || (kind != 0 && kind != 1)) throw runtime_error("bad type");
        Search s(totals[batch ? 2 : kind], f);
        s.read(batch);
        if (batch) {
            if (!shared) shared = make_unique<Search>(s);
            shared->append(s);
        } else {
            s.append(s);
            s.run(twins);
        }
    }
    if (shared) {
        if (argc == 4) {
            shared->shard = stoi(argv[2]);
            shared->shards = stoi(argv[3]);
            if (shared->shard < 0 || shared->shard >= shared->shards || shared->pure < 2)
                throw runtime_error("bad shard");
        }
        shared->run(false);
    }
    bool failed = !cin.eof() || totals.empty();
    for (const auto &[name, counts] : totals) {
        cout << (name == 2 ? "batch" : name ? "paw" : "star") << " ";
        counts.report();
        if (counts.survivors) failed = true;
    }
    return failed;
}
