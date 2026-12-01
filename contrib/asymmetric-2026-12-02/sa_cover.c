/* Anneal a physical season: R weeks, each split into groups of given sizes,
   so that every couple shares a group at least once (a resolvable covering).
   Cost = uncovered couples + 2 * (meetings beyond the second for any couple).
   usage: sa_cover v R sizes(e.g. 4444444333) seed maxiters > out.txt
   Output: one line per week, groups separated by '|', bowlers 1-based. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>

#define MAXV 64
#define MAXR 32
#define MAXG 24
static int v, R, ng, gsz[MAXG], start[MAXG];
static int sched[MAXR][MAXV];          /* week -> slot -> bowler */
static int where[MAXR][MAXV];          /* week -> bowler -> slot */
static int grp_of_slot[MAXV];
static int mult[MAXV][MAXV];
static unsigned long long rs;
static inline unsigned rnd(void) { rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return (unsigned)(rs >> 11); }
static inline double urand(void) { return (rnd() & 0xffffff) / 16777216.0; }
static inline int pc(int m) { return (m == 0) + 2 * (m > 2 ? m - 2 : 0); }

int main(int argc, char **argv) {
    v = atoi(argv[1]); R = atoi(argv[2]);
    const char *s = argv[3]; ng = strlen(s);
    int tot = 0;
    for (int g = 0; g < ng; g++) { gsz[g] = s[g] - '0'; start[g] = tot; for (int k = 0; k < gsz[g]; k++) grp_of_slot[tot + k] = g; tot += gsz[g]; }
    if (tot != v) { fprintf(stderr, "sizes sum %d != v %d\n", tot, v); return 1; }
    rs = 0x9E3779B97F4A7C15ULL ^ (unsigned long long)atoll(argv[4]) * 2654435761ULL;
    long long maxit = atoll(argv[5]);
    for (int w = 0; w < R; w++) {
        for (int i = 0; i < v; i++) sched[w][i] = i;
        if (w) for (int i = v - 1; i > 0; i--) { int j = rnd() % (i + 1); int t = sched[w][i]; sched[w][i] = sched[w][j]; sched[w][j] = t; }
        for (int i = 0; i < v; i++) where[w][sched[w][i]] = i;
        for (int g = 0; g < ng; g++)
            for (int a = 0; a < gsz[g]; a++) for (int b = a + 1; b < gsz[g]; b++) {
                int p = sched[w][start[g] + a], q = sched[w][start[g] + b]; mult[p][q]++; mult[q][p]++; }
    }
    int cost = 0;
    for (int p = 0; p < v; p++) for (int q = p + 1; q < v; q++) cost += pc(mult[p][q]);
    int best = cost; double T = 1.0;
    for (long long it = 0; it < maxit && cost > 0; it++) {
        int w = 1 + rnd() % (R - 1);   /* week 0 fixed */
        int i = rnd() % v, j = rnd() % v;
        int gi = grp_of_slot[i], gj = grp_of_slot[j];
        if (gi == gj) continue;
        int p = sched[w][i], q = sched[w][j];
        int d = 0;
        for (int k = 0; k < gsz[gi]; k++) { int r = sched[w][start[gi] + k]; if (r == p) continue;
            d += pc(mult[p][r] - 1) - pc(mult[p][r]) + pc(mult[q][r] + 1) - pc(mult[q][r]); }
        for (int k = 0; k < gsz[gj]; k++) { int r = sched[w][start[gj] + k]; if (r == q) continue;
            d += pc(mult[q][r] - 1) - pc(mult[q][r]) + pc(mult[p][r] + 1) - pc(mult[p][r]); }
        if (d <= 0 || urand() < exp(-d / T)) {
            for (int k = 0; k < gsz[gi]; k++) { int r = sched[w][start[gi] + k]; if (r == p) continue;
                mult[p][r]--; mult[r][p]--; mult[q][r]++; mult[r][q]++; }
            for (int k = 0; k < gsz[gj]; k++) { int r = sched[w][start[gj] + k]; if (r == q) continue;
                mult[q][r]--; mult[r][q]--; mult[p][r]++; mult[r][p]++; }
            sched[w][i] = q; sched[w][j] = p; where[w][q] = i; where[w][p] = j;
            cost += d;
            if (cost < best) { best = cost; }
        }
        if ((it & 0xfffff) == 0) { double f = (double)it / maxit; double cyc = fmod(f * 8, 1.0);
            T = 0.6 * pow(0.08 / 0.6, cyc); }   /* 8 cooling cycles 0.6 -> 0.08 */
    }
    fprintf(stderr, "final cost %d best %d\n", cost, best);
    if (cost) return 2;
    for (int w = 0; w < R; w++) {
        for (int g = 0; g < ng; g++) {
            for (int k = 0; k < gsz[g]; k++) printf("%d%s", sched[w][start[g] + k] + 1, k + 1 < gsz[g] ? " " : "");
            printf(g + 1 < ng ? "|" : "\n");
        }
    }
    return 0;
}
