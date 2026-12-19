// Project four starting weeks to rows, match pairs of starts, then lift
// to actual players over GF(2). The last week pairs rows 0 and 1, etc.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdio>
#include <cstdlib>
#include <unordered_map>
#include <vector>
using namespace std;
using M = unsigned long long;
using W = array<unsigned char, 7>;
int pc(M x) { return __builtin_popcountll(x); }
int low(M x) { return __builtin_ctzll(x); }
int edges[8][8], co[256];
vector<int> parts[8];
int rem[8];
int rows, minEdges, ALL;
int moving, fixedCount, single;
// Fixed players lie together in the last final foursome. Indices
// below moving represent pairs. The rest represent one fixed player.
int block(int x) { return fixedCount && x >= 4 ? 2 : x / 2; }
// A row permutation permutes the final foursomes and may swap the
// two rows in any of them. Use byte lookups to permute edge sets.
struct Perm {
    int v[256], e[3][256];
    int mask(int m) const { return e[0][m & 255] | e[1][(m >> 8) & 255] | e[2][m >> 16]; }
    W image(W w) const {
        for (auto &g : w)
            g = v[g];
        sort(w.begin(), w.end());
        return w;
    }
};
vector<Perm> perms;
void init() {
    int k = 0;
    for (int i = 0; i < rows; i++)
        for (int j = i + 1; j < rows; j++)
            if (block(i) != block(j)) {
                if (j >= moving)
                    single |= 1 << k;
                edges[i][j] = edges[j][i] = 1 << k++;
            }
    ALL = (1 << k) - 1;
    for (int p = 1; p < (1 << rows); p++)
        if (!(p & (p >> 1) & 85) && (!fixedCount || pc(p >> 4) <= 1)) {
            parts[low(p)].push_back(p);
            for (int a = p; a; a &= a - 1)
                for (int b = a & (a - 1); b; b &= b - 1)
                    co[p] |= edges[low(a)][low(b)];
        }
    auto add = [](Perm &p) {
        for (int i = 1; i < 256; i++)
            p.v[i] = p.v[i & (i - 1)] | p.v[i & -i];
        for (int i = 0; i < rows; i++)
            for (int j = i + 1; j < rows; j++)
                if (block(i) != block(j)) {
                    int x = low(edges[i][j]);
                    p.e[x / 8][1 << (x % 8)] = co[p.v[(1 << i) | (1 << j)]];
                }
        for (auto &r : p.e)
            for (int i = 1; i < 256; i++)
                r[i] = r[i & (i - 1)] | r[i & -i];
        perms.push_back(p);
    };
    if (fixedCount) {
        array<int, 8> f{0, 1, 2, 3, 4, 5, 6, 7};
        do {
            bool ok = true;
            for (int i = 0; i < rows; i++) {
                if ((i < moving) != (f[i] < moving))
                    ok = false;
                for (int j = 0; j < i; j++)
                    if ((block(i) == block(j)) != (block(f[i]) == block(f[j])))
                        ok = false;
            }
            if (!ok)
                continue;
            Perm p{};
            for (int i = 0; i < rows; i++)
                p.v[1 << i] = 1 << f[i];
            add(p);
        } while (next_permutation(f.begin(), f.begin() + rows));
        return;
    }
    for (array<int, 4> f{0, 1, 2, 3};;) {
        for (int h = 0; h < (1 << (rows / 2)); h++) {
            Perm p{};
            for (int i = 0; i < rows; i++)
                p.v[1 << i] = 1 << (2 * f[i / 2] + ((i & 1) ^ ((h >> (i / 2)) & 1)));
            add(p);
        }
        if (!next_permutation(f.begin(), f.begin() + rows / 2))
            break;
    }
}
struct Week {
    W w;
    int used, rep;
    vector<int> stab;
};
vector<Week> base[16];
W row;
// Each projected group contains at most one row per final foursome.
// A row pair repeated in one start would have equal parity both times.
void visit(int i, int h, int l, int used, int d) {
    int cnt = pc(used);
    if (cnt > minEdges + 4)
        return;
    if (i == 7) {
        if (l || (minEdges == 11 && !d))
            return;
        W w = row;
        sort(w.begin(), w.end());
        base[cnt].push_back({w, used, -1, {}});
        return;
    }
    if (l == 0 || l > 4 * (7 - i))
        return;
    while (!rem[h])
        h++;
    for (int p : parts[h]) {
        if (i && row[i - 1] && low(row[i - 1]) == h && row[i - 1] > p)
            continue;
        if (co[p] & used)
            continue;
        bool ok = true;
        for (int a = p; a; a &= a - 1)
            if (!rem[low(a)])
                ok = false;
        if (!ok)
            continue;
        row[i] = p;
        for (int a = p; a; a &= a - 1)
            --rem[low(a)];
        visit(i + 1, h, l - pc(p), used | co[p], d + (pc(p) == 2));
        for (int a = p; a; a &= a - 1)
            ++rem[low(a)];
    }
}
M key(W w) {
    M k = 0;
    for (int g : w)
        k = k * 256 + g;
    return k;
}
void classify(int cnt) {
    auto &v = base[cnt];
    unordered_map<M, int> inv;
    for (int i = 0; i < int(v.size()); i++)
        inv.emplace(key(v[i].w), i);
    assert(inv.size() == v.size());
    int n = 0;
    for (int i = 0; i < int(v.size()); i++)
        if (v[i].rep < 0) {
            n++;
            for (int j = 0; j < int(perms.size()); j++) {
                int z = inv.at(key(perms[j].image(v[i].w)));
                v[z].rep = i;
                if (z == i)
                    v[i].stab.push_back(j);
            }
        }
    fprintf(stderr, "weeks %d %zu reps %d\n", cnt, v.size(), n);
}
// Normalise the two masks of unused and double edges.
struct Pair {
    int a, b, t;
};
unordered_multimap<M, Pair> table;
long long hits, checked, solved, frames;
int g[8][7];
void process();
// Each unknown chooses the member in a row's first part. The other
// member goes in its second part. Row labels fix all choices in start 0,
// and exchanging a start with its image fixes row 0 in the other starts.
// Bits 21 and 22 are reserved for the constant and a presence flag.
int eq[21], rhs[21];
int var(int i, int x) { return i && x ? 1 << ((i - 1) * (moving - 1) + x - 1) : 0; }
void fillframe(const W *weeks, int i, int x) {
    if (i < 0) {
        frames++;
        for (int j = 0; j < 4; j++) {
            int taken = j ? ((x >> ((j - 1) * (moving - 1))) & 127) * 2 : 0;
            int k = 0;
            for (int m : weeks[j]) {
                int a = 0, b = 0;
                for (int u = m; u; u &= u - 1) {
                    int r = low(u), p = r < moving ? 2 * r + ((taken >> r) & 1) : moving + r;
                    a |= 1 << p;
                    b |= 1 << (p ^ int(r < moving));
                }
                g[2 * j][k] = a;
                g[2 * j + 1][k] = b;
                k++;
                taken ^= m;
            }
        }
        process();
        return;
    }
    if (eq[i])
        fillframe(weeks, i - 1, x | ((rhs[i] ^ (pc(x & eq[i]) & 1)) << i));
    else {
        fillframe(weeks, i - 1, x);
        fillframe(weeks, i - 1, x | (1 << i));
    }
}
void finish(const W *weeks) {
    checked++;
    int prev[24]{};
    fill(eq, eq + 21, 0);
    for (int i = 0; i < 4; i++) {
        int seen = 0;
        for (int m : weeks[i]) {
            for (int a = m; a; a &= a - 1)
                for (int b = a & (a - 1); b; b &= b - 1) {
                    int r = low(a), s = low(b), z = low(edges[r][s]);
                    if (s >= moving)
                        continue;
                    int v = var(i, r) ^ var(i, s) ^ ((((seen >> r) ^ (seen >> s)) & 1) << 21);
                    if (!prev[z]) {
                        prev[z] = v | (1 << 22);
                        continue;
                    }
                    v ^= prev[z] ^ (3 << 21);
                    int h = v >> 21;
                    v &= (1 << 21) - 1;
                    while (v) {
                        int p = low(v);
                        if (!eq[p]) {
                            eq[p] = v;
                            rhs[p] = h;
                            break;
                        }
                        v ^= eq[p];
                        h ^= rhs[p];
                    }
                    if (!v && h)
                        return;
                }
            seen ^= m;
        }
    }
    solved++;
    fillframe(weeks, 3 * (moving - 1) - 1, 0);
}
long long pairs[2];
int spec[4];
// If A and B use a row pair twice, C and D must omit it, and vice
// versa. The others occur once on each side. Align the two masks under
// all permutations attaining their common minimum on the second side.
void join(int side) {
    int c = spec[2 * side], d = spec[2 * side + 1];
    const auto &first = base[c], &second = base[d];
    for (int a = 0; a < int(first.size()); a++) {
        if (first[a].rep != a)
            continue;

        const auto &A = first[a];
        for (int b = 0; b < int(second.size()); b++) {
            const auto &B = second[b];
            if (c == d && B.rep < a)
                continue;
            bool ok = true;
            for (int t : A.stab)
                if (t && perms[t].image(B.w) < B.w) {
                    ok = false;
                    break;
                }
            if (!ok)
                continue;
            int r = A.used & B.used, s = ALL ^ (A.used | B.used);
            // A fixed-to-moving pair occurs just once across all
            // starts. For those bits, match absent to present.
            if (r & single)
                continue;
            if (side) {
                swap(r, s);
                s |= single & ~r;
                r &= ~single;
            }
            int best = ALL, b2 = ALL;
            int pos[384], l = 0;
            for (int t = 0; t < int(perms.size()); t++) {
                auto &p = perms[t];
                int f = p.mask(r);
                if (f > best)
                    continue;
                int y = p.mask(s);
                if (f < best || y < b2) {
                    l = 0;
                    best = f;
                    b2 = y;
                }
                if (y == b2)
                    pos[l++] = t;
            }
            M m = (M(best) << 24) | b2;
            pairs[side]++;
            if (!side) {
                table.emplace(m, Pair{a, b, pos[0]});
                continue;
            }
            auto range = table.equal_range(m);
            if (range.first == range.second)
                continue;
            for (int j = 0; j < l; j++) {
                W w[4]{{}, {}, perms[pos[j]].image(A.w), perms[pos[j]].image(B.w)};
                for (auto it = range.first; it != range.second; ++it) {
                    auto [h, i, t] = it->second;
                    hits++;
                    w[0] = perms[t].image(base[spec[0]][h].w);
                    w[1] = perms[t].image(base[spec[1]][i].w);
                    finish(w);
                }
            }
        }
    }
}
int main(int argc, char **argv) {
    assert(argc == 3 || argc == 4);
    rows = atoi(argv[1]) / 2;
    assert(rows == 6 || rows == 8);
    minEdges = rows == 6 ? 5 : 11;
    fixedCount = argc == 4 ? atoi(argv[3]) : 0;
    assert(!fixedCount || (rows == 6 && (fixedCount == 2 || fixedCount == 4)));
    moving = rows - fixedCount / 2;
    rows = moving + fixedCount;
    init();
    int profiles[5][4] = {{0, 0, 4, 0}, {0, 0, 3, 1}, {0, 0, 2, 2}, {0, 2, 1, 1}, {1, 1, 1, 1}};
    int kind = atoi(argv[2]);
    assert(kind >= 0 && kind < 5);
    for (int i = 0; i < 4; i++)
        spec[i] = minEdges + profiles[kind][i];
    fill(rem, rem + moving, 2);
    fill(rem + moving, rem + rows, 1);
    for (int i = 0; i <= (minEdges == 5 ? 2 : 1); i++) {
        row.fill(0);
        visit(i, 0, 2 * moving + fixedCount, 0, 0);
    }
    for (int c = minEdges; c <= minEdges + 4; c++)
        classify(c);
    table.reserve(1000000);
    join(0);
    fprintf(stderr, "first pairs %lld\n", pairs[0]);
    join(1);
    fprintf(stderr, "second pairs %lld hits %lld checked %lld solved %lld frames %lld\n", pairs[1],
            hits, checked, solved, frames);
}

