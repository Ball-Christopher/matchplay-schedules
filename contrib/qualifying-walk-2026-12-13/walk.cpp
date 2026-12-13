// Cut the walking in a qualifying draw. Lane pairs are a straight line.
//
//   c++ -std=c++17 -O3 walk.cpp -o walk -pthread
//   ./walk THREADS < jobs > results
//
// One job per line:
//   id M K B mode W L stays maxstay aba split freeze prefixes seeds iters seed  lane[b][x] ...
// mode 0 keeps who shares a pair (moves whole groups and blocks only).
// mode 1 also regroups bowlers, with no couple sharing a pair twice (mode 2: cooler).
// The anneal looks for a draw with every bowler's total <= W, every move <= L,
// at most `stays` blocks in all (and `maxstay` per bowler) on the pair just used,
// at most `aba` returns after one block away, and then the least total walk.
// split s > 0: blocks 1..s and s+1..2s must each visit s distinct pairs.
// freeze f: the last f blocks keep their place in the order (their pairs may change).
// prefixes: bit b set means the first b blocks must also be lane-pair balanced.
// Each run keeps its best draw by worst + longest, then worst, then total,
// and writes: id W L found worst longest total lane[b][x] ...
#include <algorithm>
#include <atomic>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <mutex>
#include <random>
#include <sstream>
#include <iostream>
#include <string>
#include <thread>
#include <vector>
using namespace std;

struct Job { string id; int M, K, B, mode, W, L, stays, maxstay, aba, split, freeze, prefixes, seeds; long iters; unsigned seed; vector<int> lane; };
struct Result { bool ok = false; int worst = 1 << 20, longest = 99, total = 1 << 28; vector<int> lane; };

// Penalty weights and temperatures. Whole-group moves change K rows at once, so mode 0 runs hotter.
// Mode 2 regroups like mode 1 but starts cool, to stay near a hard start draw.
static const double CF = 8, HARD[3] = {20, 8, 8}, HOT[3] = {10, 2, 0.7}, COLD[3] = {0.9, 0.25, 0.2};

struct Walk {
    const Job &j; int M, K, B, N, lo, hi; double hard;
    int L[12][50];                 // L[b][x] pair of bowler x in block b
    int G[12][10][5];              // members
    int meet[50][50];
    double cx[50]; int st[50], ab[50], bad[50], tot[50];
    long key = 1L << 60;            // best (worst + longest, worst, total) so far
    int S = 0, A = 0, conf = 0;
    Walk(const Job &j) : j(j), M(j.M), K(j.K), B(j.B), N(j.M * j.K) {
        lo = B / M; hi = (B + M - 1) / M;
        load(j.lane.data());
    }
    void load(const int *v) {
        for (int b = 0; b < B; b++) for (int x = 0; x < N; x++) L[b][x] = v[b * N + x];
        rebuild();
    }
    void rebuild() {
        for (int b = 0; b < B; b++) { int c[10] = {0}; for (int x = 0; x < N; x++) G[b][L[b][x]][c[L[b][x]]++] = x; }
        for (int x = 0; x < N; x++) fill(meet[x], meet[x] + N, 0);
        conf = 0;
        for (int b = 0; b < B; b++) for (int p = 0; p < M; p++) for (int i = 0; i < K; i++) for (int k = 0; k < K; k++)
            if (i != k) meet[G[b][p][i]][G[b][p][k]]++;
        for (int x = 0; x < N; x++) for (int y = 0; y < x; y++) conf += max(0, meet[x][y] - 1);
        S = A = 0;
        for (int x = 0; x < N; x++) { eval(x, cx[x], st[x], ab[x], bad[x], tot[x]); S += st[x]; A += ab[x]; }
    }
    // cost of one bowler's row; bad counts broken hard limits
    void eval(int x, double &c, int &s, int &a, int &bd, int &t) const {
        int cnt[10] = {0}; t = 0; s = a = bd = 0; int over = 0;
        int prev = L[0][x], pp = -1; cnt[prev]++;
        for (int b = 1; b < B; b++) {
            int p = L[b][x], d = abs(p - prev); cnt[p]++; t += d;
            if (d > j.L) over += d - j.L;
            s += d == 0; a += p == pp; pp = prev; prev = p;
        }
        int bal = 0;
        for (int p = 0; p < M; p++) { if (cnt[p] < lo) bal += lo - cnt[p]; if (cnt[p] > hi) bal += cnt[p] - hi; }
        for (int n = 2; n < B; n++) if (j.prefixes >> n & 1) {
            int c2[10] = {0}, l2 = n / M, h2 = (n + M - 1) / M;
            for (int b = 0; b < n; b++) c2[L[b][x]]++;
            for (int p = 0; p < M; p++) bal += max(0, l2 - c2[p]) + max(0, c2[p] - h2);
        }
        if (j.split) {
            for (int h = 0; h < 2; h++) { int seen = 0; for (int b = h * j.split; b < (h + 1) * j.split; b++) { int m = 1 << L[b][x]; bal += (seen & m) != 0; seen |= m; } }
        }
        int wo = max(0, t - j.W), so = max(0, s - j.maxstay);
        bd = over + bal + wo + so;
        c = t + 3.0 * over + 2.0 * wo + hard * bal + 4.0 * so;
    }
    double glob(int s, int a, int cf) const { return 4.0 * max(0, s - j.stays) + 2.0 * max(0, a - j.aba) + CF * cf; }
    double cost() const { double c = glob(S, A, conf); for (int x = 0; x < N; x++) c += cx[x]; return c; }
};

