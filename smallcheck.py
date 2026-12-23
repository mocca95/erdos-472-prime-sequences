"""Finite checks for the two certificate recursions and the sparse extension."""
from itertools import combinations
from math import isqrt


def powerset(points):
    for k in range(len(points)+1):
        for v in combinations(points, k):
            yield set(v)


def certify(S, M, filtered):
    """Literal predicates, evaluating only positions in the finite set."""
    U = {v for v in S if v <= M}
    C = U.copy()
    for t in sorted(S - U):
        pred = [q for q in S if q >= M and q < t < 2*q]
        if filtered and not any(
            t-q in U and all(q+c not in S for c in C if c < t-q)
            for q in pred
        ):
            continue
        U.add(t)
        if all(any(q+c in S and q+c <= t for c in C) for q in pred if q in U):
            C.add(t)
    return C, U


def exhaustive():
    tests = steps = failures = 0
    for S in powerset(range(1, 11)):
        for M in S:
            for filtered in (False, True):
                C, U = certify(S, M, filtered)
                for x in U:
                    if x < M:
                        continue
                    forced = {c for c in C if c <= x}
                    g = min((c for c in C if c < x and x+c in S), default=x)
                    for free in powerset({v for v in U-C if v < x}):
                        tests += 1
                        H = forced | free | {x}
                        t = min((x+h for h in H if h < x and x+h in S), default=None)
                        if t is None:
                            failures += 1
                            assert g == x
                        else:
                            steps += 1
                            assert t <= x+g and t in U
                            assert {c for c in C if c <= t} <= H | {t}
    print('Finite certificate tests', tests, 'successful steps', steps, 'stops', failures)


def prime(x):
    return x >= 2 and all(x % d for d in range(2, isqrt(x)+1))


def sparse(seed, length):
    """Use a strict prime prefix, then verify the reserved candidate rule."""
    path = list(seed)
    while len(path) < length:
        path.append(next(path[-1]+p-1 for p in path[:-1] if prime(path[-1]+p-1)))
    b = [v-1 for v in path]
    u = b[-2]+b[-1]
    b.extend([u, u+b[-1], 2*u])
    pos = len(b)-1
    modulus = 1
    for p in filter(prime, range(2, 48)):
        a, f, j = 1, 2, 3
        while j < 6 or f % p:
            a, f, j = f, a+f, j+1
            b.append(f*u)
        v = f*u
        b.extend([v+a*u, 2*v])
        assert all(w % modulus == 0 for w in b[pos:])
        modulus *= p
        assert v % modulus == 0 and b[-1] % modulus == 0
        pos = len(b)-1
        u = v
    extension = {v+1 for v in b[length:]}
    for i in range(length-1, len(b)-1):
        candidates = [b[i]+w+1 for w in b[:i]]
        assert min(candidates) > path[-1]
        assert min(extension.intersection(candidates)) == b[i+1]+1
    assert all(5*b[i+1] >= 6*b[i] for i in range(length+2, len(b)-1))
    print('Seed', seed, 'prime prefix', length, 'last prime', path[-1],
          'extra terms', len(extension), 'last bit length', (b[-1]+1).bit_length())


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions are required')
    exhaustive()
    sparse((3, 5), 2)
    sparse((3, 5), 1000)
    sparse((7, 13), 250)
    sparse((7, 19), 2)  # Even a terminal prefix can be extended in another set.
