// At most 17 changed histories. The clique bound in retain.py leaves only
// orders where all 36 original histories are already mutually compatible.
#include <algorithm>
#include <array>
#include <cstdio>
#include <cstdlib>
#include <vector>
using namespace std;
using Row = array<int, 6>;
using U = unsigned long long;
Row refrows[36];
int gap(Row a, Row b) {
  int g = 0, meet = 0;
  for (int i = 0; i < 6; i++)
    for (int j = 0; j < 6; j++)
      if (a[i] == b[j])
        meet += i == j, g += (i > j) - (i < j);
  return meet > 1 ? 99 : abs(g);
}
struct Option {
  Row x;
  U conflicts;
};
vector<Option> words;
vector<int> cell[54], picked;
U owners[54];
int used[54];
int limit;
long long nodes;
bool dfs(U removed) {
  nodes++;
  int size = __builtin_popcountll(removed);
  if (int(picked.size()) == size)
    return true;
  if (size == limit)
    for (int j = 0; j < 54; j++)
      if (used[j] > __builtin_popcountll(removed & owners[j]))
        return false;
  int c = -1, best = 100000;
  for (int j = 0; j < 54; j++)
    if (used[j] < __builtin_popcountll(removed & owners[j])) {
      int k = 0;
      for (int i : cell[j]) {
        if (__builtin_popcountll(removed | words[i].conflicts) <= limit)
          k++;
        if (k >= best)
          break;
      }
      if (!k)
        return false;
      if (k < best) {
        best = k;
        c = j;
      }
      if (k == 1)
        break;
    }
  for (int i : cell[c]) {
    auto &a = words[i];
    U r = removed | a.conflicts;
    if (__builtin_popcountll(r) > limit)
      continue;
    bool ok = true;
    for (int j : picked)
      if (gap(a.x, words[j].x) > 1) {
        ok = false;
        break;
      }
    if (!ok)
      continue;
    for (int t = 0; t < 6; t++) {
      int z = t * 9 + a.x[t];
      if (++used[z] > 4)
        ok = false;
    }
    picked.push_back(i);
    if (ok && dfs(r))
      return true;
    picked.pop_back();
    for (int t = 0; t < 6; t++)
      used[t * 9 + a.x[t]]--;
  }
  return false;
}
int main(int argc, char **argv) {
  if (argc != 2)
    return 1;
  limit = atoi(argv[1]);
  if (limit < 1 || limit > 17)
    return 1;
  Row base[36];
  for (auto &x : base)
    for (int &y : x)
      if (scanf("%d", &y) != 1 || y < 0 || y >= 9)
        return 1;
  Row p = {0, 1, 2, 3, 4, 5};
  do {
    if (p[0] > p[5])
      continue;
    bool valid = true;
    for (int i = 0; i < 36; i++) {
      for (int t = 0; t < 6; t++)
        refrows[i][t] = base[i][p[t]];
      for (int j = 0; j < i; j++)
        if (gap(refrows[i], refrows[j]) > 1)
          valid = false;
    }
    if (!valid)
      continue;
    words.clear();
    for (auto &c : cell)
      c.clear();
    fill_n(owners, 54, 0);
    for (int i = 0; i < 36; i++)
      for (int t = 0; t < 6; t++)
        owners[t * 9 + refrows[i][t]] |= 1ULL << i;
    array<int, 9> v = {0, 1, 2, 3, 4, 5, 6, 7, 8};
    do {
      Row x;
      copy_n(v.begin(), 6, x.begin());
      reverse(v.begin() + 6, v.end());
      U mask = 0;
      bool old = false;
      for (int i = 0; i < 36; i++) {
        if (x == refrows[i])
          old = true;
        if (gap(x, refrows[i]) > 1)
          mask |= 1ULL << i;
      }
      if (old || __builtin_popcountll(mask) > limit)
        continue;
      for (int t = 0; t < 6; t++)
        cell[t * 9 + x[t]].push_back(words.size());
      words.push_back({x, mask});
    } while (next_permutation(v.begin(), v.end()));
    nodes = 0;
    fprintf(stderr, "%zu options\n", words.size());
    for (int i = 0; i < 36; i++)
      if (dfs(1ULL << i)) {
        puts("inconclusive");
        return 0;
      }
    printf("%zu options %lld nodes\n", words.size(), nodes);
    fflush(stdout);
  } while (next_permutation(p.begin(), p.end()));
}
