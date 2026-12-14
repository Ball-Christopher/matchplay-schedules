// Sharing a pair (15 Dec 2026).  Derived from contrib/succession-2026-12-14/full.cpp.
// U[a][b] = takeovers a-over-b plus b-over-a = the times a couple bowl on the same pair
// in different blocks.  State: the whole draw.  Moves as full.cpp.  None of the ten
// score fields may end above the old draw's value, stays / quick returns may not exceed
// the old draw's, and the worst takeover gap (succ_max) may not rise above the old draw's.
// Search energy: violations + sum over couples of e * 64^(e-1), e = max(0, U - target),
// target = ceil(total U / couples), weighted 1/4, 1, 64 or 4096 by restart, plus the same
// sum over takeover gaps d.
// Key (smaller better): violations, succ_max, share_max, succ_sum, share_over, walking.
// stdin: M K B seconds seed stays_max qr_max succ_max_cap, then the ten old
//        field values, then B lines of M*K bowlers (0-based).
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
int M, K, B, N; double secs; unsigned seed; int staysMax, qrMax, capSmax; array<int, 10> cap;
typedef vector<vector<vector<int>>> Draw;
vector<int> pred;  // pred[i] = seat index (0-based) that seat i follows on the lane
struct Eval { long viol; int smax, ssum, shmax, shover, worst, longest, total; double g, h; };
double W = 1;  // weight of sharing against takeovers in the energy, cycled over restarts
vector<int> T, meet, fol;
Eval eval(const Draw& d) {
    Eval e{0, 0, 0, 0, 0, 0, 0, 0, 0, 0};
    fill(meet.begin(), meet.end(), 0); fill(fol.begin(), fol.end(), 0); fill(T.begin(), T.end(), 0);
    vector<vector<int>> pos(B, vector<int>(N)), vis(N, vector<int>(M)), posc(N, vector<int>(K));
    vector<int> left(N);
    for (int b = 0; b < B; b++) for (int p = 0; p < M; p++) {
        const auto& g = d[b][p];
        for (int i = 0; i < K; i++) {
            int x = g[i]; pos[b][x] = p; vis[x][p]++; posc[x][i]++; if (i % 2 == 0) left[x]++;
            fol[x * N + g[pred[i]]]++;
            for (int j = i + 1; j < K; j++) { meet[x * N + g[j]]++; meet[g[j] * N + x]++; }
        }
    }
    // the ten fields
    int f[10] = {0}; int minmeet = 1 << 30;
    for (int x = 0; x < N; x++) {
        f[0] = max(f[0], *max_element(vis[x].begin(), vis[x].end()) - *min_element(vis[x].begin(), vis[x].end()));
        f[9] = max(f[9], *max_element(posc[x].begin(), posc[x].end()) - *min_element(posc[x].begin(), posc[x].end()));
        for (int y = 0; y < N; y++) if (x != y) {
            int fo = fol[x * N + y]; f[2] = max(f[2], fo); f[4] += max(0, fo - 1);
            if (y > x) {
                int m = meet[x * N + y]; f[1] = max(f[1], m); f[3] += max(0, m - 1); minmeet = min(minmeet, m);
                int u = fo + fol[y * N + x]; f[5] = max(f[5], u); f[6] += max(0, u - 1);
            }
        }
    }
    f[7] = -minmeet; f[8] = *max_element(left.begin(), left.end()) - *min_element(left.begin(), left.end());
    for (int i = 0; i < 10; i++) e.viol += max(0, f[i] - cap[i]);
    int stays = 0, qr = 0;
    for (int x = 0; x < N; x++) {
        int w = 0;
        for (int b = 1; b < B; b++) { int s = abs(pos[b][x] - pos[b - 1][x]); w += s; e.longest = max(e.longest, s); if (!s) stays++; if (b > 1 && pos[b][x] == pos[b - 2][x]) qr++; }
        e.worst = max(e.worst, w); e.total += w;
    }
    e.viol += max(0, stays - staysMax) + max(0, qr - qrMax);
    for (int p = 0; p < M; p++) for (int t = 0; t < B; t++) for (int u = t + 1; u < B; u++)
        for (int b : d[t][p]) for (int a : d[u][p]) if (a != b) T[a * N + b]++;
    long tot = 0;
    for (int a = 0; a < N; a++) for (int b = a + 1; b < N; b++) {
        int x = abs(T[a * N + b] - T[b * N + a]); e.ssum += x; e.smax = max(e.smax, x); if (x) e.g += x * pow(64.0, x - 1);
        tot += T[a * N + b] + T[b * N + a];
    }
    long C = (long)N * (N - 1) / 2; int tgt = (int)((tot + C - 1) / C);
    for (int a = 0; a < N; a++) for (int b = a + 1; b < N; b++) {
        int u = T[a * N + b] + T[b * N + a]; e.shmax = max(e.shmax, u); int x = u - tgt;
        if (x > 0) { e.shover += x; e.h += x * pow(64.0, x - 1); }
    }
    e.viol += 1000L * max(0, e.smax - capSmax);
    return e;
}
array<long, 8> key(const Eval& e) { return {e.viol, e.smax, e.shmax, e.ssum, e.shover, e.worst + e.longest, e.worst, e.total}; }
double walkE(const Eval& e) { return (e.worst + e.longest) * 2e6 + e.worst * 1e4 + e.total; }
int main() {
    cin >> M >> K >> B >> secs >> seed >> staysMax >> qrMax >> capSmax; N = M * K;
    for (int i = 0; i < 10; i++) cin >> cap[i];
    Draw init(B, vector<vector<int>>(M, vector<int>(K)));
    for (auto& blk : init) for (auto& g : blk) for (auto& x : g) cin >> x;
    vector<int> cyc; for (int i = 0; i < K; i += 2) cyc.push_back(i); for (int i = 1; i < K; i += 2) cyc.push_back(i);
    pred.assign(K, 0); for (int i = 0; i < K; i++) pred[cyc[i]] = cyc[(i + K - 1) % K];
    T.assign(N * N, 0); meet.assign(N * N, 0); fol.assign(N * N, 0);
    mt19937 rng(seed);
    Draw best = init; Eval be = eval(best);
    auto start = chrono::steady_clock::now();
    auto elapsed = [&] { return chrono::duration<double>(chrono::steady_clock::now() - start).count(); };
    auto move = [&](Draw& d) {
        int r = rng() % 100, b = rng() % B;
        if (r < 45) { int p = rng() % M, q = rng() % M, i = rng() % K, j = rng() % K; swap(d[b][p][i], d[b][q][j]); }
        else if (r < 60) { int p = rng() % M, i = rng() % K, j = rng() % K; swap(d[b][p][i], d[b][p][j]); }
        else if (r < 85) { int p = rng() % M, q = rng() % M; swap(d[b][p], d[b][q]); }
        else if (r < 93) { int c = rng() % B; swap(d[b], d[c]); }
        else { int p = rng() % M, q = rng() % M; for (auto& blk : d) swap(blk[p], blk[q]); }
    };
    double restart = max(1.0, secs / 12);
    while (elapsed() < secs) {
        double t0 = elapsed(), span = min(restart, secs - t0), p1 = 0.75 * span;
        // restarts cycle through starting temperatures on the scale of a gap of 1, 2 and 3
        Draw cur = init; Eval ce = eval(cur); double vw = 4;
        static int round_ = 0; const double T0s[3] = {3.0, 128.0, 4096.0}; double T0 = T0s[round_ % 3];
        static int wround = 0; const double Ws[4] = {1.0, 64.0, 4096.0, 0.25}; bool descent = round_ % 4 == 3; W = Ws[(round_++ / 3) % 4]; (void)wround;
        auto energy = [&](const Eval& e) { return e.viol * vw + e.g + W * e.h + 1e-9 * walkE(e); };
        double cE = energy(ce); long it = 0; double temp = T0;
        while (true) {
            if ((it++ & 255) == 0) { double f = (elapsed() - t0) / p1; if (f >= 1) break;
                temp = T0 * pow(0.05 / T0, f); vw = max(4.0, T0) * pow(1e4, f); cE = energy(ce); }
            Draw nx = cur; move(nx); Eval ne = eval(nx); double nE = energy(ne);
            // every fourth restart is a plain descent on (violations, succ_max, share_max,
            // share_over), ties accepted, ignoring succ_sum and walking: rigid
            // draws, where nearly every bowler swap breaks the meeting design, need it
            bool take = descent ? array<long, 4>{ne.viol, ne.smax, ne.shmax, ne.shover} <= array<long, 4>{ce.viol, ce.smax, ce.shmax, ce.shover}
                                : (nE <= cE || uniform_real_distribution<double>(0, 1)(rng) < exp((cE - nE) / temp));
            if (take) {
                cur.swap(nx); ce = ne; cE = nE;
                if (key(ce) < key(be)) { best = cur; be = ce; }
            }
        }
        cur = best; ce = be; double t1 = elapsed(), p2 = span - (t1 - t0); it = 0;
        while (p2 > 0) {
            if ((it++ & 255) == 0) { double f = (elapsed() - t1) / p2; if (f >= 1) break; temp = 3e6 * pow(0.3 / 3e6, f); }
            Draw nx = cur; move(nx); Eval ne = eval(nx);
            if (ne.viol || ne.smax > be.smax || ne.shmax > be.shmax || ne.ssum > ce.ssum || ne.shover > ce.shover) continue;
            double dl = (ne.ssum < ce.ssum || ne.shover < ce.shover) ? -1e18 : walkE(ne) - walkE(ce);
            if (dl <= 0 || uniform_real_distribution<double>(0, 1)(rng) < exp(-dl / temp)) {
                cur.swap(nx); ce = ne;
                if (key(ce) < key(be)) { best = cur; be = ce; }
            }
        }
    }
    printf("%ld %d %d %d %d %d %d %d\n", be.viol, be.smax, be.ssum, be.shmax, be.shover, be.worst, be.longest, be.total);
    for (auto& blk : best) { for (auto& g : blk) for (int x : g) printf("%d ", x); printf("\n"); }
}
