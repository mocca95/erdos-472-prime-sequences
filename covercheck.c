/* Finite certificate for S = {x >= 1 : 6x+1 prime}, strict rule.
   All coordinates in the output are x, not the primes 6x+1. */
#include <stdio.h>
#include <stdlib.h>

enum { N = 20000000, K = 512, LIMIT = 6 * (N + K) + 1 };
static unsigned char composite[LIMIT / 2 + 1];  /* index i means 2i+1 */
static int in_S(int x) { return !composite[3 * x]; } /* x positive */
static unsigned char in_C[K + 1];
static int prefix[K], size;

/* Literal recursion for the small prefix. Here t-q < q. */
static int qualifies(int t)
{
    for (int q = t - 1; q > t / 2; --q) {
        if (!in_S(q)) continue;
        int h = 1;
        while (h <= t - q && !(in_C[h] && in_S(q + h))) ++h;
        if (h > t - q) return 0;
    }
    return 1;
}

static int nsets, freebits, low = N, high;
static int bit[K+1], cap;
static void check_families(int x, int length, int yes, int no)
{
    while (x<=N) {
        int h;
        for (h=1; h<=cap; ++h) {
            if (!in_S(h) || !in_S(x+h)) continue;
            if (in_C[h] || (yes & bit[h])) break;
            if (!(no & bit[h])) {
                /* Partition this family by the as yet undecided h. */
                check_families(x+h, length+1, yes | bit[h], no);
                no |= bit[h];
            }
        }
        if (h>cap) { fprintf(stderr,"Uncovered row\n"); exit(EXIT_FAILURE); }
        x+=h; ++length;
    }
    int multiplicity=1;
    for (int h=1; h<=cap; ++h)
        if (bit[h] && !((yes|no) & bit[h])) multiplicity*=2;
    nsets+=multiplicity;
    if (length<low) low=length;
    if (length>high) high=length;
}

int main(void)
{
    for (int p = 3; p <= LIMIT / p; p += 2)
        if (!composite[p / 2])
            for (int m = p * p; m <= LIMIT; m += 2 * p)
                composite[m / 2] = 1;

    for (int t = 1; t <= K; ++t) {
        in_C[t] = in_S(t) && (t <= 2 || qualifies(t));
        if (in_C[t]) prefix[size++] = t;
    }

    /* A witness h<=K is globally least if it is first in the prefix.
       Each q excludes exactly q<t<q+h from C: h<q implies t<2q
       throughout this interval. At t, only the largest right endpoint
       of intervals from earlier q matters. */
    int endpoint = 0, ns = 1, nc = 1, last = 1, largest = 0, first = 0;
    for (int q = 2; q <= N; ++q) {
        if (in_S(q)) {
            ++ns;
            if (q <= K && (q >= endpoint) != in_C[q]) {
                fprintf(stderr, "Prefix mismatch at %d\n", q);
                return EXIT_FAILURE;
            }
            if (q >= endpoint) { ++nc; last = q; }
            int i = 0;
            while (i < size && prefix[i] < q && !in_S(q + prefix[i])) ++i;
            if (i == size || prefix[i] >= q) {
                fprintf(stderr, "No strict witness through %d at q=%d\n", K, q);
                return EXIT_FAILURE;
            }
            int h = prefix[i];
            if (q + h > endpoint) endpoint = q + h;
            if (h > largest) { largest = h; first = q; }
        }
        if (q == N / 2 || q == N)
            printf("through %d: S=%d C=%d last_C=%d\n", q, ns, nc, last);
    }
    int count = 0;
    while (count < size && prefix[count] <= largest) ++count;
    printf("2<=q<=%d in S: checked=%d max_least_h=%d first_q=%d\n",
           N, ns - 1, largest, first);
    printf("C through %d: count=%d\n", largest, count);
    for (int i = 0; i < count; ++i)
        printf("%d%c", prefix[i], i + 1 == count ? '\n' : ' ');
    cap=largest;
    const int initial=9999997;
    if (!in_S(initial) || initial<=cap) return EXIT_FAILURE;
    for (int h=1; h<=cap; ++h)
        if (in_S(h) && !in_C[h]) {
            if (freebits>=29) return EXIT_FAILURE;
            bit[h]=1<<freebits++;
        }
    check_families(initial,0,0,0);
    if (nsets!=(1<<freebits)) return EXIT_FAILURE;
    printf("start=%d choices=%d min=%d max=%d\n", initial,nsets,low,high);
    return EXIT_SUCCESS;
}
