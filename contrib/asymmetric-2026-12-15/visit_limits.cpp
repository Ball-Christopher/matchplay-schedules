// Cover the 63 weekly groups by seven itineraries, one per lane pair.
// An affected player has zero or at least three visits on some lane pair.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>

using namespace std;
using Mask = uint64_t;
constexpr int all = (1 << 25) - 1;
int group[9][7], limit, missLimit;
bool cap;
int count(int m) { return __builtin_popcount(m); }
struct Row {
    Mask cells;
    int off, miss;
};
vector<Row> rows;
void make(int week, int seen, int twice, int over, Mask cells) {
    if ((cap && over) || count(over) > limit ||
        count(all ^ seen) > 4 * (9 - week) + min(limit, missLimit))
        return;
    if (week == 9) {
        int off = over | (all ^ seen);
        if (count(off) <= limit)
            rows.push_back({cells, off, count(all ^ seen)});
        return;
    }
    for (int i = 0; i < 7; i++) {
        int m = group[week][i];
        make(week + 1, seen | m, twice | (m & seen), over | (m & twice),
             cells | (Mask(1) << (7 * week + i)));
    }
}
vector<Row> byCell[63];
Mask take[7];
// Select the uncovered cell with the fewest compatible itineraries.
void cover(Mask left, int n, int misses, int off) {
    if (!left) {
        if (count(off) == limit) {
            for (Mask r : take)
                printf("%llu ", (unsigned long long)r);
            puts("");
        }
        return;
    }
    int x = -1, best = 100000000;
    for (Mask z = left; z; z &= z - 1) {
        int i = __builtin_ctzll(z), k = 0;
        for (auto r : byCell[i])
            if (!(r.cells & ~left) && misses >= r.miss && ++k >= best)
                break;
        if (!k)
            return;
        if (k < best)
            x = i, best = k;
    }
    assert(x >= 0);
    for (auto r : byCell[x])
        if (!(r.cells & ~left) && misses >= r.miss) {
            take[n] = r.cells;
            cover(left ^ r.cells, n + 1, misses - r.miss, off | r.off);
        }
}
void selectPlayers(int k, int mask, int i) {
    if (!k) {
        for (auto &v : byCell)
            v.clear();
        for (auto r : rows)
            if (!(r.off & ~mask))
                for (Mask a = r.cells; a; a &= a - 1)
                    byCell[__builtin_ctzll(a)].push_back(r);
        cover((Mask(1) << 63) - 1, 0, missLimit, 0);
        return;
    }
    for (int a = i; a <= 25 - k; a++)
        selectPlayers(k - 1, mask | (1 << a), a + 1);
}
// At most two misses imply at least five lanes visited by all players.
// Select five such lanes in increasing order. Divide the remaining two
// groups of each week between the last two lanes, fixing lane names in week one.
void split(Mask left, Mask a, Mask b, int sa, int sb) {
    if (!left) {
        if (count(all ^ sa) + count(all ^ sb) > missLimit)
            return;
        if ((sa == all && a <= take[4]) || (sb == all && b <= take[4]))
            return;
        take[5] = a;
        take[6] = b;
        for (Mask m : take)
            printf("%llu ", (unsigned long long)m);
        puts("");
        return;
    }
    int i = __builtin_ctzll(left);
    Mask x = Mask(1) << i;
    int j = __builtin_ctzll(left ^ x);
    Mask y = Mask(1) << j;
    assert(i / 7 == j / 7);
    int p = group[i / 7][i % 7], q = group[j / 7][j % 7];
    split(left ^ x ^ y, a | x, b | y, sa | p, sb | q);
    if (a)
        split(left ^ x ^ y, a | y, b | x, sa | q, sb | p);
}
void five(Mask left, int k, const vector<Mask> &list) {
    if (k == 5) {
        split(left, 0, 0, 0, 0);
        return;
    }
    vector<Mask> next;
    for (size_t i = 0; i + 5 - k <= list.size(); i++) {
        take[k] = list[i];
        next.clear();
        if (k < 4)
            for (size_t j = i + 1; j < list.size(); j++)
                if (!(list[i] & list[j]))
                    next.push_back(list[j]);
        five(left ^ list[i], k + 1, next);
    }
}
int main(int argc, char **argv) {
    bool twoMisses = argc == 2 && !strcmp(argv[1], "--two-misses");
    if (argc != 4 && !twoMisses) {
        fprintf(stderr, "usage: visit_limits exact_players_off max_visits max_misses < groups\n    "
                        "   visit_limits --two-misses < groups\n");
        return 2;
    }
    limit = twoMisses ? 25 : atoi(argv[1]);
    int visits = twoMisses ? 9 : atoi(argv[2]);
    cap = visits == 2;
    missLimit = twoMisses ? 0 : atoi(argv[3]);
    if (limit < 0 || limit > 25 || (visits != 2 && visits != 9) || missLimit < 0)
        return 2;
    for (auto &w : group) {
        int seen = 0;
        for (int &m : w) {
            if (scanf("%d", &m) != 1 || m <= 0 || m > all || count(m) > 4 || (seen & m))
                return 2;
            seen |= m;
        }
        if (seen != all)
            return 2;
    }
    make(0, 0, 0, 0, 0);
    if (twoMisses) {
        missLimit = 2;
        vector<Mask> complete;
        for (auto r : rows)
            if (!r.miss)
                complete.push_back(r.cells);
        sort(complete.begin(), complete.end());
        five((Mask(1) << 63) - 1, 0, complete);
    } else
        selectPlayers(limit, 0, 0);
}
