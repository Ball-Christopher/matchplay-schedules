// Six bowler orbits and two lane-pair orbits under translation mod 5.
// Search orders and labels of a 2-(6,3,2) design by simulated annealing.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <random>
using namespace std;
using Word = array<int, 10>;
using Draw = array<Word, 6>;
struct Cost {
  int repeats = 0, peak = 0, excess = 0, sum = 0;
};
int diff[10][10];
Cost edge(const Word &a, const Word &b, bool same, int target) {
  int hits = 0, d[6] = {};
  Cost c;
  for (int t = 0; t < 10; t++) {
    int f = diff[a[t]][b[t]];
    if (!same && f != 5) {
      c.repeats += (hits >> f) & 1;
      hits |= 1 << f;
    }
    for (int u = 0; u < t; u++) {
      d[diff[a[t]][b[u]]]++;
      d[diff[a[u]][b[t]]]--;
    }
  }
  for (int i = 0; i < 5; i++) {
    int v = abs(d[i]);
    c.peak = max(c.peak, v);
    c.sum += v * (same ? 1 : 2);
    c.excess += max(0, v - target);
  }
  return c;
}
int main(int argc, char **argv) {
  if (argc != 4)
    return 1;
  mt19937 rng(atoi(argv[1]));
  int target = atoi(argv[2]), best = atoi(argv[3]);
  for (int i = 0; i < 10; i++)
    for (int j = 0; j < 10; j++)
      diff[i][j] = i / 5 == j / 5 ? (i - j + 10) % 5 : 5;
  for (int restart = 0; restart < 300; restart++) {
    Draw a{};
    for (int t = 0; t < 5; t++) {
      a[5][t] = a[t][t] = a[(t + 1) % 5][t] = 5;
      for (int i = 0; i < 5; i++)
        if (i != t && i != (t + 2) % 5)
          a[i][t + 5] = 5;
    }
    for (auto &r : a) {
      int n[2] = {};
      for (auto &v : r)
        v += n[v / 5]++;
    }
    Cost prev[6][6];
    for (int i = 0; i < 6; i++)
      for (int j = 0; j <= i; j++)
        prev[i][j] = edge(a[i], a[j], i == j, target);
    for (int step = 0; step < 100000; step++) {
      int i = rng() % 6, t = rng() % 10, u = rng() % 10;
      bool all = rng() % 10 == 0;
      if (!all)
        while (a[i][u] / 5 != a[i][t] / 5 || u == t)
          u = rng() % 10;
      auto move = [&]() {
        if (all)
          for (auto &r : a)
            swap(r[t], r[u]);
        else
          swap(a[i][t], a[i][u]);
      };
      move();
      Cost next[6][6];
      int dr = 0, de = 0, ds = 0;
      for (int x = 0; x < 6; x++)
        for (int y = 0; y <= x; y++)
          if (all || x == i || y == i) {
            auto c = next[x][y] = edge(a[x], a[y], x == y, target);
            auto p = prev[x][y];
            dr += c.repeats - p.repeats;
            de += c.excess - p.excess;
            ds += c.sum - p.sum;
          }
      double temp = 1.6 * exp(-3.5 * (step % 25000) / 25000.);
      double delta = dr * 1.6 + de + ds * 0.045;
      if (delta > 0 && rng() > exp(-delta / temp) * rng.max()) {
        move();
        continue;
      }
      Cost c;
      for (int x = 0; x < 6; x++)
        for (int y = 0; y <= x; y++) {
          if (all || x == i || y == i)
            prev[x][y] = next[x][y];
          auto p = prev[x][y];
          c.repeats += p.repeats;
          c.peak = max(c.peak, p.peak);
          c.sum += p.sum;
        }
      int sum = c.sum * 5 / 2;
      if (!c.repeats && (c.peak < target || (c.peak == target && sum < best))) {
        best = sum;
        target = c.peak;
        printf("%d %d", target, best);
        for (auto &r : a) {
          printf(" ");
          for (int v : r)
            printf("%d", v);
        }
        puts("");
        fflush(stdout);
        break;
      }
    }
  }
}
