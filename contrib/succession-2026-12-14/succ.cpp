// Takeover balance for qualifying draws (14 Dec 2026).  Keeps every block's groups
// and bowling order; moves whole groups between pairs within a block, swaps
// blocks, and swaps two pairs in every block.  Lane-pair balance is kept, and
// stays / quick returns may not exceed the old draw's.
// Key (smaller better): succ_max, succ_sum, worst_walk + longest_move, worst_walk, total_walk.
// stdin: M K B seconds seed stays_max qr_max, then B lines of M*K bowlers (0-based).
// stdout: key line, then the best draw, one block per line.
#include <algorithm>
#include <array>
#include <chrono>
#include <cmath>
#include <cstdio>
#include <iostream>
#include <numeric>
#include <random>
#include <vector>
using namespace std;
int M, K, B, N; double secs; unsigned seed; int staysMax, qrMax;
vector<vector<vector<int>>> grp;  // grp[b][g] = bowlers of original group g in original block b
struct State { vector<int> ord; vector<vector<int>> at; };  // at[i][p] = group index on pair p at sequence position i
struct Eval { long viol; int smax, ssum, worst, longest, total; };
vector<int> T;  // N*N
Eval eval(const State& s) {
    Eval e{0, 0, 0, 0, 0, 0};
    vector<vector<int>> pos(B, vector<int>(N));
    for (int i = 0; i < B; i++) for (int p = 0; p < M; p++) for (int x : grp[s.ord[i]][s.at[i][p]]) pos[i][x] = p;
    int lo = B / M, hi = (B + M - 1) / M;
    vector<int> vis(M);
    int stays = 0, qr = 0;
    for (int x = 0; x < N; x++) {
        fill(vis.begin(), vis.end(), 0);
        int w = 0;
        for (int i = 0; i < B; i++) {
            vis[pos[i][x]]++;
            if (i) { int d = abs(pos[i][x] - pos[i - 1][x]); w += d; e.longest = max(e.longest, d); if (!d) stays++; }
            if (i > 1 && pos[i][x] == pos[i - 2][x]) qr++;
        }
        for (int p = 0; p < M; p++) e.viol += max(0, vis[p] - hi) + max(0, lo - vis[p]);
        e.worst = max(e.worst, w); e.total += w;
    }
    e.viol += max(0, stays - staysMax) + max(0, qr - qrMax);
    fill(T.begin(), T.end(), 0);
    for (int p = 0; p < M; p++) for (int t = 0; t < B; t++) {
        const auto& g1 = grp[s.ord[t]][s.at[t][p]];
        for (int u = t + 1; u < B; u++) {
            const auto& g2 = grp[s.ord[u]][s.at[u][p]];
            for (int b : g1) for (int a : g2) if (a != b) T[a * N + b]++;
        }
    }
    for (int a = 0; a < N; a++) for (int b = a + 1; b < N; b++) {
        int d = abs(T[a * N + b] - T[b * N + a]); e.ssum += d; e.smax = max(e.smax, d);
    }
    return e;
}
double gpen(const State& s) {  // smooth stand-in for (succ_max, succ_sum): sum of d * 8^(d-1)
    double g = 0;
    for (int a = 0; a < N; a++) for (int b = a + 1; b < N; b++) { int d = abs(T[a * N + b] - T[b * N + a]); if (d) g += d * pow(8.0, d - 1); }
    return g;
}
array<long, 6> key(const Eval& e) { return {e.viol, e.smax, e.ssum, e.worst + e.longest, e.worst, e.total}; }
double walkE(const Eval& e) { return (e.worst + e.longest) * 2e6 + e.worst * 1e4 + e.total; }
int main() {
    cin >> M >> K >> B >> secs >> seed >> staysMax >> qrMax; N = M * K;
    grp.assign(B, vector<vector<int>>(M, vector<int>(K)));
    for (int b = 0; b < B; b++) for (int g = 0; g < M; g++) for (int k = 0; k < K; k++) cin >> grp[b][g][k];
    T.assign(N * N, 0);
    mt19937 rng(seed);
    State init; init.ord.resize(B); iota(init.ord.begin(), init.ord.end(), 0);
    init.at.assign(B, vector<int>(M)); for (auto& r : init.at) iota(r.begin(), r.end(), 0);
    State best = init; Eval be = eval(best);
    auto start = chrono::steady_clock::now();
    auto elapsed = [&] { return chrono::duration<double>(chrono::steady_clock::now() - start).count(); };
    auto move = [&](State& s) {
        int r = rng() % 100;
        if (r < 70 || B < 2) { int i = rng() % B, p = rng() % M, q = rng() % M; swap(s.at[i][p], s.at[i][q]); }
        else if (r < 85) { int i = rng() % B, j = rng() % B; swap(s.ord[i], s.ord[j]); swap(s.at[i], s.at[j]); }
        else { int p = rng() % M, q = rng() % M; for (auto& row : s.at) swap(row[p], row[q]); }
    };
    double restart = max(2.0, secs / 4);  // a few restarts from the old layout
    while (elapsed() < secs) {
        double t0 = elapsed(), span = min(restart, secs - t0), p1 = 0.7 * span;
        // phase 1: succession (soft lexicographic), walk as a tiny tie-break
        // the balance penalty starts low (so the search can pass through unbalanced
        // layouts) and rises to prohibitive; energy is recomputed when it changes
        State cur = init; Eval ce = eval(cur); double vw = 4, cG = gpen(cur);
        auto energy = [&](const Eval& e, double g) { return e.viol * vw + g + 1e-9 * walkE(e); };
        double cE = energy(ce, cG);
        long it = 0; double temp = 3;
        while (true) {
            if ((it++ & 255) == 0) { double f = (elapsed() - t0) / p1; if (f >= 1) break;
                temp = 3 * pow(0.05 / 3, f); vw = 4 * pow(1e4, f); cE = energy(ce, cG); }
            State nx = cur; move(nx); Eval ne = eval(nx); double nG = gpen(nx), nE = energy(ne, nG);
            if (nE <= cE || uniform_real_distribution<double>(0, 1)(rng) < exp((cE - nE) / temp)) {
                cur = nx; ce = ne; cE = nE; cG = nG;
                if (key(ce) < key(be)) { best = cur; be = ce; }
            }
        }
        // phase 2: from the best, never worse on balance or succession; walk annealed
        cur = best; ce = be; double t1 = elapsed(), p2 = span - (t1 - t0); it = 0;
        while (p2 > 0) {
            if ((it++ & 255) == 0) { double f = (elapsed() - t1) / p2; if (f >= 1) break; temp = 3e6 * pow(0.3 / 3e6, f); }
            State nx = cur; move(nx); Eval ne = eval(nx);
            if (ne.viol || ne.smax > be.smax || ne.ssum > ce.ssum) continue;
            double d = (ne.ssum < ce.ssum) ? -1e18 : walkE(ne) - walkE(ce);
            if (d <= 0 || uniform_real_distribution<double>(0, 1)(rng) < exp(-d / temp)) {
                cur = nx; ce = ne;
                if (key(ce) < key(be)) { best = cur; be = ce; }
            }
        }
    }
    printf("%ld %d %d %d %d %d\n", be.viol, be.smax, be.ssum, be.worst, be.longest, be.total);
    for (int i = 0; i < B; i++) { for (int p = 0; p < M; p++) for (int x : grp[best.ord[i]][best.at[i][p]]) printf("%d ", x); printf("\n"); }
}
