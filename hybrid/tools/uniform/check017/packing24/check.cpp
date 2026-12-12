#include "finish.hpp"
int main(int argc, char **argv) {
    if (argc != 2)
        return 1;
    int size = stoi(argv[1]);
    if (size != 3 && size != 4)
        return 1;
    Group first;
    while (cin >> first) {
        vector<Week> prefix(size, Week(6));
        prefix[0][0] = first;
        for (int k = 1; k < 6 * size; k++)
            if (!(cin >> prefix[k / 6][k % 6]))
                return 1;
        test(prefix);
    }
    report();
}
