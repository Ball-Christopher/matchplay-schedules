// Joint annealer: groups AND lanes at once, for one round of trios in oil-pattern blocks.
// State: for every week, which bowler sits in which of the 3 seats of each lane pair.
// Cost: sum over couples (meetings-2)^2  [every couple twice]
//     + same-pattern repeat meetings      [no couple twice in a pattern]
//     + lane excess inside patterns + lane excess over the season + repeated trios.
// Moves: swap two bowlers of different trios in a week; swap two trios' lane pairs in a week.
// usage: joint v "b1,b2,b3" seconds seed out.json [start.json]   (weights via env WA WB WP WF WR, T0, T1, ROUNDS)
// Writes out.json whenever the best cost improves; prints the cost breakdown.  Cost 0 = requirements 1-4 and 6 met.
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cmath>
#include <vector>
#include <string>
#include <random>
#include <chrono>
using namespace std;
static int v, L, W, NB; static vector<int> blen, blk;
static int t[40][40], cnt[40][40], cb[4][40][40], lc[4][40][16], tot[40][16], lo[4], hi[4], slo, shi;
static vector<int> c3; static int id3[40][40][40];
static double wA = 1, wB = 1, wP = 1, wF = 1, wR = 1;
static double cost = 0; static int kA, kB, kP, kF, kR;
static inline int ex(int c, int l, int h) { return c > h ? c - h : (c < l ? l - c : 0); }
static inline void pr(int x, int y, int b, int d) { int &c = cnt[x][y], &e = cb[b][x][y]; kA -= (c - 2) * (c - 2); kB -= e * (e - 1) / 2; c += d; e += d; cnt[y][x] = c; cb[b][y][x] = e; kA += (c - 2) * (c - 2); kB += e * (e - 1) / 2; }
static inline void ln(int x, int b, int l, int d) { int &c = lc[b][x][l], &s = tot[x][l]; kP -= ex(c, lo[b], hi[b]); kF -= ex(s, slo, shi); c += d; s += d; kP += ex(c, lo[b], hi[b]); kF += ex(s, slo, shi); }
static inline void tr(int w, int g, int d) { int a = t[w][3 * g], b = t[w][3 * g + 1], c = t[w][3 * g + 2], tmp; if (a > b) { tmp = a; a = b; b = tmp; } if (b > c) { tmp = b; b = c; c = tmp; } if (a > b) { tmp = a; a = b; b = tmp; }
  int &q = c3[id3[a][b][c]]; kR -= q * (q - 1) / 2; q += d; kR += q * (q - 1) / 2; }
static inline double total() { return wA * kA + wB * kB + wP * kP + wF * kF + wR * kR; }
static void swapb(int w, int i, int j) {      // swap bowlers at seats i, j of week w (different trios)
  int b = blk[w], gi = i / 3, gj = j / 3, x = t[w][i], y = t[w][j]; tr(w, gi, -1); tr(w, gj, -1);
  for (int k = 3 * gi; k < 3 * gi + 3; k++) if (k != i) { pr(x, t[w][k], b, -1); pr(y, t[w][k], b, +1); }
  for (int k = 3 * gj; k < 3 * gj + 3; k++) if (k != j) { pr(y, t[w][k], b, -1); pr(x, t[w][k], b, +1); }
  ln(x, b, gi, -1); ln(x, b, gj, +1); ln(y, b, gj, -1); ln(y, b, gi, +1); t[w][i] = y; t[w][j] = x; tr(w, gi, +1); tr(w, gj, +1); }
static void swapl(int w, int g, int h) { int b = blk[w]; for (int k = 0; k < 3; k++) { int x = t[w][3 * g + k], y = t[w][3 * h + k]; ln(x, b, g, -1); ln(x, b, h, +1); ln(y, b, h, -1); ln(y, b, g, +1); t[w][3 * g + k] = y; t[w][3 * h + k] = x; } }
static void write(const char *path) { FILE *f = fopen(path, "w"); fprintf(f, "{\"players\": %d, \"group\": 3, \"lambda\": 2, \"blocks\": [", v); for (int i = 0; i < NB; i++) fprintf(f, "%s%d", i ? ", " : "", blen[i]);
  fprintf(f, "], \"weeks\": ["); for (int w = 0; w < W; w++) { fprintf(f, "%s[", w ? ",\n " : "\n "); for (int i = 0; i < v; i++) fprintf(f, "%s%d", i ? ", " : "", t[w][i] + 1); fprintf(f, "]"); } fprintf(f, "\n], \"method\": \"joint.cpp annealing\"}\n"); fclose(f); }
