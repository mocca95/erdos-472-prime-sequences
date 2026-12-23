// Strict-history scan, using only the necessary initial part of the list.
// Build with c++ -O3 -std=c++17 -Wall -Wextra -pedantic scan.cpp -o scan
#include <algorithm>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

using U = std::uint64_t;
struct OddSieve {
    // All queries are odd, nondecreasing, in [3,10^12).
    static constexpr U root = 1000000, bound = root * root;
    std::vector<U> primes, next;
    std::vector<unsigned char> composite;
    U start = 0, end = 0, used = 0;
    explicit OddSieve(U size) : composite(size) {
        std::vector<bool> marked(root+1);
        for (U p=3; p<=root; p+=2) {
            if (marked[p]) continue;
            primes.push_back(p);
            next.push_back((p*p)/2);
            for (U t=p*p; t<=root; t+=2*p) marked[t]=true;
        }
    }
    void advance() {
        start=end;
        end+=composite.size();
        std::fill(composite.begin(),composite.end(),0);
        while (used<primes.size() && next[used]<end) ++used;
        for (U i=0; i<used; ++i) {
            U j=next[i];
            for (; j<end; j+=primes[i]) composite[j-start]=1;
            next[i]=j;
        }
    }
    bool prime(U t) {
        if (t<3 || t>=bound || !(t&1) || t/2<start)
            throw std::runtime_error("query out of range");
        while (t/2>=end) advance();
        return !composite[t/2-start];
    }
};

int main(int argc, char **argv) {
    U target=argc>1 ? std::stoull(argv[1]) : 10000000;
    U size=argc>2 ? std::stoull(argv[2]) : 131072;
    if (size<1 || size>(1U<<26) || target<3 || target>10000000000ULL) return 2;
    OddSieve sieve(size);
    std::vector<U> initial{0,3,5}; // one-based
    U q=5, tests=0, record=0, before=0, index=0, power=10;
    std::cout << "terms last max_source max_gap first_left_index first_left_prime tests\n";
    for (U n=2; n<target; ++n) {
        for (U j=1; ; ++j) {
            if (j>=n || j>=initial.size())
                throw std::runtime_error("no certified strict source in retained prefix");
            U candidate=q+initial[j]-1;
            ++tests;
            if (!sieve.prime(candidate)) continue;
            if (j>record) { record=j; before=q; index=n; }
            q=candidate;
            if (initial.size()<=100000) initial.push_back(q);
            break;
        }
        if (n+1==power || n+1==target) {
            std::cout << n+1 << ' ' << q << ' ' << record << ' ' << initial[record]-1
                      << ' ' << index << ' ' << before << ' ' << tests << std::endl;
            power*=10;
        }
    }
}
