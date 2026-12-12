// Use the original lane exact-cover checker on every seven-week type.
#define CHECK017_NO_MAIN
#include "../check.cpp"

int main() {
    for (auto &week : weeks)
        for (auto &group : week)
            cin >> group;
    for (auto &trio : trios)
        cin >> trio;
    int n;
    if (!(cin >> n))
        return 1;
    vector<array<int, 24>> symmetries(n);
    for (auto &a : symmetries)
        for (int &p : a)
            if (!(cin >> p) || p < 0 || p >= 24)
                return 1;
    prepare_lanes();
    int checked = 0;
    for (Players target = 0; target < possible.size(); ++target) {
        if (popcount(target) != 14 || possible[target] != 255)
            continue;
        bool least = true;
        for (const auto &a : symmetries) {
            Players image = 0;
            for (Players bits = target; bits; bits &= bits - 1)
                image |= 1u << a[countr_zero(bits)];
            if (image < target) {
                least = false;
                break;
            }
        }
        if (!least)
            continue;
        ++checked;
        if (feasible(target)) {
            cerr << "Feasible 14-player target " << target << '\n';
            return 1;
        }
    }
    cout << checked << endl;
}
