// Predecessor tests for problem 472, with and without the upper restriction.
// M = 2. C and U are computed without observing the greedy path.
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <vector>

constexpr int N = 20000000;
constexpr int checkpoints[] = {100, 1000, 10000, 100000, 1000000, N/2, N};

using Table = std::vector<bool>;
Table normalized_primes() {
    // At square p^2, 6x+1 = p^2, then x increases by p. A composite
    // 6x+1 is marked by its least prime divisor p >= 5.
    Table prime(2*N+1, true);
    prime[0] = false;
    for (int p = 5; p*p <= 12*N+1; p += 2)
        if (p%3) for (int x = (p*p-1)/6; x <= 2*N; x += p)
            prime[x] = false;
    return prime;
}

// All normalized seeds ending at this fixed prime coordinate that
// contain C through the maximum required shift. All choices of larger
// partners are irrelevant until the first term beyond N.
void families(const Table& S, const std::vector<int>& C, int bound) {
    constexpr int start = 9999997;
    if (!S[start] || bound >= start) throw std::runtime_error("endpoint");
    std::vector<int> optional;
    for (int h = 1; h <= bound; ++h)
        if (S[h] && !std::binary_search(C.begin(), C.end(), h))
            optional.push_back(h);
    if (optional.size() >= 16) throw std::runtime_error("mask width");
    int free = std::count(S.begin()+bound+1, S.begin()+start, true);
    std::vector<std::uint16_t> options(N+1-start), mandatory(N+1-start);
    for (int q = start; q <= N; ++q) {
        if (!S[q]) continue;
        int g = 0;
        for (int h : C) {
            if (h > bound) break;
            if (S[q+h]) { g = h; break; }
        }
        if (!g || g >= 65536) throw std::runtime_error("mandatory");
        mandatory[q-start] = g;
        for (unsigned j = 0; j < optional.size() && optional[j] < g; ++j)
            if (S[q+optional[j]]) options[q-start] |= (1u<<j);
    }
    int low = N+1, high = 0;
    unsigned argmin = 0, argmax = 0;
    for (unsigned mask = 0; mask < (1u<<optional.size()); ++mask) {
        int n = 0;
        for (int q = start; q <= N; ++n) {
            unsigned winners = options[q-start] & mask;
            q += winners ? optional[__builtin_ctz(winners)] : mandatory[q-start];
        }
        if (n < low) { low = n; argmin = mask; }
        if (n > high) { high = n; argmax = mask; }
    }
    std::cout << "Seeds ending at " << start << ". Free large shifts " << free
              << ". Optional shifts in bit order";
    for (int h : optional) std::cout << ' ' << h;
    std::cout << "\nSteps to first term above limit. Min " << low << " mask " << argmin
              << ". Max " << high << " mask " << argmax << "\n\n";
}

void compute(const Table& S, bool filter) {
    Table U = filter ? Table(2*N+1) : S;
    U[1] = U[2] = true;
    std::vector<int> C{1};
    int end = 0, ns = 1, nu = 1, largest = 0, first = 0, misses = 0;
    int a = 0, biggap = 0, gapstart = 0;
    std::cout << (filter ? "Predecessor filter" : "Unfiltered") << '\n'
              << "limit |S| |U| |C| last_C max_g first_q missing max_C_gap gap_at\n";
    for (int q = 2; q <= N; ++q) {
        if (S[q]) {
            ++ns;
            if (U[q]) {
                ++nu;
                if (q >= end) {
                    if (q - C.back() > biggap) {
                        biggap = q - C.back();
                        gapstart = C.back();
                    }
                    C.push_back(q);
                }
            }
            // g(q) is the smallest certified shift, default q on failure.
            int g = q;
            for (int h : C) {
                if (h >= q) break;
                if (S[q+h]) { g = h; break; }
            }
            if (filter) {
                // In the upper test q need only be in S. The possible
                // winners extend up to and including the first C-success.
                for (int h = 1; h <= g && h < q; ++h)
                    if (U[h] && S[q+h]) U[q+h] = true;
            }
            if (U[q]) {
                // q prevents certification on the OPEN interval (q,q+g).
                end = std::max(end, q+g);
                if (g == q) ++misses;
                else if (g > largest) { largest = g; first = q; }
            }
        }
        if (q == checkpoints[a]) {
            std::cout << q << ' ' << ns << ' ' << nu << ' ' << C.size()
                      << ' ' << C.back() << ' ' << largest << ' ' << first
                      << ' ' << misses << ' ' << biggap << ' ' << gapstart << '\n';
            ++a;
        }
    }
    const auto needed = std::upper_bound(C.begin(), C.end(), largest) - C.begin();
    std::cout << "C through max_g has " << needed << " elements\n";
    if (misses) throw std::runtime_error("there are uncovered rows");

    if (!filter) families(S, C, largest);

    // Independent of the construction above, check the sandwich on the
    // actual greedy path from (1,2), stopping just after the limit.
    std::vector<int> H{1,2};
    while (H.back() <= N) {
        int x = H.back(), h = 0;
        for (int v : H) {
            if (v >= x) break;
            if (S[x+v]) { h = v; break; }
        }
        if (!h || !U[x]) throw std::runtime_error("upper/path check");
        H.push_back(x+h);
    }
    if (!std::includes(H.begin(), H.end(), C.begin(), C.end()))
        throw std::runtime_error("lower check");
    std::cout << "C subset H subset U through limit. H size " << H.size()-1
              << ", next " << H.back() << "\n";
}

int main() {
    auto S = normalized_primes();
    compute(S, false);
    std::cout << '\n';
    compute(S, true);
}