static void note(Walk &w, Result &r) {
    if (w.S > w.j.stays || w.A > w.j.aba || (w.j.mode && w.conf)) return;
    int t = 0, wo = 0, lg = 0;
    for (int x = 0; x < w.N; x++) { if (w.bad[x]) return; t += w.tot[x]; wo = max(wo, w.tot[x]); }
    for (int b = 1; b < w.B; b++) for (int x = 0; x < w.N; x++) lg = max(lg, abs(w.L[b][x] - w.L[b - 1][x]));
    long key = ((wo + lg) * 1000L + wo) * 100000L + t;
    if (key >= w.key) return;
    w.key = key; r.ok = true; r.total = t; r.worst = wo; r.longest = lg; r.lane.clear();
    for (int b = 0; b < w.B; b++) r.lane.insert(r.lane.end(), w.L[b], w.L[b] + w.N);
}

static Result anneal(const Job &j, unsigned seed) {
    Walk w(j); w.hard = HARD[j.mode]; w.rebuild();
    mt19937 r(seed); Result best; note(w, best);
    int M = j.M, K = j.K, B = j.B, N = M * K;
    double cur = w.cost(), T0 = HOT[j.mode], T1 = COLD[j.mode];
    auto U = [&] { return (r() >> 1) / 2147483648.0; };
    double T = T0, f = pow(T1 / T0, 1.0 / (j.iters / 256.0));
    vector<int> save(B * N);
    for (long it = 0; it < j.iters; it++) {
        if (!(it & 255)) T *= f;
        unsigned k = r() % 1000;
        double nc[50]; int ns[50], na[50], nb[50], nt[50];
        if (k < 12 && B - j.freeze > 2) {            // move blocks about
            int a = r() % (B - j.freeze), b = r() % (B - j.freeze); if (a == b) continue; if (a > b) swap(a, b);
            for (int i = 0; i < B; i++) copy(w.L[i], w.L[i] + N, save.begin() + i * N);
            vector<int> o(B); for (int i = 0; i < B; i++) o[i] = i;
            switch (r() % 4) { case 0: swap(o[a], o[b]); break; case 1: reverse(o.begin() + a, o.begin() + b + 1); break;
                case 2: rotate(o.begin() + a, o.begin() + a + 1, o.begin() + b + 1); break; default: rotate(o.begin() + a, o.begin() + b, o.begin() + b + 1); }
            for (int i = 0; i < B; i++) copy(save.begin() + o[i] * N, save.begin() + (o[i] + 1) * N, w.L[i]);
            w.rebuild(); double n = w.cost();
            if (n <= cur || U() < exp((cur - n) / T)) cur = n; else { w.load(save.data()); }
        } else if (k < 20) {                         // swap two pairs (or slide a run of pairs) in every block
            int p = r() % M, q = r() % M; if (p == q) continue;
            for (int i = 0; i < B; i++) copy(w.L[i], w.L[i] + N, save.begin() + i * N);
            for (int i = 0; i < B; i++) for (int x = 0; x < N; x++) { int &v = w.L[i][x]; v = v == p ? q : v == q ? p : v; }
            w.rebuild(); double n = w.cost();
            if (n <= cur || U() < exp((cur - n) / T)) cur = n; else { w.load(save.data()); }
        } else if (j.mode == 0 || k < 140) {         // swap two groups in one block
            int b = r() % B, p = r() % M, q = r() % M; if (p == q) continue;
            int *g = w.G[b][p], *h = w.G[b][q];
            for (int i = 0; i < K; i++) { w.L[b][g[i]] = q; w.L[b][h[i]] = p; }
            int S = w.S, A = w.A; double d = 0;
            for (int i = 0; i < 2 * K; i++) { int x = i < K ? g[i] : h[i - K]; w.eval(x, nc[i], ns[i], na[i], nb[i], nt[i]); S += ns[i] - w.st[x]; A += na[i] - w.ab[x]; d += nc[i] - w.cx[x]; }
            d += w.glob(S, A, w.conf) - w.glob(w.S, w.A, w.conf);
            if (d <= 0 || U() < exp(-d / T)) {
                for (int i = 0; i < 2 * K; i++) { int x = i < K ? g[i] : h[i - K]; w.cx[x] = nc[i]; w.st[x] = ns[i]; w.ab[x] = na[i]; w.bad[x] = nb[i]; w.tot[x] = nt[i]; }
                w.S = S; w.A = A; cur += d; for (int i = 0; i < K; i++) swap(g[i], h[i]);
                if (d) note(w, best);
            } else for (int i = 0; i < K; i++) { w.L[b][g[i]] = p; w.L[b][h[i]] = q; }
        } else {                                     // swap two bowlers in one block
            int b = r() % B, p = r() % M, q = r() % M; if (p == q) continue;
            int i = r() % K, l = r() % K, x = w.G[b][p][i], y = w.G[b][q][l], dc = 0;
            int *g = w.G[b][p], *h = w.G[b][q];
            for (int z = 0; z < K; z++) {
                if (z != i) { dc -= w.meet[x][g[z]] > 1; dc += w.meet[y][g[z]] > 0; }
                if (z != l) { dc -= w.meet[y][h[z]] > 1; dc += w.meet[x][h[z]] > 0; }
            }
            if (dc * CF > 14 * T + 12) continue;
            w.L[b][x] = q; w.L[b][y] = p;
            int S = w.S, A = w.A; double d = 0; int v[2] = {x, y};
            for (int t = 0; t < 2; t++) { int z = v[t]; w.eval(z, nc[t], ns[t], na[t], nb[t], nt[t]); S += ns[t] - w.st[z]; A += na[t] - w.ab[z]; d += nc[t] - w.cx[z]; }
            d += w.glob(S, A, w.conf + dc) - w.glob(w.S, w.A, w.conf);
            if (d <= 0 || U() < exp(-d / T)) {
                for (int t = 0; t < 2; t++) { int z = v[t]; w.cx[z] = nc[t]; w.st[z] = ns[t]; w.ab[z] = na[t]; w.bad[z] = nb[t]; w.tot[z] = nt[t]; }
                for (int z = 0; z < K; z++) {
                    if (z != i) { int o = g[z]; w.meet[x][o]--; w.meet[o][x]--; w.meet[y][o]++; w.meet[o][y]++; }
                    if (z != l) { int o = h[z]; w.meet[y][o]--; w.meet[o][y]--; w.meet[x][o]++; w.meet[o][x]++; }
                }
                g[i] = y; h[l] = x; w.S = S; w.A = A; w.conf += dc; cur += d;
                if (!w.conf) note(w, best);
            } else { w.L[b][x] = p; w.L[b][y] = q; }
        }
        if (k < 20) note(w, best);
    }
    return best;
}

