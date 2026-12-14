// Enumerate block orders up to reversal for a fixed layout.
// Increment signed gaps only until a couple exceeds the incumbent.
#include <algorithm>
#include <array>
#include <cstdio>
#include <vector>
using namespace std;
struct Edge {
  int x[40], y[40], n = 0;
};
int main() {
  int m, k, b, st, qr, peak, sum;
  while (scanf("%d%d%d%d%d%d%d", &m, &k, &b, &st, &qr, &peak, &sum) == 7) {
    int a[40][10], c[10][10] = {}, p[10];
    vector<Edge> edges;
    for (int i = 0; i < m * k; i++) {
      for (int t = 0; t < b; t++)
        if (scanf("%d", &a[i][t]) != 1)
          return 1;
      for (int j = 0; j <= i; j++) {
        Edge e;
        for (int t = 0; t < b; t++)
          for (int u = 0; u < b; u++)
            if (t != u && a[i][t] == a[j][u]) {
              if (j == i)
                c[t][u]++;
              else
                e.x[e.n] = t, e.y[e.n++] = u;
            }
        if (j < i)
          edges.push_back(e);
      }
    }
    for (int t = 0; t < b; t++)
      p[t] = t;
    printf("%d %d %d\n", m, k, b);
    long long orders = 0;
    do {
      if (p[0] > p[b - 1])
        continue;
      int s = 0, q = 0, r[10];
      for (int t = 0; t < b; t++) {
        r[p[t]] = t;
        if (t)
          s += c[p[t]][p[t - 1]];
        if (t > 1)
          q += c[p[t]][p[t - 2]];
      }
      if (s > st || q > qr)
        continue;
      orders++;
      int h = 0, g = 0;
      for (int j = 0; j < int(edges.size()); j++) {
        auto &e = edges[j];
        int d = 0;
        for (int l = 0; l < e.n; l++)
          d += r[e.x[l]] > r[e.y[l]] ? 1 : -1;
        h = max(h, abs(d));
        g += abs(d);
        if (h > peak || (h == peak && g >= sum)) {
          if (j)
            swap(edges[j], edges[j - 1]);
          break;
        }
        if (j + 1 == int(edges.size())) {
          peak = h;
          sum = g;
          printf("best %d %d ", h, g);
          for (int t = 0; t < b; t++)
            printf("%d", p[t]);
          puts("");
          fflush(stdout);
        }
      }
    } while (next_permutation(p, p + b));
    printf("orders %lld\n", orders);
    fflush(stdout);
  }
}
