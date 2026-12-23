"""Finite witness for the modified rule. Python 3, no dependencies."""
from functools import lru_cache
from math import isqrt


def trial(n):
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    return all(n % d for d in range(3, isqrt(n) + 1, 2))


@lru_cache(maxsize=30000)
def prime(n):
    # Fermat's congruence only rejects. Prove every positive by trial division.
    if n <= 200:
        return trial(n)
    return pow(2, n - 1, n) == 1 and trial(n)


def candidates(p, k):
    """Sieve h, q and the k prescribed targets on an interval in (p/8,p/2)."""
    assert p > 2000
    start, stop = p // 48 + 1, p // 12
    # h = 1+6r, q = p+6r, x_j = p+j*(p-1+6r).
    forms = [(1, 6), (p, 6)] + [(p + j * (p - 1), 6 * j)
                                for j in range(1, k + 1)]
    forbidden = []
    for ell in range(5, 200):
        if not trial(ell):
            continue
        residues = set()
        for a, b in forms:
            if b % ell:
                residues.add((-a * pow(b, -1, ell)) % ell)
            elif a % ell == 0:
                return
        forbidden.extend((ell, rem) for rem in sorted(residues))
    step = 1 << 19
    for first in range(start, stop, step):
        size = min(step, stop - first)
        ok = bytearray(b'\1') * size
        for ell, rem in forbidden:
            offset = (rem - first) % ell
            ok[offset::ell] = bytes((size - offset + ell - 1) // ell)
        idx = ok.find(1)
        while idx >= 0:
            r = first + idx
            values = [a + b * r for a, b in forms]
            if (all(pow(2, n - 1, n) == 1 for n in values)
                    and all(prime(n) for n in values)):
                yield 1 + 6 * r
            idx = ok.find(1, idx + 1)


def search(history, lengths, separate, used=()):
    if not lengths:
        return []
    p, k = history[-1], lengths[0]
    for h in candidates(p, k):
        q = p + h - 1
        span = [q] + [p + j * (q - 1) for j in range(1, k + 1)]
        if h in used or (separate and any(s > h and prime(s - h + 1) for s in history)):
            continue
        if separate and any(prime(v - s + 1) for s in history for i, v in enumerate(span)
               if s != p or i > 1):
            continue
        for i, current in enumerate(span):
            winner = (p if i == 0 else q) if i < k else None
            if any(s != winner and prime(current + s - 1)
                   for s in history + span[:i]):
                break
        else:
            tail = search(history + span, lengths[1:], separate, used + (h,))
            if tail is not None:
                return [h] + tail
    return None


def verify(p0, lengths, partners, separate):
    """Reconstruct by the literal rule, with no sieve or prescribed successors."""
    assert len(lengths) == len(partners) == len(set(partners))
    hist = [p0, p0 + partners[0] - 1]
    assert all(trial(n) and n % 6 == 1 for n in hist + partners)
    print("seed", *hist)
    print("block start auxiliary q ordinary_steps terminal")
    tests = 0
    for b, (k, h) in enumerate(zip(lengths, partners)):
        if b:
            assert h not in hist and trial(hist[-1] + h - 1)
            hist.append(hist[-1] + h - 1)
        p, q = hist[-2:]
        assert 2 < 2 * h < p and q % 6 == 1 and p < q
        old = hist[:-1]
        assert not separate or all(not trial(s - h + 1) for s in old if s > h)
        run = 0
        while True:
            assert not separate or all(not trial(hist[-1] - s + 1) for s in old
                       if s != p or run > 1)
            tests += len(hist) - 1
            wins = [s for s in hist[:-1] if trial(hist[-1] + s - 1)]
            if not wins:
                break
            assert wins == [p if run == 0 else q]
            hist.append(hist[-1] + min(wins) - 1)
            run += 1
            assert run <= k
        assert run == k
        print(b, p, h if b else "-", q, run, hist[-1])
    print("terms", len(hist), "interventions", len(partners) - 1,
          "ordinary_steps", sum(lengths), "strict_tests", tests)


def verify_dyadic_window():
    """A separate witness also passing the size bounds for exponent A=k."""
    from fractions import Fraction

    # log 2 = 2 atanh(1/3). Bound omitted positive terms geometrically.
    j = 14
    lo = sum(Fraction(2, (2*i+1)*3**(2*i+1)) for i in range(j))
    hi = lo + Fraction(9, 8) * Fraction(2, (2*j+1)*3**(2*j+1))
    start = p = 1_000_000_009
    lengths = [1, 1, 2, 2]
    hs = [17_875_771, 34_174_111, 3_015_349, 11_857_819]
    for k, h in zip(lengths, hs):
        e = p.bit_length() - 1
        x = 1 << e
        assert h * (e * lo)**(k+1) >= p >= h * ((e+1) * hi)**k
        assert (h-1)**2 * (e * lo)**(2*k+1) >= (3*x)**2
        assert (h-1)**2 * (e * hi)**(2*k+1) <= (4*x)**2
        p += k * (p + h - 2)
    print("additional separation and dyadic size tests, A=k")
    verify(start, lengths, hs, True)


if __name__ == "__main__":
    seed_start = 10000141
    for plan, separate in (([1, 1, 2, 3, 4], False), ([1, 2, 3], True)):
        print("additional separation tests", separate)
        witness = search([seed_start], plan, separate)
        assert witness
        verify(seed_start, plan, witness, separate)
    verify_dyadic_window()
