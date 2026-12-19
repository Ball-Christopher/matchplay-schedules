// Six weeks on 25 players, in two orbits of length three.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <ctime>
#include <iostream>
#include <vector>
using namespace std;
using Bits = __uint128_t;
constexpr int ALL = (1 << 25) - 1;
int bit(int x) { return 1 << x; }
int low(int m) { return __builtin_ctz(m); }
int count(int m) { return __builtin_popcount(m); }
int fixedCount, moving;
int rotatePlayer(int x, int d) { return x >= moving ? x : x / 3 * 3 + (x + d) % 3; }
Bits edge[25][25];
Bits pairs(int m) {
    Bits b = 0;
    for (int a = m; a; a &= a - 1)
        for (int z = a & (a - 1); z; z &= z - 1) {
            Bits e = edge[low(a)][low(z)];
            if (!e || (b & e))
                return 0;
            b |= e;
        }
    return b;
}
void setup(int f) {
    moving = 25 - f;
    fixedCount = f;
    int n = 0;
    for (auto &r : edge)
        fill(r, r + 25, 0);
    for (int i = 0; i < moving; i++)
        for (int j = i + 1; j < 25; j++)
            if (!edge[i][j]) {
                Bits b = Bits(1) << n++;
                for (int d = 0; d < 3; d++) {
                    int a = rotatePlayer(i, d), z = rotatePlayer(j, d);
                    edge[a][z] = edge[z][a] = b;
                }
            }
    assert(n == (300 - f * (f - 1) / 2) / 3);
}
using Week = array<int, 7>;
using Code = array<int, 8>;
vector<Week> first;
Week w{};
Code rows{};
int cap[7];
int norm(int a, int b, int c) {
    return min({100 * a + 10 * b + c, 100 * b + 10 * c + a, 100 * c + 10 * a + b});
}
long long raw;
// Rotate and sort each moving triple as a cyclic word of group
// indices. A change of generator reverses every word at once.
bool canonical() {
    Week p = {0, 1, 2, 3, 4, 5, 6};
    do {
        for (int reverse = 0; reverse < 2; reverse++) {
            Code image{};
            for (int i = 0; i < moving / 3; i++) {
                int x = rows[i];
                int a = p[x / 100], b = p[x / 10 % 10], c = p[x % 10];
                image[i] = reverse ? norm(a, c, b) : norm(a, b, c);
            }
            sort(image.begin(), image.begin() + moving / 3);
            if (image < rows)
                return false;
        }
    } while (next_permutation(p.begin() + (fixedCount == 1 ? 3 : 2),
                              p.begin() + (fixedCount == 1 ? 7 : 6)));
    return true;
}
vector<int> types;
void makeFirst(int x, int start, Bits used) {
    if (x == moving) {
        raw++;
        if (canonical())
            first.push_back(w);
        return;
    }
    for (int i = start; i < (int)types.size(); i++) {
        int t = types[i], a = t / 100, b = t / 10 % 10, c = t % 10;
        int blocks[3] = {a, b, c};
        if (!cap[a] || !cap[b] || !cap[c] || (a == b && cap[a] < 2) || (b == c && cap[b] < 2) ||
            (a == c && cap[a] < 2))
            continue;
        if (a > 0 && cap[0])
            break;
        if (a > 1 && cap[1])
            break;
        Bits next = used;
        int j = 0;
        for (; j < 3; j++) {
            int k = blocks[j];
            bool ok = true;
            for (int m = w[k]; m; m &= m - 1) {
                Bits e = edge[x + j][low(m)];
                if (next & e) {
                    ok = false;
                    break;
                }
                next |= e;
            }
            if (!ok)
                break;
            w[k] |= bit(x + j);
            cap[k]--;
        }
        if (j == 3) {
            rows[x / 3] = t;
            makeFirst(x + 3, i, next);
        }
        while (j) {
            --j;
            int k = blocks[j];
            w[k] ^= bit(x + j);
            cap[k]++;
        }
    }
}
void generate() {
    first.clear();
    types.clear();
    w = {};
    rows = {};
    raw = 0;
    cap[0] = 2;
    cap[1] = 3;
    for (int i = 2; i < 7; i++) {
        cap[i] = 4;
        if (i < 2 + fixedCount) {
            w[i] = bit(moving + i - 2);
            cap[i]--;
        }
    }
    for (int a = 0; a < 7; a++)
        for (int b = 0; b < 7; b++)
            for (int c = 0; c < 7; c++) {
                if (a == b && b == c)
                    continue;
                if ((a == b || a == c) && a < 2 + fixedCount)
                    continue;
                if (b == c && b < 2 + fixedCount)
                    continue;
                if (norm(a, b, c) == 100 * a + 10 * b + c)
                    types.push_back(norm(a, b, c));
            }
    makeFirst(0, 0, 0);
    cerr << "fixed " << fixedCount << " before permutations " << raw << " starters " << first.size()
         << " seconds " << double(clock()) / CLOCKS_PER_SEC << endl;
}
bool paths;
struct Group {
    Bits edges;
    int mask;
    int center = -1;
};
int center = -1;
// Bits 0..99 mark orbits of scored pairs. Bits 100..107 reserve
// moving triples for degree-one roles in the second starter.
Bits lowRows(int mask) {
    Bits b = 0;
    for (; mask; mask &= mask - 1)
        b |= Bits(1) << (100 + low(mask) / 3);
    return b;
}
vector<Group> by[27];
long long survive;
Week initial, second;
int orbit(int);
int adj[25];
long long passed;
bool fits(int m, int n) {
    if (!n)
        return true;
    if (count(m) < 3 * n)
        return false;
    for (int a = m; a; a &= a - 1) {
        if (count(a) < 3 * n)
            return false;
        int x = low(a);
        for (int b = a & adj[x]; b; b &= b - 1)
            for (int c = b & adj[low(b)]; c; c &= c - 1) {
                if (n == 1 || fits(a ^ (bit(x) | bit(low(b)) | bit(low(c))), n - 1))
                    return true;
            }
    }
    return false;
}
int rot(int m) {
    int z = m & ~(bit(moving) - 1);
    for (m &= bit(moving) - 1; m; m &= m - 1)
        z |= bit(rotatePlayer(low(m), 1));
    return z;
}
Bits prior;
int firstLow[25];

