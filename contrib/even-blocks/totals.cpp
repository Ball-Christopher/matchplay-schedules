// Tighten the total at the known peak for M4 K3 B6.
#include <algorithm>
#include <array>
#include <cstdio>
#include <cstdlib>
#include <vector>
using namespace std;
using Row = array<int, 10>;
constexpr int L = 1080;
Row row[L];
int m, b, n, N, S, Q, best, st[L], qr[L], cnt[40], chosen[12], degree[12];
unsigned char cost[L][L], meet[L][L];
long long nodes[13];
void dfs(const vector<int> &pool, int d, int s, int q, int sum, int missing) {
  nodes[d]++;
  if (d == N) {
    best = sum;
    printf("%d", sum);
    for (int j = 0; j < d; j++) {
      printf(" ");
      for (int t = 0; t < b; t++)
        printf("%d", row[chosen[j]][t]);
    }
    puts("");
    fflush(stdout);
    return;
  }
  if (pool.size() < size_t(N - d))
    return;
  int c = -1, f[40] = {};
  if (d >= 2) {
    for (int i : pool)
      for (int t = 0; t < b; t++)
        f[t * m + row[i][t]]++;
    for (int t = 0; t < b * m; t++)
      if (cnt[t] < 3) {
        if (f[t] + cnt[t] < 3)
          return;
        if (c < 0 || f[t] < f[c])
          c = t;
      }
  }
  for (int i : pool) {
    if (!d) {
      int k = 0;
      bool ok = true;
      for (int t = 0; t < b; t++) {
        if (row[i][t] > k)
          ok = false;
        if (row[i][t] == k)
          k++;
      }
      if (!ok)
        continue;
    }
    if (c >= 0 && row[i][c / m] != c % m)
      continue;
    int x = sum, y = missing, r = 0;
    for (int j = 0; j < d; j++) {
      int a = chosen[j];
      x += cost[i][a];
      y += !meet[i][a];
      r += meet[i][a] == 2;
    }
    if (x >= best || y > 1)
      continue;
    if (d == 1 && !y)
      continue;
    if (r > 2)
      continue;
    for (int j = 0; j < d; j++)
      degree[j] += meet[i][chosen[j]] == 2;
    chosen[d] = i;
    degree[d] = r;
    for (int t = 0; t < b; t++)
      cnt[t * m + row[i][t]]++;
    vector<int> next;
    for (int j : pool) {
      if (cost[i][j] > 2 || s + st[i] + st[j] > S || q + qr[i] + qr[j] > Q)
        continue;
      if (c >= 0 && j <= i && row[j][c / m] == c % m)
        continue;
      if (!d && !meet[i][j] && st[j] + qr[j] < st[i] + qr[i])
        continue;
      if (d == 1 && (!meet[chosen[0]][j] || !meet[i][j]))
        continue;
      bool ok = true;
      for (int t = 0; t < b; t++)
        if (cnt[t * m + row[j][t]] == 3)
          ok = false;
      for (int h = 0; h <= d; h++) {
        int a = meet[chosen[h]][j];
        if (((y && !a) || (degree[h] == 2 && a == 2)))
          ok = false;
      }
      if (ok)
        next.push_back(j);
    }
    dfs(next, d + 1, s + st[i], q + qr[i], x, y);
    for (int t = 0; t < b; t++)
      cnt[t * m + row[i][t]]--;
    for (int j = 0; j < d; j++)
      degree[j] -= meet[i][chosen[j]] == 2;
  }
}
int main(int argc, char **argv) {
  if (argc != 2)
    return 1;
  m = atoi(argv[1]);
  if (m != 4)
    return 1;
  b = 6;
  N = m * 3;
  S = 7;
  Q = 5;
  best = 40;
  vector<int> pool;
  for (int v = 0;; v++) {
    int x = v, f[4] = {};
    Row a = {};
    for (int t = b - 1; t >= 0; t--)
      f[a[t] = x % m]++, x /= m;
    if (x)
      break;
    if (*min_element(f, f + m) < b / m || *max_element(f, f + m) > b / m + 1)
      continue;
    row[n] = a;
    for (int t = 1; t < b; t++)
      st[n] += a[t] == a[t - 1];
    for (int t = 2; t < b; t++)
      qr[n] += a[t] == a[t - 2];
    pool.push_back(n++);
  }
  stable_sort(pool.begin(), pool.end(),
              [](int i, int j) { return st[i] + qr[i] < st[j] + qr[j]; });
  for (int i : pool)
    for (int j = 0; j < i; j++) {
      int g = 0, h = 0;
      for (int t = 0; t < b; t++)
        for (int u = 0; u < b; u++)
          if (row[i][t] == row[j][u])
            g += (t > u) - (t < u), h += t == u;
      cost[i][j] = cost[j][i] = h <= 2 ? abs(g) : 99;
      meet[i][j] = meet[j][i] = h;
    }
  for (int i : pool)
    cost[i][i] = 99;
  dfs(pool, 0, 0, 0, 0, 0);
  printf("bound %d nodes", best);
  for (int i = 0; i <= N; i++)
    printf(" %lld", nodes[i]);
  puts("");
}
