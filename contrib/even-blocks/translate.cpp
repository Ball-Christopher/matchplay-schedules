// K translated rows over a group of order m, each normalised to start at
// zero.
#include <algorithm>
#include <array>
#include <cstdio>
#include <cstdlib>
#include <vector>
using namespace std;
using Row = array<int, 10>;
struct Cost {
  int peak = 0, total = 0;
};
int argc_limit, m, B, K, mode, delta[10][10];
// delta[x][y] is the element g with g*y=x (left translations).
void table() {
  for (int g = 0; g < m; g++)
    for (int y = 0; y < m; y++) {
      int h = m / 2, x = (g + y) % m;
      if (mode == 1)
        x = g ^ y;
      if (mode == 2)
        x = ((g / h) ^ (y / h)) * h + (g % h + (g < h ? y : h - y % h)) % h;
      if (mode == 3)
        x = ((g / h) ^ (y / h)) * h + (g + y) % h;
      if (mode == 4)
        x = ((g / 3 + y / 3) % 3) * 3 + (g + y) % 3;
      // Quaternion units indexed by 1,i,j,k and their negatives.
      if (mode == 5) {
        int a = g % 4, b = y % 4;
        int neg = a && b && (a == b || b != a % 3 + 1);
        x = (g ^ y) ^ (4 * neg);
      }
      delta[x][y] = g;
    }
}
Cost score(Row a, Row b, bool same) {
  int meet[10] = {}, d[10] = {};
  for (int i = 0; i < B; i++) {
    if (++meet[delta[a[i]][b[i]]] > 1 && !same)
      return {99, 0};
    for (int j = 0; j < B; j++)
      d[delta[a[i]][b[j]]] += (i > j) - (i < j);
  }
  Cost c;
  for (int k = 0; k < m; k++) {
    c.peak = max(c.peak, abs(d[k]));
    c.total += abs(d[k]);
  }
  return c;
}
vector<Row> rows;
vector<Cost> self;
vector<int> chosen;
Cost best;
long long count4;
void search(vector<int> const &pool, int sum, int peak) {
  if (int(chosen.size()) == K) {
    count4++;
    if (peak < best.peak || (peak == best.peak && sum <= best.total)) {
      best = {peak, sum};
      printf("%d %d %d ", m, peak, sum * m / 2);
      for (int i : chosen) {
        for (int t = 0; t < B; t++)
          printf("%d", rows[i][t]);
        printf(" ");
      }
      puts("");
      fflush(stdout);
    }
    return;
  }
  for (int i : pool) {
    if (chosen.empty() && argc_limit && i >= argc_limit)
      return;
    int p = max(peak, self[i].peak), s = sum + self[i].total;
    for (int j : chosen) {
      Cost c = score(rows[i], rows[j], false);
      p = max(p, c.peak);
      s += 2 * c.total;
    }
    if (p > best.peak)
      continue;
    vector<int> next;
    if (int(chosen.size()) < K - 1)
      for (int j : pool)
        if (j > i && score(rows[i], rows[j], false).peak <= best.peak)
          next.push_back(j);
    chosen.push_back(i);
    search(next, s, p);
    chosen.pop_back();
  }
}
int main(int argc, char **argv) {
  if (argc < 6)
    return 1;
  m = atoi(argv[1]);
  K = atoi(argv[2]);
  B = atoi(argv[3]);
  mode = atoi(argv[4]);
  if (m < 6 || B > m || B < 6 || K < 3 || K > 4 || m > 10 ||
      !(mode == 0 || (m == 8 && (mode == 1 || mode == 3 || mode == 5)) ||
        (mode == 2 && m % 2 == 0) || (mode == 4 && m == 9)))
    return 1;
  table();
  argc_limit = argc > 6 ? atoi(argv[6]) : 0;
  best = {atoi(argv[5]), 99999};
  vector<int> pool;
  vector<int> v;
  for (int i = 1; i < m; i++)
    v.push_back(i);
  do {
    Row r = {};
    copy_n(v.begin(), B - 1, r.begin() + 1);
    Cost c = score(r, r, true);
    if (c.peak <= best.peak) {
      pool.push_back(rows.size());
      rows.push_back(r);
      self.push_back(c);
    }
    reverse(v.begin() + B - 1, v.end());
  } while (next_permutation(v.begin(), v.end()));
  fprintf(stderr, "%zu rows\n", pool.size());
  search(pool, 0, 0);
  fprintf(stderr, "%lld leaves\n", count4);
}
