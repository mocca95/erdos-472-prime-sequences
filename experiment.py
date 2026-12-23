"""Exact finite-field checks, then a reproducible illustration of Theorem 1.

Only the checks in local_checks() are exact identities. The random samples
and truncated Euler products below are illustrations, not used in the proof.
"""
from fractions import Fraction
from itertools import product
from math import exp, isqrt, log
from random import Random


def local_checks():
    checks = 0
    for p in (2, 3, 5, 7):
        units = range(1, p)
        for k in (1, 2, 3):
            for ell in (0, 1, 2):
                for rows in product(range(k), repeat=ell):
                    # Ordered winners and extra partners in the original forms.
                    counts = [0] * p
                    for v in product(units, repeat=1 + k + ell):
                        q = [v[0]]
                        for y in v[1:k+1]:
                            q.append((q[-1] + y - 1) % p)
                        if 0 in q:
                            continue
                        if all((q[j] + z - 1) % p for j, z in zip(rows, v[k+1:])):
                            counts[q[-1]] += 1
                    direct = [Fraction(c * p**(k+ell), (p-1)**(1+2*(k+ell)))
                              for c in counts]
                    # Transition probabilities multiplied by the row factors.
                    weights = [Fraction(0)] + [Fraction(1, p-1)] * (p-1)
                    for j in range(k):
                        new = [Fraction(0)] * p
                        for a in units:
                            allowed = [b for b in units if b != a-1]
                            s = Fraction(p * len(allowed), (p-1)**2)
                            for b in allowed:
                                new[b] += weights[a] * s**(1+rows.count(j)) / len(allowed)
                        weights = new
                    if direct != weights:
                        raise AssertionError((p, k, rows, direct, weights))
                    checks += 1
    print('exact local checks passed', checks)


def sieve(n):
    flags = bytearray([1]) * (n+1)
    flags[:2] = bytes(2)
    for p in range(2, isqrt(n)+1):
        if flags[p]:
            flags[p*p::p] = bytes(1+(n-p*p)//p)
    return flags


def sample_orbits(X, k, draws, rng):
    flags = sieve(X << k)  # each step less than doubles the previous term
    primes = [i for i in range(X+1) if flags[i]]
    for m in (round(log(X)/2), round(log(X)), round(log(X)**2)):
        success = [0]*k
        ones = 0
        for _ in range(draws):
            q = sorted(rng.sample(primes, m))
            for j in range(k):
                for source in q[:-1]:
                    t = q[-1] + source - 1
                    if flags[t]:
                        q.append(t)
                        success[j] += 1
                        break
                else:
                    break
            if len(q) == m+k and all(t % 3 == 1 for t in q[m-1:]):
                ones += 1
        print(X, m, *success, ones)


def sample_limit(k, draws, rng):
    # Approximate the limiting law with Euler factors up to 47 only.
    primes = [p for p, ok in enumerate(sieve(47)) if ok]
    for lam in (0.5, 1.0, float('inf')):
        tails = [0.0]*k
        ones = 0.0
        for _ in range(draws):
            a = [rng.randrange(1, p) for p in primes]
            keep = a[1] == 1
            weight = 1.0
            for j in range(k):
                s = 1.0
                for i, p in enumerate(primes):
                    bad = a[i] - 1
                    degree = p-1-int(bad != 0)
                    s *= p*degree/(p-1)**2
                    b = rng.randrange(1, degree+1)
                    a[i] = b + int(0 < bad <= b)
                weight *= (1-exp(-lam*s))
                tails[j] += weight
                keep = keep and a[1] == 1
            if keep:
                ones += weight
        print(lam, *(format(v/draws, '.5f') for v in tails + [ones]))


if __name__ == '__main__':
    local_checks()
    k, draws = 3, 20000
    rng = Random(472)
    print('sample counts out of', draws, 'per row')
    print('X m L>=1 L>=2 L>=3 L>=3_and_all_four_residues_1_mod_3')
    for X in (10000, 100000, 1000000):
        sample_orbits(X, k, draws, rng)
    print('limit estimates with primes through 47,', draws, 'draws per row')
    print('lambda L>=1 L>=2 L>=3 L>=3_and_all_four_residues_1_mod_3')
    sample_limit(k, draws, rng)
