// M5 K3 B6. Start with the sole repeated couple.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
using namespace std;
using Row = array<int, 6>;
using U = uint64_t;
constexpr int N = 1800, W = (N + 63) / 64;
struct Set {
  U b[W] = {};
  void add(int i) { b[i / 64] |= U(1) << (i % 64); }
};
Row a[N];
Set cell[35], ok[N], moveOK[2][2];
int hits[35], chosen[15], st[N], qr[N], pos[N][7], n, peak, best;
unsigned char cost[N][N];
long long nodes[16];
void dfs(Set p, int d, int s, int q, int total) {
  nodes[d]++;
  if (d == 15) {
    best = total;
    printf("%d", best);
    for (int j : chosen) {
      printf(" ");
      for (int t : a[j])
        printf("%d", t);
    }
    puts("");
    fflush(stdout);
    return;
  }
  int c = -1, bound = N + 1;
  // Thirty block/pair cells and five doubled-pair quotas each need three
  // bowlers.
  for (int z = 0; z < 35; z++)
    if (hits[z] < 3) {
      int k = 0;
      for (int l = 0; l < W; l++)
        k += __builtin_popcountll(p.b[l] & cell[z].b[l]);
      if (k + hits[z] < 3)
        return;
      if (k < bound)
        bound = k, c = z;
    }
  for (int l = 0; l < W; l++) {
    U v = p.b[l] & cell[c].b[l];
    while (v) {
      int i = l * 64 + __builtin_ctzll(v);
      v &= v - 1;
      p.b[l] &= ~(U(1) << (i % 64));
      int t = total;
      for (int j = 0; j < d; j++)
        t += cost[i][chosen[j]];
      if (t >= best)
        continue;
      chosen[d] = i;
      Set child;
      for (int h = 0; h < W; h++)
        child.b[h] = p.b[h] & ok[i].b[h] & moveOK[s > st[i]][q > qr[i]].b[h];
      for (int z : pos[i])
        if (++hits[z] == 3)
          for (int h = 0; h < W; h++)
            child.b[h] &= ~cell[z].b[h];
      dfs(child, d + 1, s - st[i], q - qr[i], t);
      for (int z : pos[i])
        hits[z]--;
    }
  }
}
// Reversal, exchanging the couple and relabelling pairs preserve all caps.
array<int, 12> key(int i, int j, bool reverse) {
  array<int, 12> out;
  int map[5] = {}, next = 1;
  for (int t = 0; t < 12; t++) {
    int x = a[t < 6 ? i : j][reverse ? 5 - t % 6 : t % 6];
    if (!map[x])
      map[x] = next++;
    out[t] = map[x];
  }
  return out;
}
int main(int argc, char **argv) {
  if (argc != 3)
    return 1;
  peak = atoi(argv[1]);
  best = atoi(argv[2]);
  for (int v = 0; v < 15625; v++) {
    int x = v, f[5] = {};
    Row r;
    for (int t = 5; t >= 0; t--)
      f[r[t] = x % 5]++, x /= 5;
    if (*min_element(f, f + 5) == 0)
      continue;
    int i = n++;
    a[i] = r;
    for (int t = 0; t < 6; t++) {
      pos[i][t] = t * 5 + r[t];
      if (t && r[t] == r[t - 1])
        st[i]++;
      if (t >= 2 && r[t] == r[t - 2])
        qr[i]++;
    }
    pos[i][6] = 30 + (max_element(f, f + 5) - f);
    for (int z : pos[i])
      cell[z].add(i);
    for (int u = st[i]; u <= 1; u++)
      for (int w = qr[i]; w <= 1; w++)
        moveOK[u][w].add(i);
  }
  for (int i = 0; i < n; i++) {
    for (int j = 0; j < n; j++) {
      int r = 0, g = 0;
      for (int t = 0; t < 6; t++)
        for (int u = 0; u < 6; u++)
          if (a[i][t] == a[j][u])
            g += (t > u) - (t < u), r += t == u;
      cost[i][j] = abs(g);
      if (abs(g) > peak)
        continue;
      if (r < 2)
        ok[i].add(j);
    }
  }
  for (int i = 0; i < n; i++) {
    int k = 0;
    bool canon = true;
    for (int x : a[i]) {
      if (x > k)
        canon = false;
      if (x == k)
        k++;
    }
    if (!canon)
      continue;
    fprintf(stderr, "root %d nodes %lld\n", i, nodes[7]);
    for (int j = 0; j < n; j++) {
      int r = 0;
      for (int t = 0; t < 6; t++)
        r += a[i][t] == a[j][t];
      if (r != 2 || cost[i][j] > peak)
        continue;
      auto k = key(i, j, false);
      if (k > key(j, i, false) || k > key(i, j, true) || k > key(j, i, true))
        continue;
      Set p;
      for (int h = 0; h < W; h++)
        p.b[h] = ok[i].b[h] & ok[j].b[h];
      chosen[0] = i;
      chosen[1] = j;
      for (int z : pos[i])
        hits[z]++;
      for (int z : pos[j])
        hits[z]++;
      dfs(p, 2, 4 - st[i] - st[j], 3 - qr[i] - qr[j], cost[i][j]);
      for (int z : pos[i])
        hits[z]--;
      for (int z : pos[j])
        hits[z]--;
    }
  }
  printf("bound %d nodes", best);
  for (auto x : nodes)
    printf(" %lld", x);
  puts("");
}
