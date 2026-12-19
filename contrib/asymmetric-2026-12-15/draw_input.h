// Read the nine rows of opponent masks from trial_quads.py --scores.
// A valid seed supplies the group shapes. The searches only move occupants.
#pragma once
#include <cstdio>

template <class Matrix> bool read_draw(Matrix &g) {
    int once[25] = {}, twice[25] = {};
    for (auto &w : g) {
        for (int &x : w)
            if (scanf("%d", &x) != 1 || x <= 0 || x >= (1 << 25))
                return false;
        for (int i = 0; i < 25; i++) {
            if (w[i] & (1 << i))
                return false;
            for (int j = 0; j < i; j++)
                if (((w[i] >> j) ^ (w[j] >> i)) & 1)
                    return false;
            int d = __builtin_popcount(w[i]);
            if (d > 3)
                return false;
            once[i] += d == 1;
            twice[i] += d == 2;
        }
    }
    for (int i = 0; i < 25; i++)
        if (once[i] != 1 || twice[i] != 1)
            return false;
    return true;
}