int pa[8], tr[8];
void triples(int j, int m, bool s) {
    if (j == 8) {
        if (!s || m)
            return;

        for (int i = 0; i < rows; i++) {
            printf("%d %d", pa[i], tr[i]);
            for (int v : g[i])
                printf(" %d", v);
            putchar(i == 7 ? '\n' : ' ');
        }
        return;
    }
    for (int p = 0; p < 7; p++) {
        int v = g[j][p];
        if (pa[j] == p || pc(v) > 3 || (v & m) != v)
            continue;
        tr[j] = p;
        triples(j + 1, m ^ v, s || pc(v) <= 1);
    }
}
void pairsplit(int j, int m) {
    if (j == 8) {
        triples(0, 65535, false);
        return;
    }
    for (int p = 0; p < 7; p++) {
        int v = g[j][p];
        if (pc(v) != 2 || (v & m) != v)
            continue;
        pa[j] = p;
        pairsplit(j + 1, m ^ v);
    }
}
// For 16 the eight pairs use all 16 players. Mark small groups
// here. For 12 the role search is integrated into routes13.cpp.
void process() {
    if (minEdges == 11) {
        pairsplit(0, 65535);
        return;
    }
    for (auto &w : g)
        for (int v : w)
            printf("%d ", v);
    puts("15 240 3840");
}
