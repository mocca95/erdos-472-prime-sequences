/*
 * Independent check of the strict (3,5) trajectory.
 * cc -std=c11 -O3 -Wall -Wextra -pedantic verify.c -o verify
 * ./verify [number_of_terms]     (default 10^9)
 *
 * Stream ALL primes above 5 in order. Accept t if t-last+1 occurs
 * strictly before last in the trajectory. The number of ordered
 * source tests at such a transition is the one-based source rank.
 * No table of expected terms, gaps, or source indices is used.
 */
#include <inttypes.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

enum { ROOT = 260000, CAP = 16384, PERIOD = 7*11*13*17, BLOCK = 8*PERIOD };
static const unsigned residue[8] = {1,7,11,13,17,19,23,29};
static unsigned char pattern[PERIOD], mask[30], wheel[BLOCK];
static unsigned divisors[ROOT], rank[CAP];

static unsigned prepare(void)
{
    /* Byte j encodes the eight integers 30*j+r coprime to 30. */
    for (unsigned i = 0; i < 8; ++i) {
        mask[residue[i]] = (unsigned char)~(1u << i);
        for (unsigned j = 0; j < PERIOD; ++j) {
            unsigned v = 30*j + residue[i];
            if (v%7 && v%11 && v%13 && v%17)
                pattern[j] |= (unsigned char)(1u << i);
        }
    }
    /* Trial division, independent of the wheel sieve. */
    unsigned count = 0;
    for (unsigned v = 2; v <= ROOT; ++v) {
        unsigned i = 0;
        while (i < count && divisors[i]*divisors[i] <= v && v%divisors[i])
            ++i;
        if (i == count || divisors[i]*divisors[i] > v)
            divisors[count++] = v;
    }
    return count;
}

static void sieve(uint64_t base, unsigned count)
{
    /* base counts complete groups of 30 and is a multiple of PERIOD. */
    for (unsigned j = 0; j < BLOCK; j += PERIOD)
        memcpy(wheel + j, pattern, PERIOD);
    if (!base) wheel[0] = 0xfe; /* remove 1 and restore 7,11,13,17 */
    for (unsigned i = 0; i < count; ++i) {
        unsigned p = divisors[i];
        if (p <= 17) continue;
        if ((uint64_t)p*p >= 30*(base+BLOCK)) break;
        /* Cross off p*k, k>=p, separately for each residue of k. */
        uint64_t low = (30*base + p - 1)/p;
        if (low < p) low = p;
        uint64_t floor30 = low - low%30;
        for (unsigned r = 0; r < 8; ++r) {
            uint64_t k = floor30 + residue[r];
            if (k < low) k += 30;
            uint64_t product = k*p;
            unsigned char keep = mask[product%30];
            for (unsigned j = (unsigned)(product/30 - base); j < BLOCK; j += p)
                wheel[j] &= keep;
        }
    }
}

int main(int argc, char **argv)
{
    char *end = NULL;
    uint64_t target = argc > 1 ? strtoull(argv[1], &end, 10) : 1000000000;
    if (argc > 2 || (end && *end) || target < 3 || target > 1000000000)
        return 2;
    unsigned count = prepare();
    uint64_t n = 2, last = 5, tests = 0, power = 10, left = 0, pos = 0;
    unsigned record = 0;
    rank[3] = 1;
    rank[5] = 2;
    puts("terms last max_source max_gap first_left_index first_left_prime tests");
    for (uint64_t base = 0; 30*(base+BLOCK) <= (uint64_t)ROOT*ROOT; base += BLOCK) {
        sieve(base, count);
        for (unsigned j = 0; j < BLOCK; ++j) {
            unsigned bits = wheel[j];
            while (bits) {
                unsigned bit = (unsigned)__builtin_ctz(bits);
                bits &= bits-1;
                uint64_t t = 30*(base+j) + residue[bit];
                uint64_t source = t-last+1;
                if (source >= CAP) {
                    fputs("Unverified gap beyond lookup table\n", stderr);
                    return 1;
                }
                unsigned i = rank[source];
                if (!i || i >= n) continue;
                tests += i;
                if (source-1 > record) {
                    record = (unsigned)(source-1);
                    left = last;
                    pos = n;
                }
                last = t;
                ++n;
                if (t < CAP) rank[t] = (unsigned)n;
                if (n == power || n == target) {
                    printf("%" PRIu64 " %" PRIu64 " %u %u %" PRIu64
                           " %" PRIu64 " %" PRIu64 "\n",
                           n, last, rank[record+1], record, pos, left, tests);
                    fflush(stdout);
                    power *= 10;
                }
                if (n == target) return 0;
            }
        }
    }
    fputs("Sieve range exhausted\n", stderr);
    return 1;
}
