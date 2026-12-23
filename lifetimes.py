"""Find and verify exact strict lifetimes for two finite common histories."""
from functools import cache
from itertools import combinations
from math import isqrt


W = 2310
CASES = ((17, 6_000_000, 15), (47, 30_000_000, 30))  # T, X, size of H
PREFIXES = ((), (3,), (5,), (3, 5))

# Before the terminal test, at most T-2 winning partners, each below X/2,
# have extended p <= 2X. Even a candidate using a previous term is < 2y
# for the current term y, so the following bound covers all primality tests.
LIMIT = max((T+2)*X for T, X, _ in CASES)


def small_primes(n):
    sieve = bytearray(b'\x01')*(n+1)
    for d in range(2, isqrt(n)+1):
        if sieve[d]:
            sieve[d*d::d] = bytes((n-d*d)//d+1)
    return [d for d in range(2, n+1) if sieve[d]]


DIVISORS = small_primes(isqrt(LIMIT))


@cache
def prime(n):
    assert 2 <= n <= LIMIT
    root = isqrt(n)
    for d in DIVISORS:
        if d > root:
            break
        if n % d == 0:
            return False
    return True


def exact(history, p, k):
    """Scan all earlier terms in order, including p and later terms once eligible."""
    earlier = list(history)
    y = p
    for i in range(k+1):
        for q in earlier:
            candidate = y+q-1
            if prime(candidate):
                assert 5 < q < p  # Every winner must come from the retained list.
                earlier.append(y)
                y = candidate
                break
        else:
            return i == k
    return False  # A successful (k+1)-st step rules out this witness.


def witness(T, X, r, k, histories):
    # First combine the congruences modulo 30, 7 and 11, then impose T.
    base = next(n for n in range(r, W, 30) if (n+2) % 7 == (n+4) % 11 == 0)
    start = base + W*((-k-1-base)*pow(W, -1, T) % T)
    for p in range(X+(start-X) % (W*T), 2*X+1, W*T):
        if not prime(p):
            continue
        assert p % 30 == r and (p+2) % 7 == (p+4) % 11 == (p+k+1) % T == 0
        if all(exact(history, p, k) for history in histories):
            return p
    raise RuntimeError(f'No witness for T={T}, r={r}, k={k}')


def check(T, X, size):
    assert prime(T) and prime(3) and prime(5)
    lo = X//10
    H = tuple(h for h in range(lo+(1-lo) % W, X//2, W)
              if (h-1) % T == 1 and prime(h))[:size]
    assert len(H) == size and all(X <= 10*h and 2*h < X for h in H)
    histories = [prefix + tuple(h for h in H if h not in E)
                 for prefix in PREFIXES
                 for d in range(3) for E in combinations(H, d)]
    print(f'T={T} X={X} |H|={size} variants per p={len(histories)}')
    print('H', *H)
    print('k  p=13 mod 30  p=11 mod 30')
    for k in range(T-1):
        a, b = (witness(T, X, r, k, histories) for r in (13, 11))
        print(f'{k:2} {a:11} {b:12}')
    if T == 17:
        # Same terminal obstruction, but the second path stops too early.
        other = 7_600_633
        assert X <= other <= 2*X and prime(other)
        assert k == 15 and a == 9_210_703 and (a-other) % (W*T) == 0
        assert exact(H, a, 15) and exact(H, other, 10)
    print('Verified seeds', 2*(T-1)*len(histories),
          'successful steps', (T-1)*(T-2)*len(histories))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions are required')
    for case in CASES:
        check(*case)