int main(int argc, char **a) {
  v = atoi(a[1]); L = v / 3; W = v - 1; for (char *p = strtok(a[2], ","); p; p = strtok(0, ",")) blen.push_back(atoi(p)); NB = blen.size();
  double secs = atof(a[3]); int seed = atoi(a[4]); mt19937 g(seed); uniform_real_distribution<double> U(0, 1);
  auto E = [](const char *n, double d) { return getenv(n) ? atof(getenv(n)) : d; }; wA = E("WA", 1); wB = E("WB", 1); wP = E("WP", 1); wF = E("WF", 1); wR = E("WR", 1);
  for (int b = 0; b < NB; b++) { for (int i = 0; i < blen[b]; i++) blk.push_back(b); lo[b] = blen[b] / L; hi[b] = (blen[b] + L - 1) / L; } slo = W / L; shi = (W + L - 1) / L;
  int n3 = 0; for (int x = 0; x < v; x++) for (int y = x + 1; y < v; y++) for (int z = y + 1; z < v; z++) id3[x][y][z] = n3++; c3.assign(n3, 0);
  for (int w = 0; w < W; w++) { vector<int> p(v); for (int i = 0; i < v; i++) p[i] = i; shuffle(p.begin(), p.end(), g); for (int i = 0; i < v; i++) t[w][i] = p[i]; }
  if (argc > 6) { FILE *f = fopen(a[6], "r"); string s; char buf[65536]; size_t n; while ((n = fread(buf, 1, sizeof buf, f)) > 0) s.append(buf, n); fclose(f); size_t p = s.find("\"weeks\""); int k = 0;
    for (size_t i = p; i < s.size() && k < W * v;) { if (isdigit(s[i])) { int x = 0; while (isdigit(s[i])) x = x * 10 + s[i++] - '0'; t[k / v][k % v] = x - 1; k++; } else i++; } }
  kA = v * (v - 1) / 2 * 4; kB = kR = 0; kP = kF = 0; for (int x = 0; x < v; x++) for (int l = 0; l < L; l++) { kF += slo; for (int b = 0; b < NB; b++) kP += lo[b]; }
  for (int w = 0; w < W; w++) for (int gq = 0; gq < L; gq++) { for (int i = 0; i < 3; i++) { ln(t[w][3 * gq + i], blk[w], gq, +1); for (int j = i + 1; j < 3; j++) pr(t[w][3 * gq + i], t[w][3 * gq + j], blk[w], +1); } tr(w, gq, +1); }
  cost = total(); double best = cost; double T0 = E("T0", 1.2), T1 = E("T1", 0.15); int rounds = E("ROUNDS", 3); double slice = secs / rounds, T = T0; auto t0 = chrono::steady_clock::now();
  double pl = E("PLANE", 0.3);
  for (long it = 0;; it++) {
    if ((it & 4095) == 0) { double el = chrono::duration<double>(chrono::steady_clock::now() - t0).count(); if (el >= secs || best == 0) break; double fr = fmod(el, slice) / slice; T = T0 * pow(T1 / T0, fr) * (el < slice ? 1 : 0.7); }
    int w = g() % W; double before = cost;
    if (U(g) < pl) { int p = g() % L, q = g() % L; if (p == q) continue; swapl(w, p, q); cost = total(); if (cost > before && U(g) >= exp((before - cost) / T)) { swapl(w, p, q); cost = before; } }
    else { int i = g() % v, j = g() % v; if (i / 3 == j / 3) continue; swapb(w, i, j); cost = total(); if (cost > before && U(g) >= exp((before - cost) / T)) { swapb(w, i, j); cost = before; } }
    if (cost < best - 1e-9) { best = cost; if (best < E("WRITE", 30)) write(a[5]); }
  }
  printf("v=%d seed %d: best %.0f | now couples %d same-pattern %d pattern-lanes %d season-lanes %d trios %d (T=%.2f)\n", v, seed, best, kA, kB, kP, kF, kR, T); }
