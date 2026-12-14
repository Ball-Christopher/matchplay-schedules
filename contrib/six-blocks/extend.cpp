// Test whether a compatible subset of old histories leaves enough
// individually compatible new histories to fill every remaining cell.
#include <algorithm>
#include <array>
#include <cstdio>
#include <cstdlib>
#include <vector>
using namespace std;
using Row = array<int, 6>;
using Mask = unsigned long long;
int m, n, k, occ[60];
Row old[40];
Mask adj[40];
vector<Row> rows;
vector<Mask> allowed[40], pool[41];
long long leaves;
bool compatible(Row a, Row b) {
  int g = 0, meet = 0;
  for (int i = 0; i < 6; i++)
    for (int j = 0; j < 6; j++)
      if (a[i] == b[j]) {
        meet += i == j;
        g += (i > j) - (i < j);
      }
  return meet <= 1 && abs(g) <= 1;
}
// Finish the draw using arbitrary histories, including any remaining
// reference histories. Branch on the least populated unfinished cell.
bool complete(const vector<Row> &candidates, int d) {
  if (d == n) {
    puts("completion found");
    return true;
  }
  if (int(candidates.size()) < n - d)
    return false;
  int count[60] = {};
  for (auto &r : candidates) {
    for (int t = 0; t < 6; t++)
      count[t * m + r[t]]++;
  }
  int c = -1;
  for (int i = 0; i < 6 * m; i++)
    if (occ[i] < 4) {
      if (occ[i] + count[i] < 4)
        return false;
      if (c < 0 || count[i] < count[c])
        c = i;
    }
  for (size_t i = 0; i < candidates.size(); i++) {
    auto &r = candidates[i];
    if (r[c / m] != c % m)
      continue;
    for (int t = 0; t < 6; t++)
      occ[t * m + r[t]]++;
    vector<Row> next;
    for (size_t j = 0; j < candidates.size(); j++) {
      auto &a = candidates[j];
      if (j <= i && a[c / m] == c % m)
        continue;
      bool valid = true;
      for (int t = 0; t < 6; t++)
        if (occ[t * m + a[t]] >= 4)
          valid = false;
      if (valid && compatible(a, r))
        next.push_back(a);
    }
    if (complete(next, d + 1))
      return true;
    for (int t = 0; t < 6; t++)
      occ[t * m + r[t]]--;
  }
  return false;
}
bool search(Mask p, int d) {
  if (d == k) {
    leaves++;
    vector<Row> remaining;
    for (size_t l = 0; l < pool[d].size(); l++) {
      Mask z = pool[d][l];
      while (z) {
        auto &r = rows[l * 64 + __builtin_ctzll(z)];
        z &= z - 1;
        bool valid = true;
        for (int t = 0; t < 6; t++)
          if (occ[t * m + r[t]] >= 4)
            valid = false;
        if (valid)
          remaining.push_back(r);
      }
    }
    return complete(remaining, d);
  }
  while (__builtin_popcountll(p) >= k - d) {
    int i = __builtin_ctzll(p);
    p &= p - 1;
    Mask q = p & adj[i];
    if (__builtin_popcountll(q) < k - d - 1)
      continue;
    int total = 0;
    for (size_t l = 0; l < pool[d].size(); l++) {
      Mask z = pool[d][l] & allowed[i][l];
      pool[d + 1][l] = z;
      total += __builtin_popcountll(z);
    }
    if (total < n - d - 1)
      continue;
    for (int t = 0; t < 6; t++)
      occ[t * m + old[i][t]]++;
    if (search(q, d + 1))
      return true;
    for (int t = 0; t < 6; t++)
      occ[t * m + old[i][t]]--;
  }
  return false;
}
int main(int argc, char **argv) {
  if (argc != 3)
    return 1;
  m = atoi(argv[1]);
  n = 4 * m;
  k = atoi(argv[2]);
  if ((m != 8 && m != 10) || k < 1 || k > n)
    return 1;
  Row ref[40];
  for (int i = 0; i < n; i++)
    for (int &x : ref[i])
      if (scanf("%d", &x) != 1 || x < 0 || x >= m)
        return 1;
  vector<int> v;
  for (int i = 0; i < m; i++)
    v.push_back(i);
  do {
    Row r;
    copy_n(v.begin(), 6, r.begin());
    rows.push_back(r);
    reverse(v.begin() + 6, v.end());
  } while (next_permutation(v.begin(), v.end()));
  int w = (rows.size() + 63) / 64;
  for (auto &p : pool)
    p.resize(w);
  for (size_t i = 0; i < rows.size(); i++)
    pool[0][i / 64] |= 1ULL << (i % 64);
  Row order = {0, 1, 2, 3, 4, 5};
  int tested = 0;
  do {
    if (order[0] > order[5])
      continue;
    for (int i = 0; i < n; i++) {
      for (int t = 0; t < 6; t++)
        old[i][t] = ref[i][order[t]];
      adj[i] = 0;
      for (int j = 0; j < i; j++)
        if (compatible(old[i], old[j]))
          adj[i] |= 1ULL << j, adj[j] |= 1ULL << i;
    }
    // Greedy independent sets give a quick upper bound on the clique size.
    Mask all = (1ULL << n) - 1, p = all;
    int colors = 0;
    while (p) {
      Mask q = p;
      colors++;
      while (q) {
        int i = __builtin_ctzll(q);
        p ^= 1ULL << i;
        q &= p & ~adj[i];
      }
    }
    if (colors < k)
      continue;
    tested++;
    for (int i = 0; i < n; i++) {
      allowed[i].assign(w, 0);
      for (size_t j = 0; j < rows.size(); j++)
        if (compatible(old[i], rows[j]))
          allowed[i][j / 64] |= 1ULL << (j % 64);
    }
    if (search(all, 0)) {
      puts("retention possible before seating");
      return 0;
    }
  } while (next_permutation(order.begin(), order.end()));
  printf("excluded %d retained histories (%d orders after colouring, %lld "
         "leaves)\n",
         k, tested, leaves);
}
