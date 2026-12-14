// Enumerate balanced histories, branching on the scarcest unfinished cell.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <vector>
using namespace std;
using Row = array<int, 6>;
using U = uint64_t;
constexpr int N = 20160, W = (N + 63) / 64;
struct Set {
  U b[W];
  void add(int i) { b[i / 64] |= U(1) << (i % 64); }
};
Set absent[1080], ok[N], twice[N], cell[48];
int m, cap, n, w, R, S, Q, st[N], qr[N], cnt[48], chosen[40], anchor;
Row a[N];
long long nodes[40];
Set clean[40], moves[3][3];
void dfs(Set &pool, int d, int r, int s, int q, int ar, int misses) {
  nodes[d]++;
  if (d == 4 * m) {
    for (int i = 0; i < d; i++) {
      for (int x : a[chosen[i]])
        printf("%d", x);
      printf(" ");
    }
    puts("");
    exit(0);
  }
  if (m == 4 && cap >= 2) {
    int k = 0;
    for (int l = 0; l < w; l++) {
      pool.b[l] &= moves[min(2, S - s)][min(2, Q - q)].b[l];
      if (misses == 5)
        pool.b[l] &= clean[d].b[l];
      k += __builtin_popcountll(pool.b[l] & clean[d].b[l]);
    }
    if (k + 5 - misses < 16 - d)
      return;
  }
  int c = -1, best = N + 1;
  for (int j = 0; j < 6 * m; j++)
    if (cnt[j] < 4) {
      int k = 0;
      for (int l = 0; l < w; l++)
        k += __builtin_popcountll(pool.b[l] & cell[j].b[l]);
      if (k < 4 - cnt[j])
        return;
      if (k < best)
        c = j, best = k;
    }
  for (int l = 0; l < w; l++) {
    U p = pool.b[l] & cell[c].b[l];
    while (p) {
      int i = l * 64 + __builtin_ctzll(p);
      p &= p - 1;
      pool.b[l] &= ~(U(1) << (i % 64));
      int rr = r, ss = s + st[i], qq = q + qr[i];
      if (ss > S || qq > Q)
        continue;
      int aa = ar;
      if (anchor >= 0)
        aa += (twice[anchor].b[l] >> (i % 64)) & 1;
      if (aa > 2 * R / (4 * m))
        continue;
      for (int j = 0; j < d; j++)
        rr += (twice[i].b[chosen[j] / 64] >> (chosen[j] % 64)) & 1;
      if (rr > R)
        continue;
      int mm = misses;
      if (m == 4) {
        for (int j = 0; j < d; j++)
          mm += (absent[i].b[chosen[j] / 64] >> (chosen[j] % 64)) & 1;
        if (mm > 5)
          continue;
      }
      Set next;
      for (int j = 0; j < w; j++)
        next.b[j] = pool.b[j] & ok[i].b[j];
      for (int t = 0; t < 6; t++) {
        int z = t * m + a[i][t];
        if (++cnt[z] == 4)
          for (int j = 0; j < w; j++)
            next.b[j] &= ~cell[z].b[j];
      }
      if (m == 4 && cap >= 2)
        for (int j = 0; j < w; j++)
          clean[d + 1].b[j] = clean[d].b[j] & ~absent[i].b[j];
      chosen[d] = i;
      dfs(next, d + 1, rr, ss, qq, aa, mm);
      for (int t = 0; t < 6; t++)
        cnt[t * m + a[i][t]]--;
    }
  }
}
// Retain a specified subset of a reference draw. All other old
// histories are excluded so each completed draw belongs to just one subset.
int old[40], target;
long long seeds;
bool has(const Set &set, int i) { return (set.b[i / 64] >> (i % 64)) & 1; }
void keep(const Set &pool, int pos, int d, int r, int s, int q, int misses) {
  if (d == target) {
    ++seeds;
    Set p = pool;
    for (int j = 0; j < 4 * m; j++)
      p.b[old[j] / 64] &= ~(U(1) << (old[j] % 64));
    if (m == 4) {
      clean[d] = p;
      for (int k = 0; k < d; k++)
        for (int l = 0; l < w; l++)
          clean[d].b[l] &= ~absent[chosen[k]].b[l];
    }
    dfs(p, d, r, s, q, 0, misses);
    return;
  }
  for (int j = pos; j <= 4 * m - target + d; j++) {
    int i = old[j];
    if (!has(pool, i) || s + st[i] > S || q + qr[i] > Q)
      continue;
    int rr = r, mm = misses;
    for (int k = 0; k < d; k++) {
      rr += has(twice[i], chosen[k]);
      if (m == 4)
        mm += has(absent[i], chosen[k]);
    }
    if (rr > R || mm > 5)
      continue;
    chosen[d] = i;
    Set next;
    for (int l = 0; l < w; l++)
      next.b[l] = pool.b[l] & ok[i].b[l];
    for (int t = 0; t < 6; t++) {
      int z = t * m + a[i][t];
      if (++cnt[z] == 4)
        for (int l = 0; l < w; l++)
          next.b[l] &= ~cell[z].b[l];
    }
    keep(next, j + 1, d + 1, rr, s + st[i], q + qr[i], mm);
    for (int t = 0; t < 6; t++)
      cnt[t * m + a[i][t]]--;
  }
}
int main(int argc, char **argv) {
  if (argc < 3)
    return 1;
  m = atoi(argv[1]);
  cap = atoi(argv[2]);
  if (m < 4 || m > 8)
    return 1;
  R = m == 4 ? 29 : m == 5 ? 6 : m == 6 ? 17 : 0;
  S = m == 4 ? 7 : m == 5 ? 5 : 0;
  Q = m == 4 ? 5 : m == 5 ? 3 : 0;
  vector<int> roots;
  for (int z = 0;; z++) {
    int y = z, f[8] = {};
    Row x;
    for (int t = 5; t >= 0; t--)
      x[t] = y % m, y /= m, f[x[t]]++;
    if (y)
      break;
    if (*min_element(f, f + m) < 6 / m || *max_element(f, f + m) > (5 + m) / m)
      continue;
    bool canon = true;
    int k = 0;
    for (int t = 0; t < 6; t++) {
      if (x[t] > k)
        canon = false;
      if (x[t] == k)
        k++;
      if (t && x[t] == x[t - 1])
        st[n]++;
      if (t >= 2 && x[t] == x[t - 2])
        qr[n]++;
      cell[t * m + x[t]].add(n);
    }
    if (m == 4)
      for (int u = st[n]; u <= 2; u++)
        for (int v = qr[n]; v <= 2; v++)
          moves[u][v].add(n);
    if (m == 4 && cap >= 2) {
      int label[4] = {-1, -1, -1, -1}, next = 0;
      Row rev;
      for (int t = 0; t < 6; t++) {
        int v = x[5 - t];
        if (label[v] < 0)
          label[v] = next++;
        rev[t] = label[v];
      }
      if (rev < x)
        canon = false;
    }
    if (canon)
      roots.push_back(n);
    a[n++] = x;
  }
  w = (n + 63) / 64;
  for (int i = 0; i < n; i++)
    for (int j = 0; j < i; j++) {
      int meet = 0, g = 0;
      for (int t = 0; t < 6; t++)
        for (int u = 0; u < 6; u++)
          if (a[i][t] == a[j][u])
            meet += t == u, g += (t > u) - (t < u);
      if (meet > (m >= 7 ? 1 : 2) || abs(g) > cap)
        continue;
      if (!meet && m == 4)
        absent[i].add(j), absent[j].add(i);
      ok[i].add(j);
      ok[j].add(i);
      if (meet == 2)
        twice[i].add(j), twice[j].add(i);
    }
  if (argc == 5) {
    anchor = -1;
    vector<Row> ref(4 * m);
    for (auto &x : ref)
      for (int &y : x)
        if (scanf("%d", &y) != 1)
          return 1;
    Set all{};
    for (int i = 0; i < n; i++)
      all.add(i);
    for (int changes = atoi(argv[3]); changes <= atoi(argv[4]); changes++) {
      if (changes < 0 || changes >= 4 * m)
        return 1;
      target = 4 * m - changes;
      seeds = 0;
      Row order = {0, 1, 2, 3, 4, 5};
      do {
        if (order[0] > order[5])
          continue;
        for (int j = 0; j < 4 * m; j++) {
          Row x;
          for (int t = 0; t < 6; t++)
            x[t] = ref[j][order[t]];
          old[j] = lower_bound(a, a + n, x) - a;
          if (old[j] == n || a[old[j]] != x)
            return 1;
        }
        keep(all, 0, 0, 0, 0, 0, 0);
      } while (next_permutation(order.begin(), order.end()));
      printf("changes %d seeds %lld\n", changes, seeds);
      fflush(stdout);
    }
    return 0;
  }
  for (int i : roots) {
    if (argc > 3 && atoi(argv[3]) != i)
      continue;
    anchor = chosen[0] = i;

    Set p = ok[i];
    if (m == 4)
      for (int j = 0; j < n; j++) {
        bool met = false;
        for (int t = 0; t < 6; t++)
          met |= a[i][t] == a[j][t];
        if (!met)
          p.b[j / 64] &= ~(U(1) << (j % 64));
      }
    if (m == 5)
      for (int l = 0; l < w; l++)
        p.b[l] &= ~twice[i].b[l];
    for (int t = 0; t < 6; t++)
      cnt[t * m + a[i][t]]++;
    clean[1] = p;
    dfs(p, 1, 0, st[i], qr[i], 0, 0);
    for (int t = 0; t < 6; t++)
      cnt[t * m + a[i][t]]--;
    printf("root %d:", i);
    for (int j = 1; j < 4 * m && nodes[j]; j++)
      printf(" %lld", nodes[j]);
    puts("");
    fflush(stdout);
  }
}
