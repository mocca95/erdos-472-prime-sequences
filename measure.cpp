// c++ -O3 -std=c++17 -Wall -Wextra -pedantic measure.cpp -o /tmp/measure472
// On macOS add -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1".
// /tmp/measure472 > measure.txt
#include <algorithm>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <utility>
#include <vector>

namespace {
constexpr int N = 20000000;
constexpr int scales[] = {10, 100, 1000, 10000, 50000, 100000, 200000,
                          250000, 500000, 1000000, 2000000, 5000000,
                          10000000, 19999999, N};
using Word = std::uint64_t;
struct Bits {
    std::vector<Word> words;
    explicit Bits(int limit, bool full = false)
        : words(limit / 64 + 2, full ? ~Word(0) : 0) {}
    bool operator[](int i) const { return (words[i / 64] >> (i % 64)) & 1; }
    void set(int i) { words[i / 64] |= Word(1) << (i % 64); }
    void clear(int i) { words[i / 64] &= ~(Word(1) << (i % 64)); }
    Word read64(int i) const {
        int j = i / 64, b = i % 64;
        return b ? (words[j] >> b) | (words[j + 1] << (64 - b)) : words[j];
    }
};

Bits sieve() {
    // Every composite 6n+1 has a prime factor p>=5 with p^2<=6n+1.
    // As p^2=1 mod 6, all such n are (p^2-1)/6 + k*p, k>=0.
    // Crossing off the same progression for composite p is harmless.
    Bits S(2 * N, true);
    S.clear(0);
    for (int p = 5; p * p <= 12 * N + 1; p += 2)
        if (p % 3)
            for (int n = (p * p - 1) / 6; n <= 2 * N; n += p) S.clear(n);
    return S;
}

int T(int x) {
    long double u = std::log(static_cast<long double>(x));
    u *= u;
    return static_cast<int>(u * u);
}

std::vector<int> path(const Bits& S, Bits& H) {
    std::vector<int> terms{1, 2};
    H.set(1);
    H.set(2);
    int hmax = 0, index = 0, left = 0, violations = 0;
    std::cout << "Strict seed (7,13), normalized H=(1,2,...). All coordinates are x unless labelled prime.\n"
              << "Completed steps after the seed with endpoint <= Y. Rank and left are for the first maximum.\n"
              << "Y terms last last_prime max_h source_rank left h_gt_T_from_x_ge_3\n";
    int next = 0;
    for (int y : scales) {
        while (terms.back() <= y) {
            int x = terms.back();
            std::size_t j = 0;
            while (terms[j] < x && !S[x + terms[j]]) ++j;
            int h = terms[j];
            if (h >= x) throw std::runtime_error("strict path terminated");
            next = x + h;
            if (next > y) break;
            if (h > hmax) { hmax = h; index = static_cast<int>(j) + 1; left = x; }
            if (x >= 3 && h > T(x)) ++violations;
            H.set(next);
            terms.push_back(next);
        }
        std::cout << y << ' ' << terms.size() << ' ' << terms.back() << ' '
                  << 6 * terms.back() + 1 << ' ' << hmax << ' ' << index << ' '
                  << left << ' ' << violations << '\n';
    }
    std::cout << "First term beyond N = " << next << ". Steps h>T(x), x>=3, as (x,h)\n";
    for (std::size_t i = 2; i + 1 < terms.size(); ++i)
        if (terms[i+1] - terms[i] > T(terms[i]))
            std::cout << '(' << terms[i] << ',' << terms[i+1] - terms[i] << ")\n";
    return terms;
}

// For q in S let h(q) be the first h in H with q+h in S, allowing h>=q
// as required by the anchor definition. For t>q and t-q<=T(Y), an admissible
// h exists in A=H intersect [1,T(Y)] iff h(q)<=t-q. Thus q rules out all
// t in (q,q+h(q)) within T(Y). Keep the most recent such q using a stack.
// D[t] is the least disqualifying distance, or cap+1 if none through cap.
// For EVERY scale Y<=N, t in S intersect I_Y is an anchor iff D[t]>T(Y).
std::vector<int> distances(const Bits& S, const std::vector<int>& terms) {
    int cap = T(N);
    std::vector<int> D(3 * N / 4 + 1);
    std::vector<std::pair<int,int>> active;
    for (int t = 1; t <= 3 * N / 4; ++t) {
        if (!S[t]) continue;
        while (!active.empty() && active.back().second < t) active.pop_back();
        D[t] = active.empty() ? cap + 1 : t - active.back().first;
        int end = t + cap;
        for (int h : terms) {
            if (h > cap) break;
            if (S[t + h]) { end = t + h - 1; break; }
        }
        if (end > t) active.emplace_back(t, end);
    }
    return D;
}

void anchors(const Bits& S, const Bits& H, const std::vector<int>& terms,
             const std::vector<int>& D) {
    std::cout << "\nA = H intersect [1,T(Y)]. B = B_Y(A). Counts restricted to closed I_Y.\n"
              << "Pairs count t<Y-t once, both in the indicated set, without residue restrictions.\n"
              << "Y T(Y) size_A S H B B_in_H pairs_S pairs_B\n";
    for (int y : scales) {
        int u = T(y), s = 0, h = 0, b = 0, bh = 0, ps = 0, pb = 0;
        for (int t = (y + 3) / 4; t <= 3 * y / 4; ++t) {
            if (!S[t]) continue;
            bool anchor = D[t] > u;
            ++s;
            h += H[t];
            b += anchor;
            bh += anchor && H[t];
            if (2 * t < y && S[y - t]) {
                ++ps;
                pb += anchor && D[y - t] > u;
            }
        }
        auto a = std::upper_bound(terms.begin(), terms.end(), u) - terms.begin();
        std::cout << y << ' ' << u << ' ' << a << ' ' << s << ' ' << h << ' '
                  << b << ' ' << bh << ' ' << ps << ' ' << pb << '\n';
    }
}

struct Summary {
    int failures = 0, minimum = N, first = 0;
    void add(int count, int x) {
        if (!count) ++failures;
        if (count < minimum) { minimum = count; first = x; }
    }
};

void witnesses(const Bits& S, const std::vector<int>& D) {
    // As x grows, T(T(x)) is nondecreasing. Remove t as soon as its
    // disqualifying distance is in range. The restriction to I_Y is
    // applied separately. For x>=5, Y=T(x)>=3.
    Bits B(T(N));
    std::vector<std::pair<int,int>> expiry;
    for (int t = 1; t <= 3 * T(N) / 4; ++t) {
        if (!S[t]) continue;
        B.set(t);
        expiry.emplace_back(D[t], t);
    }
    std::sort(expiry.begin(), expiry.end());
    std::size_t j = 0;
    std::cout << "\nFor each x in S in [L,R], Y=T(x). Count t in I_Y with x+t in S.\n"
              << "Full uses t in S. Prefix uses t in B_Y(H intersect [1,T(Y)]).\n"
              << "Each group gives zero counts, minimum over x, and first x attaining it.\n"
              << "L R size_S full_zero full_min full_x prefix_zero prefix_min prefix_x\n";
    int low = 5;
    for (int high : {10, 100, 1000, 10000, 100000, 1000000, N/2 - 1, N}) {
        int total = 0;
        Summary full, prefix;
        for (int x = low; x <= high; ++x) {
            if (!S[x]) continue;
            ++total;
            int y = T(x), u = T(y), a = (y + 3) / 4, b = 3 * y / 4;
            while (j < expiry.size() && expiry[j].first <= u)
                B.clear(expiry[j++].second);
            int f = 0, p = 0;
            // Each word tests 64 consecutive t by aligning S[x+t] with
            // S[t] and B[t]. Mask the two endpoints of the closed interval.
            for (int i = a / 64; i <= b / 64; ++i) {
                Word w = S.read64(x + 64 * i);
                if (i == a / 64) w &= ~Word(0) << (a % 64);
                if (i == b / 64) w &= ~Word(0) >> (63 - b % 64);
                f += __builtin_popcountll(w & S.words[i]);
                p += __builtin_popcountll(w & B.words[i]);
            }
            full.add(f, x);
            prefix.add(p, x);
        }
        std::cout << low << ' ' << high << ' ' << total << ' ' << full.failures
                  << ' ' << full.minimum << ' ' << full.first << ' ' << prefix.failures
                  << ' ' << prefix.minimum << ' ' << prefix.first << '\n';
        low = high + 1;
    }
    std::cout << "At x=3, Y=1, I_Y has no integers. B_Y is defined only for Y>=3.\n"
              << "Finite diagnostics only. No eligibility or step bounds are assumed.\n"
              << "At small scales t or members of A can exceed x. Witnesses need not be strict steps.\n"
              << "For Y<=N, 2K(Y)<=136. Even before residue exclusions there are fewer than d/2\n"
              << "positive pairs a<b with sum d, below d^(19/20) throughout this small d range.\n";
}

// For each selected actual row, compare the greedy history with the
// complete set of earlier primes in the same progression. Deleting the
// winners in the history column leaves all earlier decisions unchanged.
void counts(const Bits& S, const Bits& H, const std::vector<int>& terms) {
    std::cout << "\nActual rows. Counts of t<x with x+t in S, for t in S and in the history.\n"
              << "limit x all history left_after_deleting_history_successes\n";
    for (int limit : scales) {
        auto after = std::upper_bound(terms.begin(), terms.end(), limit);
        int x = *(after-1);
        int all = 0, history = 0;
        for (int t = 1; t < x; ++t) {
            if (!S[t] || !S[x+t]) continue;
            ++all;
            history += H[t];
        }
        int check = 0;
        for (auto v = terms.begin(); v < after-1; ++v) check += S[x+*v];
        if (!check || check != history) throw std::runtime_error("row count");
        std::cout << limit << ' ' << x << ' ' << all << ' ' << history << ' '
                  << all-history << '\n';
    }
}
} // namespace

int main() {
    Bits S = sieve(), H(N);
    auto terms = path(S, H);
    auto D = distances(S, terms);
    anchors(S, H, terms, D);
    witnesses(S, D);
    counts(S,H,terms);
}
