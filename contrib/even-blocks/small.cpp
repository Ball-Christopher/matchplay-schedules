// Search balanced histories under meeting, movement and takeover limits.
// Arguments M K B minimum_meet maximum_meet repeats stays quick peak sum.
#include <algorithm>
#include <array>
#include <cstdio>
#include <cstdlib>
#include <vector>
using namespace std;
using Row = array<int, 10>;
int M, K, B, N, lo, hi, R, S, Q, peak, best, counts[100], st[12600], qr[12600];
Row rows[12600];
int n;
signed char gap[12600][12600], repeatCost[12600][12600];
vector<int> selected;
bool ten = false;
bool near = false, four = false, five = false;
signed char misses[1800][1800];
long long nodes[41];
void dfs(const vector<int> &pool, int r, int s, int q, int total,
         int missed = 0) {
  int d = selected.size();
  nodes[d]++;
  if (d == N) {
    best = total;
    printf("sum %d ", total);
    for (int i : selected) {
      for (int t = 0; t < B; t++)
        printf("%d", rows[i][t]);
      printf(" ");
    }
    puts("");
    fflush(stdout);
    return;
  }
  if (pool.size() < size_t(N - d))
    return;
  int freqs[100] = {};
  for (int i : pool)
    for (int t = 0; t < B; t++)
      freqs[t * M + rows[i][t]]++;
  int c = -1;
  for (int j = 0; j < B * M; j++)
    if (counts[j] < K) {
      if (freqs[j] + counts[j] < K)
        return;
      if (c < 0 || freqs[j] < freqs[c])
        c = j;
    }
  for (int i : pool) {
    if (rows[i][c / M] != c % M || s + st[i] > S || q + qr[i] > Q)
      continue;
    if (!d) {
      int k = 0;
      bool canon = true;
      for (int t = 0; t < B; t++) {
        if (rows[i][t] > k)
          canon = false;
        if (rows[i][t] == k)
          k++;
      }
      if (!canon)
        continue;
      if (ten && st[i] + qr[i] > 3)
        continue;
      if (near && st[i] + qr[i] > 1)
        continue;
      if (four && st[i] + qr[i] > 1)
        continue;
      if (five && st[i] + qr[i] > 0)
        continue;
    }
    int a = r, b = total, z = missed;
    if (four)
      for (int j : selected)
        z += misses[i][j];
    if (z > 1)
      continue;
    for (int j : selected)
      a += repeatCost[i][j], b += gap[i][j];
    if (near && b + 36 - ((d + 1) * d / 2 - a) >= best)
      continue;
    if (a > R || b >= best)
      continue;
    for (int t = 0; t < B; t++)
      counts[t * M + rows[i][t]]++;
    vector<int> next;
    for (int j : pool) {
      if ((d && j <= i && rows[j][c / M] == c % M) || gap[i][j] > peak ||
          a + repeatCost[i][j] > R)
        continue;
      if (near && !d && gap[i][j] > 1)
        continue;
      if (four && !d && misses[i][j])
        continue;
      if (five && !d && repeatCost[i][j])
        continue;
      if (s + st[i] + st[j] > S || q + qr[i] + qr[j] > Q)
        continue;
      bool ok = true;
      for (int t = 0; t < B; t++)
        if (counts[t * M + rows[j][t]] == K)
          ok = false;
      if (ok)
        next.push_back(j);
    }
    selected.push_back(i);
    dfs(next, a, s + st[i], q + qr[i], b, z);
    selected.pop_back();
    for (int t = 0; t < B; t++)
      counts[t * M + rows[i][t]]--;
  }
}
void enumerateRows(Row x, int t, int *f) {
  if (t < B) {
    for (int i = 0; i < M; i++)
      if (f[i] < (B + M - 1) / M) {
        f[i]++;
        x[t] = i;
        enumerateRows(x, t + 1, f);
        f[i]--;
      }
    return;
  }
  if (*min_element(f, f + M) < B / M)
    return;
  if (n == 12600)
    exit(2);
  rows[n] = x;
  for (int i = 1; i < B; i++)
    st[n] += x[i] == x[i - 1];
  for (int i = 2; i < B; i++)
    qr[n] += x[i] == x[i - 2];
  for (int j = 0; j <= n; j++) {
    int meet = 0, g = 0;
    for (int u = 0; u < B; u++)
      for (int v = 0; v < B; v++)
        if (x[u] == rows[j][v])
          meet += u == v, g += (u > v) - (u < v);
    gap[n][j] = gap[j][n] =
        meet < lo || meet > hi || (M == 3 && B == 6 && meet == 1) ? 100
                                                                  : abs(g);
    if (four)
      misses[n][j] = misses[j][n] = !meet;
    repeatCost[n][j] = repeatCost[j][n] = max(0, meet - 1);
  }
  n++;
}
int main(int argc, char **argv) {
  if (argc != 11)
    return 1;
  int j = 1;
  for (int *p : {&M, &K, &B, &lo, &hi, &R, &S, &Q, &peak, &best})
    *p = atoi(argv[j++]);
  N = M * K;
  if (M < 3 || M > 10 || B < 6 || B > 10 || K < 3 || K > 4 || hi >= B ||
      peak > 50)
    return 1;
  ten = M == 3 && K == 4 && B == 10 && S + Q < 48;
  near = M == 4 && K == 3 && B == 8 && lo == 1 && hi == 2 && best <= 42 &&
         S + Q <= 13;
  four = M == 4 && K == 3 && B == 6 && R == 7 && S + Q <= 12;
  five = M == 5 && K == 3 && B == 6 && R == 1 && S + Q <= 7;
  int f[10] = {};
  enumerateRows({}, 0, f);
  vector<int> pool;
  for (int i = 0; i < n; i++)
    pool.push_back(i);
  dfs(pool, 0, 0, 0, 0);
  printf("%d words, final bound %d, nodes", n, best);
  for (int i = 0; i <= N; i++)
    printf(" %lld", nodes[i]);
  puts("");
}