int main(int c, char **v) {
    vector<Job> jobs; string line;
    while (getline(cin, line)) {
        istringstream s(line); Job j;
        if (!(s >> j.id >> j.M >> j.K >> j.B >> j.mode >> j.W >> j.L >> j.stays >> j.maxstay >> j.aba >> j.split >> j.freeze >> j.prefixes >> j.seeds >> j.iters >> j.seed)) continue;
        int x; while (s >> x) j.lane.push_back(x);
        if ((int)j.lane.size() != j.M * j.K * j.B) { fprintf(stderr, "bad job %s\n", j.id.c_str()); return 1; }
        jobs.push_back(j);
    }
    struct Task { int job, seed; }; vector<Task> tasks;
    for (int i = 0; i < (int)jobs.size(); i++) for (int s = 0; s < jobs[i].seeds; s++) tasks.push_back({i, s});
    atomic<int> next{0}; mutex m; vector<thread> T;
    for (int t = 0; t < atoi(v[1]); t++) T.emplace_back([&] {
        for (;;) {
            int i = next++; if (i >= (int)tasks.size()) return;
            const Job &j = jobs[tasks[i].job];
            Result r = anneal(j, j.seed * 1000003u + tasks[i].seed * 7919u + 1);
            lock_guard<mutex> l(m);
            printf("%s %d %d %d %d %d %d", j.id.c_str(), j.W, j.L, r.ok, r.worst, r.longest, r.total);
            for (int x : r.lane) printf(" %d", x);
            puts(""); fflush(stdout);
        }
    });
    for (auto &t : T) t.join();
}
