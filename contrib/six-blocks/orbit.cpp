// Search unions of orbits under simultaneous rotations of equal-sized lane
// sets.
#include <algorithm>
#include <array>
#include <cstdio>
#include <cstdlib>
#include <vector>
using namespace std;
using Word = array<int, 6>;
int m, h, cap, limit, st, qr, best = 99999;
vector<Word> rows;
struct Cost {
  int rep = 0, sum = 0;
};
Cost cost[1100][1100];
int stays[1100], quick[1100];
vector<int> pick;
Cost compare(Word a, Word b) {
  Cost c;
  for (int k = (a == b); k < h; k++) {
    int d = 0, r = 0;
    for (int i = 0; i < 6; i++) {
      int x = a[i] / h * h + (a[i] + k) % h;
      for (int j = 0; j < 6; j++)
        if (x == b[j]) {
          d += (i > j) - (i < j);
          r += i == j;
        }
    }
    if (r > 2 || abs(d) > cap)
      return {1000, 0};
    c.rep += r == 2;
    c.sum += abs(d);
  }
  return c;
}
void dfs(const vector<int> &pool, int r, int s, int u, int v) {
  int depth = pick.size();
  // Each orbit contributes one player to every pair of one lane set per block.
  int counts[6][3] = {};
  for (int i : pick)
    for (int t = 0; t < 6; ++t)
      if (++counts[t][rows[i][t] / h] > 4)
        return;
  // Even ignoring conflicts among future words, each remaining first-block
  // set needs its quota of words. Charge the cheapest possible repeats.
  int lower = r;
  int bins[3][60] = {};
  for (int i : pool) {
    int extra = cost[i][i].rep;
    for (int j : pick)
      extra += 2 * cost[i][j].rep;
    if ((r + extra) * h <= 2 * limit)
      ++bins[rows[i][0] / h][extra];
  }
  for (int g = depth / 4; g < m / h; ++g) {
    int need = min(4, 4 * (g + 1) - depth);
    for (int k = 0; need && (lower + k) * h <= 2 * limit; ++k) {
      int use = min(need, bins[g][k]);
      lower += use * k;
      need -= use;
    }
    if (need || lower * h > 2 * limit)
      return;
  }
  if (depth == 4 * m / h) {
    best = s;
    printf("rep %d total %d ", r * h / 2, s * h / 2);
    for (int j : pick) {
      for (int x : rows[j])
        printf("%d", x);
      printf(" ");
    }
    puts("");
    fflush(stdout);
    return;
  }
  int first = depth / 4 * h;
  for (int i : pool) {
    if (rows[i][0] != first)
      continue;
    // For disjoint transpositions the pair sets can be permuted and
    // independently flipped. The least word of the least labelled solution
    // must introduce the sets in order, even label first.
    if (!depth && h == 2) {
      int seen = 0;
      bool canonical = true;
      for (int x : rows[i]) {
        if (x > seen)
          canonical = false;
        if (x == seen)
          seen += 2;
      }
      if (!canonical)
        continue;
    }
    int a = r + cost[i][i].rep, b = s + cost[i][i].sum;
    for (int j : pick) {
      a += 2 * cost[i][j].rep;
      b += 2 * cost[i][j].sum;
    }
    if (a * h > 2 * limit || b >= best || u + stays[i] > st ||
        v + quick[i] > qr)
      continue;
    vector<int> next;
    for (int j : pool)
      if (j > i && a * h + 2 * h * cost[i][j].rep <= 2 * limit)
        next.push_back(j);
    pick.push_back(i);
    dfs(next, a, b, u + stays[i], v + quick[i]);
    pick.pop_back();
  }
}
int main(int argc, char **argv) {
  if (argc != 4)
    return 1;
  m = atoi(argv[1]);
  h = atoi(argv[2]);
  cap = atoi(argv[3]);
  if (m < 4 || m > 6 || h < 2 || m % h)
    return 1;
  limit = m == 4 ? 29 : m == 5 ? 6 : 17;
  st = m == 4 ? 7 : m == 5 ? 5 : 0;
  qr = m == 4 ? 5 : m == 5 ? 3 : 0;
  vector<int> pool;
  for (int z = 0; z < 46656; z++) {
    int y = z, c[6] = {};
    Word a;
    for (int j = 5; j >= 0; j--) {
      a[j] = y % m;
      y /= m;
      c[a[j]]++;
    }
    if (y)
      break;
    if (a[0] % h || *min_element(c, c + m) < 1 || *max_element(c, c + m) > 2)
      continue;
    int i = rows.size();
    for (int j = 1; j < 6; j++)
      stays[i] += h * (a[j] == a[j - 1]);
    for (int j = 2; j < 6; j++)
      quick[i] += h * (a[j] == a[j - 2]);
    rows.push_back(a);
    for (int j = 0; j <= i; j++)
      cost[j][i] = cost[i][j] = compare(a, rows[j]);
    if (cost[i][i].rep < 1000 && stays[i] <= st && quick[i] <= qr)
      pool.push_back(i);
  }
  dfs(pool, 0, 0, 0, 0);
}
