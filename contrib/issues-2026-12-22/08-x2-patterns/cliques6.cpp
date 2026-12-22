// Complete a prescribed triple of fours weeks by finding cliques in the
// graph of compatible extra weeks. No symmetry restrictions on the extras.
#include "../../../hybrid/tools/uniform/check017/packing24/extra.hpp"
using Block = array<uint64_t, 4>;
constexpr int WIDTH = 256;

template <class Func>
void pairs(Group group, Func emit) {
    for (Group x = group; x; x &= x - 1)
        for (Group y = x & (x - 1); y; y &= y - 1)
            emit(24 * countr_zero(x) + countr_zero(y));
}

void witness(const vector<Week> &weeks, int doubles, int trios, int fours) {
    if (!valid_season(weeks, doubles, trios, fours))
        throw runtime_error("invalid season");
    cout << "Solution " << doubles << '/' << trios << '/' << fours << '\n';
    for (const auto &w : weeks) {
        for (Group g : w)
            cout << g << ' ';
        cout << '\n';
    }
    cout.flush();
    exit(2);
}

void scan(vector<Week> prefix, bool emit_seven) {
    remaining(prefix);  // Validate the input before renumbering.
    Group first = prefix[0][0];
    int order[24]{}, lo = 0, hi = 4;
    for (int i = 0; i < 24; ++i)
        order[i] = (first >> i & 1) ? lo++ : hi++;
    for (auto &w : prefix)
        for (auto &g : w) {
            Group image = 0;
            for (Group x = g; x; x &= x - 1)
                image |= 1u << order[countr_zero(x)];
            g = image;
        }
    ++tested;
    Extra extra(remaining(prefix));
    auto &groups = extra.groups;
    auto &codes = extra.codes;
    int n = codes.size();
    vector<vector<int>> adj(n);
    vector<Block> clash(groups.size());
    // For each block of earlier weeks, store which weeks contain each
    // pair. OR the six pair masks of each group, then of the six groups
    // in a week. Every remaining bit gives an edge to an earlier week.
    for (int base = 0; base < n; base += WIDTH) {
        Block used[24 * 24]{};
        int size = min(n - base, WIDTH);
        for (int j = 0; j < size; ++j)
            for (int id : codes[base + j])
                pairs(groups[id], [&](int e) { used[e][j / 64] |= 1ULL << (j % 64); });
        for (int t = 0; t < groups.size(); ++t) {
            Block mask{};
            pairs(groups[t], [&](int e) {
                for (int b = 0; b < 4; ++b)
                    mask[b] |= used[e][b];
            });
            clash[t] = mask;
        }
        for (int i = base + 1; i < n; ++i) {
            Block mask{};
            for (int id : codes[i])
                for (int b = 0; b < 4; ++b)
                    mask[b] |= clash[id][b];
            for (int b = 0; b < 4 && base + 64 * b < i; ++b)
                for (uint64_t bits = ~mask[b]; bits; bits &= bits - 1) {
                    int j = base + 64 * b + countr_zero(bits);
                    if (j >= i)
                        break;
                    adj[i].push_back(j);
                }
        }
    }
    // Adjacency lists contain smaller neighbours in increasing order.
    vector<int> marked(n, -1);
    for (int i = 0; i < n; ++i) {
        for (int j : adj[i])
            marked[j] = i;
        for (int j : adj[i])
            for (int k : adj[j])
                if (marked[k] == i) {
                    { ++six; }
                    prefix.resize(3);
                    for (int t : {i, j, k})
                        prefix.push_back(extra.week(t));
                    { for (const auto &w : prefix) for (auto g : w) cerr << g << " "; cerr << "\n"; }
                    Graph rest = remaining(prefix);
                    if (resolve(rest, 0, 2, 1, prefix))
                        witness(prefix, 1, 2, 6);
                    for (int l : adj[k]) {
                        if (marked[l] != i || !binary_search(adj[j].begin(), adj[j].end(), l))
                            continue;
                        ++seven;
                        prefix.push_back(extra.week(l));
                        Graph leave = remaining(prefix);
                        if (emit_seven) {
                            for (const auto &w : prefix)
                                for (auto g : w)
                                    cerr << g << ' ';
                            cerr << '\n';
                        }
                        if (resolve(leave, 0, 0, 2, prefix))
                            witness(prefix, 2, 0, 7);
                        if (resolve(leave, 0, 1, 0, prefix)) {
                            if (!valid_season(prefix, 0, 1, 7))
                                throw runtime_error("invalid control");
                            ++controls;
                            prefix.pop_back();
                        }
                        prefix.pop_back();
                    }
                }
    }
}

int main(int argc, char **argv) {
    bool emit_seven = argc == 2 && string_view(argv[1]) == "--seven";
    if (argc != 1 && !emit_seven)
        return 1;
    vector<Week> prefix(3, Week(6));
    while (cin >> prefix[0][0]) {
        for (int k = 1; k < 18; ++k)
            if (!(cin >> prefix[k / 6][k % 6]))
                return 1;
        scan(prefix, emit_seven);
    }
    report();
}
