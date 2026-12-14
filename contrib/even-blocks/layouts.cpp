// All balanced pair assignments for fixed groups, modulo pair renaming.
// Feed each eligible layout to reorder.cpp for the best block order.
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <vector>
using namespace std;
int m, k, b, n, a[40][10], v[40][10], p[10][10], x[40][10], peak, total, st, qr;
bool countOnly;
long long layouts, eligible, limit;
void test() {
  if (limit && layouts == limit) {
    fprintf(stderr, "stopped after %lld layouts\n", layouts);
    exit(0);
  }
  layouts++;
  if (countOnly)
    return;
  int odd = 0;
  for (int i = 0; i < n; i++)
    for (int j = 0; j < i; j++) {
      int d = 0;
      for (int l = 0; l < m; l++)
        d += v[i][l] * v[j][l];
      for (int t = 0; t < b; t++)
        d -= x[i][t] == x[j][t];
      odd += d % 2;
    }
  if (peak == 1 && odd >= total)
    return;
  eligible++;
  printf("%d %d %d %d %d %d %d", m, k, b, st, qr, peak, total);
  for (int i = 0; i < n; i++)
    for (int j = 0; j < b; j++)
      printf(" %d", x[i][j]);
  puts("");
}
void dfs(int t) {
  if (t == b) {
    test();
    return;
  }
  for (int j = 0; j < m; j++)
    p[t][j] = j;
  do {
    int i = 0;
    for (; i < n; i++) {
      int l = x[i][t] = p[t][a[i][t]];
      if (v[i][l] == (b + m - 1) / m)
        break;
      v[i][l]++;
      int need = 0;
      for (int j = 0; j < m; j++)
        need += max(0, b / m - v[i][j]);
      if (need > b - t - 1) {
        v[i][l]--;
        break;
      }
    }
    if (i == n)
      dfs(t + 1);
    while (i) {
      i--;
      v[i][x[i][t]]--;
    }
  } while (t && next_permutation(p[t], p[t] + m));
}
// For larger draws enumerate ways to populate one pair first.
using Mask = __uint128_t;
using Players = uint64_t;
Players group[100];
vector<Mask> options[10];
void lanes(int t, Mask path, Players once, Players twice) {
  if (b >= m && __builtin_popcountll(once) + (b - t) * k < n)
    return;
  if (t == b) {
    options[__builtin_ctzll((uint64_t)path)].push_back(path);
    return;
  }
  for (int l = t * m; l < (t + 1) * m; l++) {
    auto g = group[l];
    if (g & (b <= m ? once : twice))
      continue;
    lanes(t + 1, path | (Mask(1) << l), once | g, twice | (once & g));
  }
}
void cover(int l, Mask used) {
  if (l == m) {
    for (auto &r : v)
      fill(r, r + 10, 0);
    for (int i = 0; i < n; i++)
      for (int t = 0; t < b; t++)
        v[i][x[i][t] = p[t][a[i][t]]]++;
    test();
    return;
  }
  for (auto path : options[l])
    if (!(used & path)) {
      for (int t = 0; t < b; t++)
        p[t][__builtin_ctzll((uint64_t)(path >> (t * m)))] = l;
      cover(l + 1, used | path);
    }
}
int main(int argc, char **argv) {
  countOnly = argc > 2;
  if (argc > 1)
    limit = atoll(argv[1]);
  if (scanf("%d%d%d%d%d%d%d", &m, &k, &b, &st, &qr, &peak, &total) != 7 ||
      m < 3 || m > 10 || k < 3 || k > 4 || b < 6 || b > 10)
    return 1;
  n = m * k;
  for (int i = 0; i < n; i++)
    for (int j = 0; j < b; j++)
      if (scanf("%d", &a[i][j]) != 1 || a[i][j] < 0 || a[i][j] >= m)
        return 1;
  if (m <= 5)
    dfs(0);
  else {
    for (int i = 0; i < n; i++)
      for (int t = 0; t < b; t++)
        group[t * m + a[i][t]] |= Players(1) << i;
    lanes(0, 0, 0, 0);
    cover(0, 0);
  }
  if (countOnly)
    fprintf(stderr, "%lld layouts\n", layouts);
  else
    fprintf(stderr, "%lld layouts, %lld eligible\n", layouts, eligible);
}