#ifdef REGROUP
#include "regroup.h"
#else
void done(Bits used) {
    survive++;
    // A fixed point has only one remaining three-opponent appearance.
    // For each moving row, check one member and multiply any deficit by three.
    int pairMask = second[fixedCount] & ALL, trioMask = second[fixedCount + 1] & ALL;
    used |= prior;
    for (int x = 0; x < 25; x += x < moving ? 3 : 1) {
        int m = ALL ^ bit(x);
        for (int y = 0; y < 25; y++)
            if (edge[x][y] & used)
                m ^= bit(y);
        adj[x] = m;
        if (x < moving) {
            adj[x + 1] = rot(m);
            adj[x + 2] = rot(adj[x + 1]);
        }
    }
    int budget = 3;
    for (int x = 0; x < 25; x += x < moving ? 3 : 1) {
        int n = firstLow[x] + (x < moving ? count((pairMask | trioMask) & (7 << x)) : 0);

        while (n && !fits(adj[x], n)) {
            budget -= x < moving ? 3 : 1;
            if (budget < 0)
                return;
            n--;
        }
    }
    passed++;
    cout << fixedCount;
    for (int m : initial)
        cout << " " << m;
    // Keep the file independent of how the library sorts tied columns.
    Week output = second;
    sort(output.begin() + fixedCount + 2, output.end());
    for (int m : output)
        cout << " " << (m & ALL);
    cout << " " << center << "\n";
}
#endif
int compress(int m) {
    // Four occupied bits in the 24 moving players.
    int a = low(m);
    m &= m - 1;
    int b = low(m);
    m &= m - 1;
    int c = low(m);
    m &= m - 1;
    return ((a * 24 + b) * 24 + c) * 24 + low(m);
}
Bits lastFour[24 * 24 * 24 * 24];
void develop(int d, int left, Bits used) {

    if (d == 6) {
        Bits e = lastFour[compress(left)];
        if (e && !(e & used)) {
            second[6] = left;
            done(used | e);
        }
        return;
    }
    int x = d < fixedCount        ? moving + d
            : d == fixedCount     ? 25
            : d == fixedCount + 1 ? 26
                                  : low(left);
    for (auto q : by[x])
        if (!(q.mask & ~left) && !(q.edges & used)) {
            second[d] = q.mask;
            if (q.mask & bit(26))
                center = q.center;
            develop(d + 1, left ^ q.mask, used | q.edges);
        }
}
int orbit(int m) {
    int z = 0;
    for (; m; m &= m - 1)
        z |= 7 << (low(m) / 3 * 3);
    return z;
}
vector<Group> all;
void lists() {
    all.clear();
    for (int a = 0; a < 25; a++)
        for (int b = a + 1; b < 25; b++) {
            int m = bit(a) + bit(b);
            if (b < moving && a / 3 != b / 3)
                all.push_back({pairs(m) | lowRows(m), m | bit(25)});
            for (int c = b + 1; c < 25; c++) {
                int t = m + bit(c);
                if (c < moving) {
                    if (!paths && count(orbit(t)) == 9)
                        all.push_back({pairs(t), t | bit(26)});
                    if (paths)
                        for (int z : {a, b, c}) {
                            int ends = t ^ bit(z);
                            if (count(orbit(ends)) != 6)
                                continue;
                            Bits e = edge[z][low(ends)], h = edge[z][low(ends & (ends - 1))];
                            if (e != h)
                                all.push_back({e | h | lowRows(ends), t | bit(26), z});
                        }
                }
                for (int d = c + 1; d < 25; d++) {
                    int q = t + bit(d);
                    Bits e = pairs(q);
                    if (e)
                        all.push_back({e, q});
                }
            }
        }
}
// When just one player is fixed, the remaining six groups branch widely.
// Sort the columns once for each fixed group. Each possible remaining
// group belongs to the list of its earliest column in this order.
using Word = uint64_t;
constexpr int W = 64;
struct Entry {
    Bits edges;
    int mask, ordered, center;
    Word ok[W];
};
Entry entry[64 * W];
int from[27], to[27];
int seq[27], rankOf[27];
vector<Group> options;
// The 27 other columns are the players and the pair and trio slots.
// A row in hits contains every candidate that uses that column.
Word hits[136][W];
int lo128(Bits b) {
    return (Word)b ? __builtin_ctzll((Word)b) : 64 + __builtin_ctzll((Word)(b >> 64));
}
Bits picked[7];
int centers[7];
template <int D>
void choose(int left, const Word *a = nullptr, const Word *b = nullptr, const Word *c = nullptr,
            const Word *e = nullptr, const Word *f = nullptr) {
    int x = low(left);
    for (int j = from[x]; j < to[x]; j++) {
        Word choices = ~Word(0);
        if constexpr (D >= 2)
            choices &= a[j];
        if constexpr (D >= 3)
            choices &= b[j];
        if constexpr (D >= 4)
            choices &= c[j];
        if constexpr (D >= 5)
            choices &= e[j];
        if constexpr (D >= 6)
            choices &= f[j];
        for (; choices; choices &= choices - 1) {
            auto &q = entry[j * 64 + __builtin_ctzll(choices)];
            if constexpr (D == 1) {
                if (!q.mask)
                    break;
            }

            second[D] = q.mask;
            picked[D] = q.edges;
            centers[D] = q.center;
            if constexpr (D == 6) {
                Week tmp = second;
                Bits used = 0;
                int k = 3;
                for (int i = 0; i < 7; i++) {
                    int m = tmp[i];
                    used |= picked[i];
                    if (m & bit(26))
                        center = centers[i];
                    if (m & bit(25))
                        second[1] = m;
                    else if (m & bit(26))
                        second[2] = m;
                    else if (m != tmp[0])
                        second[k++] = m;
                }
                done(used);
                second = tmp;
            } else
                choose<D + 1>(left ^ q.ordered, q.ok, a, b, c, e);
        }
    }
}
void fast(Group fixed) {
    int left = (bit(27) - 1) ^ fixed.mask;
    second[0] = fixed.mask;
    picked[0] = fixed.edges;
    options.clear();
    int sizes[27]{};

    for (int h = 0; h < 27; h++)
        if (h != 24)
            for (auto q : by[h]) {
                if ((q.mask & fixed.mask) || (q.edges & fixed.edges))
                    continue;
                options.push_back(q);
                for (int t = q.mask; t; t &= t - 1)
                    sizes[low(t)]++;
            }
    int n = 0;
    for (int t = left; t; t &= t - 1)
        seq[n++] = low(t);
    sort(seq, seq + n, [&](int a, int b) { return sizes[a] < sizes[b]; });
    if (!sizes[seq[0]])
        return;
    for (int j = 0; j < n; j++)
        rankOf[seq[j]] = j;
    int total[27]{}, next[27];
    for (auto &q : options) {
        int ord = 0;
        for (int t = q.mask; t; t &= t - 1)
            ord |= bit(rankOf[low(t)]);
        total[low(ord)]++;
    }
    int words = 0;
    for (int i = 0; i < n; i++) {
        from[i] = words;
        next[i] = words * 64;
        words += (total[i] + 63) / 64;
        to[i] = words;
    }
    assert(words <= W);
    for (auto &h : hits)
        fill(h, h + words, 0);
    Word valid[W] = {};
    for (auto q : options) {
        int ord = 0;
        for (int t = q.mask; t; t &= t - 1)
            ord |= bit(rankOf[low(t)]);
        int i = next[low(ord)]++, j = i / 64;
        Word sel = Word(1) << (i % 64);
        auto &r = entry[i];
        r.ordered = ord;
        r.mask = q.mask;
        r.edges = q.edges;
        r.center = q.center;
        valid[j] |= sel;
        for (int t = q.mask; t; t &= t - 1)
            hits[108 + low(t)][j] |= sel;
        for (Bits t = q.edges; t; t &= t - 1)
            hits[lo128(t)][j] |= sel;
    }
    if (next[0] < to[0] * 64)
        entry[next[0]].mask = 0;
    for (int i = 0; i < n; i++)
        for (int h = from[i] * 64; h < next[i]; h++) {
            auto &r = entry[h];
            int m = r.mask;
            int ids[10], k = 0;
            for (int t = m; t; t &= t - 1)
                ids[k++] = 108 + low(t);
            for (Bits t = r.edges; t; t &= t - 1)
                ids[k++] = lo128(t);
            for (int j = to[i]; j < words; j++) {
                Word z = 0;
                for (int l = 0; l < k; l++)
                    z |= hits[ids[l]][j];
                r.ok[j] = valid[j] & ~z;
            }
        }
    choose<1>(bit(n) - 1);
}

