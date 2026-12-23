// Complete normalized seeds S intersected with [1,M], M in S within [X,2X).
// S consists of h >= 1 with 6h+1 prime. The omission budget resets each step.
// Leaving the band counts as failure even if the original rule continues.
#include <algorithm>
#include <iostream>
#include <set>
#include <stdexcept>
#include <vector>

using Table = std::vector<unsigned char>;
constexpr int largest_X = 5000000;

Table normalized_primes(int limit) {
    Table S(limit+1, 1);
    S[0] = 0;
    // Every composite 6x+1 has a least divisor p >= 5 coprime to 6.
    // Starting at p^2, its multiples congruent to 1 mod 6 are 6p apart.
    for (int p = 5; p*p <= 6*limit+1; p += 2)
        if (p%3) for (int x = (p*p-1)/6; x <= limit; x += p)
            S[x] = 0;
    return S;
}

// For every start M >= X, every possible in-band shift h < X in S
// is already in the seed. Hence the future minimum depends on x alone.
// The adversary can select any of the first r+1 destinations by blocking
// its predecessors. With <= r destinations it can block all of them.
std::vector<int> depths(const Table& S, const std::vector<int>& shifts, int X, int r) {
    std::vector<int> D(X, -1);  // -1 marks a non-seed.
    for (int x = 2*X-1; x >= X; --x) {
        if (!S[x]) continue;
        int seen = 0, best = X;
        for (int h : shifts) {
            if (x+h >= 2*X) break;
            if (!S[x+h]) continue;
            best = std::min(best, D[x+h-X]);
            if (++seen > r) break;
        }
        D[x-X] = seen > r ? 1+best : 0;
    }
    return D;
}

// Independent small check in prime coordinates, by trial division.
bool prime(int n) {
    for (int d = 2; d*d <= n; ++d)
        if (n%d == 0) return false;
    return n >= 2;
}

// Try every subset of at most r earlier terms, then follow each distinct
// winner with the full extended history. No pruning by destination rank.
int direct(std::vector<int>& history, int ceiling, int r) {
    int m = int(history.size())-1;
    std::set<int> winners;
    for (int d = 0; d <= std::min(r, m); ++d) {
        std::vector<int> omitted(m);
        std::fill_n(omitted.begin(), d, 1);
        do {
            int winner = ceiling;
            for (int i = 0; i < m; ++i) {
                int y = history.back()+history[i]-1;
                if (!omitted[i] && prime(y)) {
                    winner = y;
                    break;
                }
            }
            if (winner >= ceiling) return 0;
            winners.insert(winner);
        } while (std::prev_permutation(omitted.begin(), omitted.end()));
    }
    int best = ceiling;
    for (int y : winners) {
        history.push_back(y);
        best = std::min(best, direct(history, ceiling, r));
        history.pop_back();
    }
    return 1+best;
}

void check(const Table& S, const std::vector<int>& shifts) {
    int tests = 0;
    for (int X = 1; X <= 29; ++X) {
        for (int r = 0; r <= 2; ++r) {
            auto D = depths(S, shifts, X, r);
            // From 46 the adversary does better allowing 47 than forcing
            // 51. The former has only one in-band successor, the latter two.
            if (X == 29 && r == 1 && (D[46-X] != 1 || D[47-X] != 0 || D[51-X] != 1))
                throw std::runtime_error("shorter first jump");
            std::vector<int> seed;
            for (int M = 1; M < 2*X; ++M) {
                if (prime(6*M+1)) seed.push_back(6*M+1);
                if (M < X) continue;
                int expected = -1;
                if (seed.back() == 6*M+1) {
                    expected = direct(seed, 12*X+1, r);
                    ++tests;
                }
                if (D[M-X] != expected) throw std::runtime_error("direct check");
            }
        }
    }
    std::cout << "Direct history checks " << tests << " (X=1..29, r=0..2)\n";
}

int main() {
    auto S = normalized_primes(2*largest_X-1);
    std::vector<int> shifts;
    for (int h = 1; h < largest_X; ++h)
        if (S[h]) shifts.push_back(h);
    check(S, shifts);
    std::cout << "D = minimum successful steps inside [X,2X) with up to r omissions per step\n"
              << "B_k counts starts with D < k. min_left uses X <= M < 3X/2. Median is lower.\n"
              << "X r starts B_1 B_10 B_100 B_1000 min_left median max\n";
    for (int X : {10000, 100000, 1000000, largest_X}) {
        for (int r : {0, 1, 2, 4, 8, 16, 32}) {
            auto D = depths(S, shifts, X, r);
            std::vector<int> values;
            int left = X;
            for (int i = 0; i < X; ++i) {
                if (D[i] < 0) continue;
                values.push_back(D[i]);
                if (2*i < X) left = std::min(left, D[i]);
            }
            if (left == X) throw std::runtime_error("empty left half");
            std::sort(values.begin(), values.end());
            std::cout << X << ' ' << r << ' ' << values.size();
            for (int k : {1, 10, 100, 1000}) {
                auto first = std::lower_bound(values.begin(), values.end(), k);
                std::cout << ' ' << (first-values.begin());
            }
            std::cout << ' ' << left << ' ' << values[(values.size()-1)/2]
                      << ' ' << values.back() << '\n';
        }
    }
}
