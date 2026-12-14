// Input M and 4M histories. Enumerate layouts, then time permutations up to
// reversal.
#include <algorithm>
#include <cstdio>
#include <cstdlib>
using namespace std;
int m, n, a[40][6], v[40][10], p[6][10], x[40][6], best, sumcap, st, qr;
long long layouts, orders;
void test() {
  layouts++;
  int t[] = {0, 1, 2, 3, 4, 5};
  int c[6][6] = {};
  for (int i = 0; i < n; i++)
    for (int b = 0; b < 6; b++)
      for (int j = 0; j < 6; j++)
        c[b][j] += x[i][b] == x[i][j];
  do {
    if (t[0] > t[5])
      continue;
    int s = 0, q = 0;
    for (int j = 1; j < 6; j++)
      s += c[t[j]][t[j - 1]];
    for (int j = 2; j < 6; j++)
      q += c[t[j]][t[j - 2]];
    if (s > st || q > qr)
      continue;
    orders++;
    int peak = 0, total = 0;
    for (int i = 0; i < n; i++)
      for (int j = 0; j < i; j++) {
        int d = 0;
        for (int b = 1; b < 6; b++)
          for (int k = 0; k < b; k++)
            d += (x[i][t[b]] == x[j][t[k]]) - (x[j][t[b]] == x[i][t[k]]);
        peak = max(peak, abs(d));
        total += abs(d);
        if (peak > best || (peak == best && total >= sumcap))
          goto reject;
      }
    best = peak;
    sumcap = total;
    printf("%d %d ", peak, total);
    for (int j : t) {
      printf("%d:", j);
      for (int i = 0; i < m; i++)
        printf("%d", p[j][i]);
      printf(" ");
    }
    puts("");
    fflush(stdout);
  reject:;
  } while (next_permutation(t, t + 6));
}
void dfs(int b) {
  if (b == 6) {
    test();
    return;
  }
  for (int k = 0; k < m; k++)
    p[b][k] = k;
  do {
    int i = 0;
    for (; i < n; i++) {
      int l = x[i][b] = p[b][a[i][b]];
      if (v[i][l] == (m == 6 ? 1 : 2))
        break;
      if (b >= 6 - m && v[i][l]) {
        int missing = 0;
        for (int k = 0; k < m; k++)
          missing += !v[i][k];
        if (missing > 5 - b)
          break;
      }
      v[i][l]++;
    }
    if (i == n)
      dfs(b + 1);
    while (i) {
      i--;
      v[i][x[i][b]]--;
    }
  } while (b && next_permutation(p[b], p[b] + m));
}
int main() {
  scanf("%d%d%d%d%d", &m, &best, &sumcap, &st, &qr);
  n = m * 4;
  for (int i = 0; i < n; i++)
    for (int &j : a[i])
      scanf("%d", &j);
  dfs(0);
  printf("%lld layouts, %lld admissible orders, best %d %d\n", layouts, orders,
         best, sumcap);
}