void run(Week a) {
    initial = a;
    for (auto &l : by)
        l.clear();
    Bits taken = 0;
    for (int m : a) {
        Bits b = pairs(m);
        assert(b && !(taken & b));
        taken |= b;
    }
    int forbid1 = orbit(a[0]), forbid2 = orbit(a[1]);
    prior = taken;
    for (int x = 0; x < 25; x++)
        firstLow[x] = 1 + !!(bit(x) & forbid1) + !!(bit(x) & forbid2);
    for (auto q : all) {
        if (fixedCount == 4 && q.mask < bit(moving))
            lastFour[compress(q.mask)] = (q.edges & taken) ? 0 : q.edges;
        if (q.edges & taken)
            continue;
        int m = q.mask;
        if ((m & bit(25)) && (m & forbid1))
            continue;
        if (m & bit(26)) {
            if (q.center < 0) {
                if (m & forbid2)
                    continue;
            } else if ((bit(q.center) & forbid2) || ((m ^ bit(q.center)) & forbid1))
                continue;
        }
        // Rotate second starter to fix the first moving member of
        // the quartet containing the first fixed point.
        if (m & bit(moving)) {
            if (low(m) % 3)
                continue;
        }
        if (m >= bit(moving))
            by[31 - __builtin_clz(m)].push_back(q);
        else
            by[low(m)].push_back(q);
    }
    // Four fixed players leave a forced last quartet after the pair and trio.
    if (fixedCount == 1) {
        for (auto q : by[24])
            fast(q);
        return;
    }
    develop(0, bit(27) - 1, 0);
}
int main(int argc, char **argv) {
    int id = argc > 1 ? atoi(argv[1]) : 0, parts = argc > 2 ? atoi(argv[2]) : 1;
    assert(id >= 0 && id < parts && argc <= 4);
    paths = argc > 3 && atoi(argv[3]);
#ifdef REGROUP
    assert(!paths); // Only ordinary starters are used for the regrouping test.
#endif
    for (int f : {4, 1}) {
        fill(lastFour, lastFour + 24 * 24 * 24 * 24, 0);
        setup(f);
        generate();
        lists();
        passed = survive = 0;
#ifdef REGROUP
        fullpack = withD = withT = 0;
#endif

        int n = 0;
        for (int i = id; i < (int)first.size(); i += parts) {
            run(first[i]);
            ++n;
            if (n % 300 == 0)
                cerr << "progress " << n << " prefixes " << survive << " local " << passed
                     << " seconds " << double(clock()) / CLOCKS_PER_SEC << endl;
        }
        cerr << "result " << f << " " << n << " " << survive << " " << passed
#ifdef REGROUP
             << " pack " << fullpack << " diamond " << withD << " triangle " << withT
#endif
             << " seconds " << double(clock()) / CLOCKS_PER_SEC << endl;
    }
}
