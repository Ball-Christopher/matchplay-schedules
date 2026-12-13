// Lane and week-order polisher for one round of trios with oil-pattern blocks.
// Keeps the groups and which pattern each week belongs to.  Moves: swap the lane pairs of
// two trios in a week; swap two lane pairs through a whole pattern; swap two weeks inside a pattern.  Single thread.
// With ORBITS=file and N=n the lanes keep rotating with a cyclic automorphism (see sym_anneal.py); week order is then left alone.
// usage: anneal in.json out.json seconds seed [walkweight]     (weights via env WF WP WS WD WO; FIXLANES=1 only reorders weeks, FIXWEEKS=1 only moves lanes)
// Reads/writes the plain JSON layout (players, blocks, weeks) with a tiny hand parser.
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cmath>
#include <vector>
#include <string>
#include <random>
#include <chrono>
#include <algorithm>
using namespace std;
static int v, L, W; static vector<int> blk, bstart, blen;
static double wF = 400, wP = 100, wS = 40, wD = 300, wO = 4, wK = 0;
struct St { vector<vector<int>> t;            // t[w][3*l+j] bowler
  vector<vector<signed char>> at;             // at[w][x] lane
  void build() { at.assign(W, vector<signed char>(v + 1, 0)); for (int w = 0; w < W; w++) for (int i = 0; i < v; i++) at[w][t[w][i]] = i / 3; }
  int fin, pat, stay, walk;
  double lane(int x, int *f = 0, int *p = 0, int *s = 0, int *k = 0) const {
    int tot[16] = {0}, q[16], fi = 0, pa = 0, st = 0, wk = 0;
    for (size_t b = 0; b < blen.size(); b++) { memset(q, 0, sizeof q);
      for (int w = bstart[b]; w < bstart[b] + blen[b]; w++) { int l = at[w][x]; q[l]++; tot[l]++; if (w) { int d = abs(l - at[w - 1][x]); if (!d) st++; wk += d; } }
      int lo = blen[b] / L, hi = (blen[b] + L - 1) / L; for (int l = 0; l < L; l++) pa += max(0, q[l] - hi) + max(0, lo - q[l]); }
    int lo = W / L, hi = (W + L - 1) / L; for (int l = 0; l < L; l++) fi += max(0, tot[l] - hi) + max(0, lo - tot[l]);
    if (f) { *f += fi; *p += pa; *s += st; *k += wk; }
    return wF * fi + wP * pa + wS * st + wK * wk; }
  int over, consec, spread;
  double pairs(bool rec = false) {            // spread above 2 after any week, couples in consecutive weeks
    static short mt[40][40], ls[40][40]; memset(mt, 0, sizeof mt); for (auto &r : ls) for (short &z : r) z = -9;
    int np = v * (v - 1) / 2, hist[8] = {0}, lo = 0, hi = 0, ov = 0, co = 0, sp = 0; hist[0] = np;
    for (int w = 0; w < W; w++) { for (int l = 0; l < L; l++) for (int i = 0; i < 3; i++) for (int j = i + 1; j < 3; j++) { int a = t[w][3 * l + i], b = t[w][3 * l + j]; if (a > b) swap(a, b);
          int c = mt[a][b]++; hist[c]--; hist[c + 1]++; hi = max(hi, c + 1); if (ls[a][b] == w - 1) co++; ls[a][b] = w; }
      while (hist[lo] == 0) lo++; sp = max(sp, hi - lo); ov += max(0, hi - lo - 2); }
    if (rec) { over = ov; consec = co; spread = sp; }
    return wD * ov + wO * co; }
  double full() { double s = pairs(true); fin = pat = stay = walk = 0; for (int x = 1; x <= v; x++) s += lane(x, &fin, &pat, &stay, &walk); return s; }
};
static string slurp(const char *p) { FILE *f = fopen(p, "r"); if (!f) { perror(p); exit(1); } string s; char b[65536]; size_t n; while ((n = fread(b, 1, sizeof b, f)) > 0) s.append(b, n); fclose(f); return s; }
static vector<int> ints(const string &s, size_t a, size_t b) { vector<int> o; for (size_t i = a; i < b;) { if (isdigit(s[i])) { int x = 0; while (i < b && isdigit(s[i])) x = x * 10 + s[i++] - '0'; o.push_back(x); } else i++; } return o; }
int main(int argc, char **a) {
  double secs = atof(a[3]); int seed = atoi(a[4]); if (argc > 5) wK = atof(a[5]);
  for (auto pr : {make_pair("WF", &wF), make_pair("WP", &wP), make_pair("WS", &wS), make_pair("WD", &wD), make_pair("WO", &wO)}) if (getenv(pr.first)) *pr.second = atof(getenv(pr.first));
  string s = slurp(a[1]); size_t p = s.find("\"players\""); v = ints(s, p, s.find_first_of(",}", p))[0]; L = v / 3;
  p = s.find("\"blocks\""); blen = ints(s, p, s.find(']', p)); p = s.find("\"weeks\""); size_t e = s.find("\"method\"", p); if (e == string::npos) e = s.size(); vector<int> all = ints(s, p, e); W = all.size() / v;
  int acc = 0; for (int b : blen) { bstart.push_back(acc); for (int i = 0; i < b; i++) blk.push_back(bstart.size() - 1); acc += b; }
  if (acc != W) { fprintf(stderr, "blocks do not match weeks\n"); return 1; }
  // optional: weeks in orbits of a cyclic automorphism, lanes rotating in tracks of N (file: one line "orbit phase" per week)
  vector<int> orb, ph; int N = getenv("N") ? atoi(getenv("N")) : 0;
  if (getenv("ORBITS")) { FILE *f = fopen(getenv("ORBITS"), "r"); orb.resize(W); ph.resize(W); for (int w = 0; w < W; w++) fscanf(f, "%d %d", &orb[w], &ph[w]); fclose(f); }
  St cur; cur.t.assign(W, vector<int>(v)); for (int w = 0; w < W; w++) for (int i = 0; i < v; i++) cur.t[w][i] = all[w * v + i]; cur.build();
  mt19937 g(seed); uniform_real_distribution<double> U(0, 1);
  vector<double> fc(v + 1), nf(v + 1); double glob, c = cur.full(); glob = cur.pairs(); for (int x = 1; x <= v; x++) fc[x] = cur.lane(x);
  St best = cur; double bc = c; auto t0 = chrono::steady_clock::now(); double T0 = getenv("T0") ? atof(getenv("T0")) : 60, T1 = getenv("T1") ? atof(getenv("T1")) : 0.5, T = T0; bool fixw = getenv("FIXWEEKS"), fixl = getenv("FIXLANES");
  int rounds = getenv("ROUNDS") ? atoi(getenv("ROUNDS")) : 4; double slice = secs / rounds;
  for (long it = 0;; it++) {
    if ((it & 1023) == 0) { double el = chrono::duration<double>(chrono::steady_clock::now() - t0).count(); if (el >= secs) break; double fr = fmod(el, slice) / slice; T = T0 * pow(T1 / T0, fr) * (el < slice ? 1 : 0.5); }
    if (!orb.empty()) { int w = g() % W, l = g() % L, m = g() % L; if (l == m) continue;        // swap two lanes of a week, and the rotated lanes in the other weeks of its orbit
      auto rot = [&](int q, int j) { return (q / N) * N + ((q % N + j) % N + N) % N; };
      auto sw = [&] { for (int u = 0; u < W; u++) if (orb[u] == orb[w]) { int j = ph[u] - ph[w], a = rot(l, j), b = rot(m, j); for (int k = 0; k < 3; k++) { int &A = cur.t[u][3 * a + k], &B = cur.t[u][3 * b + k]; cur.at[u][A] = b; cur.at[u][B] = a; swap(A, B); } } };
      sw(); double d = 0; for (int x = 1; x <= v; x++) { nf[x] = cur.lane(x); d += nf[x] - fc[x]; }
      if (d <= 0 || U(g) < exp(-d / T)) { fc = nf; c += d; } else sw(); }
    else if (fixw || (!fixl && U(g) < 0.93)) { int w = g() % W, l = g() % L, m = g() % L; if (l == m) continue; int *A = &cur.t[w][3 * l], *B = &cur.t[w][3 * m]; double d = 0;
      for (int j = 0; j < 3; j++) { cur.at[w][A[j]] = m; cur.at[w][B[j]] = l; }
      for (int j = 0; j < 3; j++) { nf[A[j]] = cur.lane(A[j]); nf[B[j]] = cur.lane(B[j]); d += nf[A[j]] - fc[A[j]] + nf[B[j]] - fc[B[j]]; }
      if (d <= 0 || U(g) < exp(-d / T)) { for (int j = 0; j < 3; j++) { fc[A[j]] = nf[A[j]]; fc[B[j]] = nf[B[j]]; swap(A[j], B[j]); } c += d; }
      else for (int j = 0; j < 3; j++) { cur.at[w][A[j]] = l; cur.at[w][B[j]] = m; } }
    else if (!fixl && U(g) < 0.3) { int b = g() % blen.size(), l = g() % L, m = g() % L; if (l == m) continue;      // swap two lane pairs through a whole pattern
      auto sw = [&] { for (int w = bstart[b]; w < bstart[b] + blen[b]; w++) for (int j = 0; j < 3; j++) { int &A = cur.t[w][3 * l + j], &B = cur.t[w][3 * m + j]; cur.at[w][A] = m; cur.at[w][B] = l; swap(A, B); } };
      sw(); double d = 0; for (int x = 1; x <= v; x++) { nf[x] = cur.lane(x); d += nf[x] - fc[x]; }
      if (d <= 0 || U(g) < exp(-d / T)) { fc = nf; c += d; } else sw(); }
    else if (fixl && U(g) < 0.3) { int l = g() % L, m = g() % L; if (l == m) continue;      // rename two lane pairs for the whole round (only the walk changes)
      auto sw = [&] { for (int w = 0; w < W; w++) for (int j = 0; j < 3; j++) { int &A = cur.t[w][3 * l + j], &B = cur.t[w][3 * m + j]; cur.at[w][A] = m; cur.at[w][B] = l; swap(A, B); } };
      sw(); double d = 0; for (int x = 1; x <= v; x++) { nf[x] = cur.lane(x); d += nf[x] - fc[x]; }
      if (d <= 0 || U(g) < exp(-d / T)) { fc = nf; c += d; } else sw(); }
    else { int w = g() % W, u = bstart[blk[w]] + g() % blen[blk[w]]; if (u == w) continue; swap(cur.t[w], cur.t[u]); swap(cur.at[w], cur.at[u]);
      double ng = cur.pairs(), d = ng - glob; for (int x = 1; x <= v; x++) { nf[x] = cur.lane(x); d += nf[x] - fc[x]; }
      if (d <= 0 || U(g) < exp(-d / T)) { fc = nf; glob = ng; c += d; } else { swap(cur.t[w], cur.t[u]); swap(cur.at[w], cur.at[u]); } }
    if (c < bc - 1e-9) { bc = c; best = cur; }
  }
  best.full();
  printf("%s seed %d: season %d pattern-excess %d stay %d over2 %d consec %d spread %d walk %.2f cost %.1f\n", a[1], seed, best.fin, best.pat, best.stay, best.over, best.consec, best.spread, best.walk / double(v * (W - 1)), bc);
  FILE *f = fopen(a[2], "w"); fprintf(f, "{\"players\": %d, \"group\": 3, \"lambda\": 2, \"blocks\": [", v); for (size_t i = 0; i < blen.size(); i++) fprintf(f, "%s%d", i ? ", " : "", blen[i]);
  fprintf(f, "], \"weeks\": ["); for (int w = 0; w < W; w++) { fprintf(f, "%s[", w ? ",\n " : "\n "); for (int i = 0; i < v; i++) fprintf(f, "%s%d", i ? ", " : "", best.t[w][i]); fprintf(f, "]"); } fprintf(f, "\n], \"method\": \"\"}\n"); fclose(f); }
