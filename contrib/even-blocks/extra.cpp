// Permute nine complete rounds. Insert one extra round, placing its
// nine groups independently on different pairs.
#include <algorithm>
#include <cstdio>
#include <cstdlib>
using namespace std;
int k, n, capS, capQ, peak, total, a[36][9], order[9], pos[36][9], gap[36][36],
    at;
int plusMask[36], st[9][9], qr[9][9], lane[9];
long long leaves;
const int full = 511;
void dfs(int todo, int *dom, int s, int q, int high, int sum) {
  if (!todo) {
    leaves++;
    if (high < peak || (high == peak && sum < total)) {
      peak = high;
      total = sum;
      printf("%d %d %d ", peak, total, at);
      for (int x : order)
        printf("%d", x);
      printf(" ");
      for (int x : lane)
        printf("%d", x);
      puts("");
      fflush(stdout);
    }
    return;
  }
  int g = -1, size = 10;
  for (int u = todo; u; u &= u - 1) {
    int h = __builtin_ctz(u), l = __builtin_popcount(dom[h]);
    if (l < size)
      g = h, size = l;
  }
  int rest = todo ^ (1 << g);
  for (int mask = dom[g]; mask; mask &= mask - 1) {
    int l = __builtin_ctz(mask);
    if (s + st[g][l] > capS || q + qr[g][l] > capQ)
      continue;
    lane[g] = l;
    int H = high, S = sum, next[9];
    bool ok = true;
    for (int i = g * k; i < (g + 1) * k && ok; i++) {
      for (int j = 0; j < n; j++) {
        if ((rest >> (j / k)) & 1 || (j / k == g && j >= i))
          continue;
        int d = abs(gap[i][j] + 2 * (((plusMask[j] >> l) & 1) -
                                     ((plusMask[i] >> lane[j / k]) & 1)));
        H = max(H, d);
        S += d;
        if (H > peak || (H == peak && S >= total)) {
          ok = false;
          break;
        }
      }
    }
    if (!ok)
      continue;
    for (int u = rest; u && ok; u &= u - 1) {
      int h = __builtin_ctz(u);
      int v = dom[h] & ~(1 << l);
      for (int i = g * k; i < (g + 1) * k && v; i++)
        for (int j = h * k; j < (h + 1) * k; j++) {
          int d = gap[i][j] + 2 * ((plusMask[j] >> l) & 1);
          if (abs(d) > peak)
            v &= plusMask[i];
          if (abs(d - 2) > peak)
            v &= ~plusMask[i];
        }
      next[h] = v;
      ok = v != 0;
    }
    if (ok)
      dfs(rest, next, s + st[g][l], q + qr[g][l], H, S);
  }
}
void run() {
  for (int i = 0; i < n; i++)
    for (int t = 0; t < 9; t++)
      pos[i][a[i][order[t]]] = t;
  int basePeak = 0, baseSum = 0;
  for (int i = 0; i < n; i++)
    for (int j = 0; j < i; j++) {
      int d = 0;
      for (int l = 0; l < 9; l++)
        d += (pos[i][l] > pos[j][l]) - (pos[i][l] < pos[j][l]);
      if (abs(d) > peak + 2)
        return;
      basePeak = max(basePeak, abs(d));
      baseSum += abs(d);
      gap[i][j] = d;
      gap[j][i] = -d;
    }
  fill(plusMask, plusMask + n, 0);
  for (at = 0; at <= 9; at++) {
    int dom[9];
    fill(dom, dom + 9, full);
    for (int i = 0; i < n; i++) {
      if (at)
        plusMask[i] |= 1 << a[i][order[at - 1]];
    }
    if ((at == 0 || at == 9) &&
        (basePeak > peak || (basePeak == peak && baseSum >= total)))
      continue;
    // For an excessive base gap both extra contributions must reduce it.
    bool ok = true;
    for (int i = 0; i < n && ok; i++)
      for (int j = 0; j < i; j++) {
        int d = gap[i][j];
        if (abs(d) <= peak)
          continue;
        dom[i / k] &= d > 0 ? ~plusMask[j] : plusMask[j];
        dom[j / k] &= d > 0 ? plusMask[i] : ~plusMask[i];
        if (!dom[i / k] || !dom[j / k]) {
          ok = false;
          break;
        }
      }
    if (!ok)
      continue;
    for (int g = 0; g < 9; g++)
      for (int l = 0; l < 9; l++) {
        int s = 0, q = 0;
        for (int i = g * k; i < (g + 1) * k; i++) {
          int dist = pos[i][l] - at;
          s += dist == 0 || dist == -1;
          q += dist == 1 || dist == -2;
        }
        st[g][l] = s;
        qr[g][l] = q;
        if (s > capS || q > capQ)
          dom[g] &= ~(1 << l);
      }
    dfs(full, dom, 0, 0, 0, 0);
  }
}
int main() {
  if (scanf("%d%d%d%d%d", &k, &capS, &capQ, &peak, &total) != 5 ||
      (k != 3 && k != 4))
    return 1;
  n = k * 9;
  for (int i = 0; i < n; i++)
    for (int &v : a[i])
      if (scanf("%d", &v) != 1 || v < 0 || v >= 9)
        return 1;
  for (int i = 0; i < 9; i++)
    order[i] = i;
  do {
    if (order[0] < order[8])
      run();
  } while (next_permutation(order, order + 9));
  fprintf(stderr, "%lld improving leaves\n", leaves);
}
