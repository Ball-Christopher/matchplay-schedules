// Included in rotation.cpp with -DREGROUP. A completed opening supplies
// only 30 full groups. Rebuild all other groups with weeks unconstrained.
int reserved[25];
int high[25], selected[13];
long long fullpack, withD, withT;
using Set = __uint128_t;
int firstbit(Set s) {
    return (uint64_t)s ? __builtin_ctzll((uint64_t)s) : 64 + __builtin_ctzll((uint64_t)(s >> 64));
}
int cardinal(Set s) {
    return __builtin_popcountll((uint64_t)s) + __builtin_popcountll((uint64_t)(s >> 64));
}
int masks[128];
Set through[25], clash[128];
void finishCheck() {
    fullpack++;
    // A reserved player may still occupy a high seat in the diamond.
    int h = 0;
    for (int i = 0; i < 25; i++)
        if (high[i] || reserved[i])
            h |= bit(i);
    for (int x : selected)
        for (int j = x; j; j &= j - 1)
            adj[low(j)] ^= x ^ bit(low(j));
    int possible = 0;
    for (int i = h; i; i &= i - 1)
        for (int j = (i & (i - 1)) & adj[low(i)]; j; j &= j - 1)
            if (count(adj[low(i)] & adj[low(j)]) >= 2)
                possible++;
    if (possible) {
        withD++;
        if (fits(ALL, 6)) {
            withT++;
            cout << fixedCount;
            for (auto g : initial)
                if (count(g) == 4)
                    cout << " " << g;
            for (auto g : second)
                if (count(g & ALL) == 4)
                    cout << " " << (g & ALL);
            for (auto g : selected)
                cout << " " << g;
            cout << "\n";
        }
    }
    for (int x : selected)
        for (int j = x; j; j &= j - 1)
            adj[low(j)] ^= x ^ bit(low(j));
}
// The available cliques are a bit set. The pivot either leaves all
// remaining high appearances for partial quads or takes a first incident
// clique. Once excluded at this pivot a clique stays excluded in its loop.
void packFull(Set avail, int depth, int budget) {
    if (depth == 13) {
        finishCheck();
        return;
    }
    if (cardinal(avail) < 13 - depth)
        return;
    int best = 200, x = -1, remain = budget;
    Set options = 0;
    for (int i = 0; i < 25; i++)
        if (high[i]) {
            Set a = through[i] & avail;
            int diff = cardinal(a) - high[i];
            if (diff < 0 && (remain += diff) < 0)
                return;
            if (diff < best)
                best = diff, x = i, options = a;
        }
    if (high[x] <= budget) {
        int d = high[x];
        high[x] = 0;
        reserved[x] = 1;
        packFull(avail & ~options, depth, budget - d);
        high[x] = d;
        reserved[x] = 0;
    }
    for (Set z = options; z; z &= z - 1) {
        int k = firstbit(z), m = masks[k];
        avail ^= Set(1) << k;
        Set sub = avail & ~clash[k];
        selected[depth] = m;
        for (int a = m; a; a &= a - 1)
            if (!--high[low(a)])
                sub &= ~through[low(a)];
        packFull(sub, depth + 1, budget);
        for (int a = m; a; a &= a - 1)
            high[low(a)]++;
    }
}
void done(Bits used) {
    survive++;
    used |= prior;
    // Restore the pair and trio edges from both starters.
    for (int m : {initial[0], initial[1], second[fixedCount] & ALL, second[fixedCount + 1] & ALL})
        for (int i = m; i; i &= i - 1)
            for (int j = i & (i - 1); j; j &= j - 1)
                used &= ~edge[low(i)][low(j)];
    int pos = second[fixedCount] & ALL, tri = second[fixedCount + 1] & ALL;
    for (int x = 0; x < 25; x += x < moving ? 3 : 1) {
        int m = ALL ^ bit(x);
        for (int y = 0; y < 25; y++)
            if (edge[x][y] & used)
                m ^= bit(y);
        adj[x] = m;
        if (x < moving) {
            adj[x + 1] = rot(m);
            adj[x + 2] = rot(adj[x + 1]);
            high[x] = high[x + 1] = high[x + 2] = firstLow[x] + count((pos | tri) & (7 << x));
        } else
            high[x] = 1;
    }
    int budget = 3;
    for (int x = 0; x < 25; x += x < moving ? 3 : 1) {
        int n = high[x];
        while (n && !fits(adj[x], n)) {
            budget -= x < moving ? 3 : 1;
            if (budget < 0)
                return;
            n--;
        }
    }

    // Build full groups in increasing order. Two cliques clash when
    // at least two players appear in both.
    int n = 0;
    fill(through, through + 25, 0);
    for (int a = 0; a < 22; a++) {
        for (int b = adj[a] & ~(bit(a + 1) - 1); b; b &= b - 1) {
            int y = low(b);
            for (int c = b & adj[y]; c; c &= c - 1) {
                int z = low(c);
                for (int d = c & adj[z]; d; d &= d - 1) {
                    int v = low(d);
                    assert(n < 128);
                    Set sel = Set(1) << n;
                    through[a] |= sel;
                    through[y] |= sel;
                    through[z] |= sel;
                    through[v] |= sel;
                    masks[n++] = bit(a) | bit(y) | bit(z) | bit(v);
                }
            }
        }
    }
    for (int i = 0; i < n; i++) {
        Set v = 0, w = 0;
        for (int u = masks[i]; u; u &= u - 1) {
            Set h = through[low(u)];
            w |= v & h;
            v |= h;
        }
        clash[i] = w;
    }
    passed++;
    if (n >= 13)
        packFull(~Set(0) >> (128 - n), 0, 3);
}
