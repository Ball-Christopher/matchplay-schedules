// Minimise the walking key over physical pair numbers for a fixed draw.
#include <algorithm>
#include <array>
#include <cstdio>
#include <cstdlib>
using namespace std;
int main() {
  int m, a[40][6], p[10], best[10];
  scanf("%d", &m);
  for (int i = 0; i < m; i++)
    p[i] = i;
  for (int i = 0; i < 4 * m; i++)
    for (int &x : a[i])
      scanf("%d", &x);
  array<int, 3> key = {100, 100, 10000};
  do {
    if (p[0] > p[1])
      continue;
    int w = 0, l = 0, s = 0;
    for (int i = 0; i < 4 * m; i++) {
      int u = 0;
      for (int j = 1; j < 6; j++) {
        int d = abs(p[a[i][j]] - p[a[i][j - 1]]);
        u += d;
        l = max(l, d);
      }
      s += u;
      w = max(w, u);
      if (w + l > key[0])
        break;
    }
    array<int, 3> k = {w + l, w, s};
    if (k < key) {
      key = k;
      copy_n(p, m, best);
    }
  } while (next_permutation(p, p + m));
  for (int i = 0; i < m; i++)
    printf("%d ", best[i]);
  puts("");
}
