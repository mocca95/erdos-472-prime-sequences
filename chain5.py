"""Exhaustive finite counts for chain5.tex. Run python3 chain5.py > chain5.txt.

Requires Python 3.10+ and only the standard library. The main boxes stop
testing at the fourth success. The separate 112 projection counts distinct
first outputs as well as seeds. All intervals use their stated endpoints.
"""
from collections import Counter
from functools import cache
from math import isqrt


SCALES = (500, 5_000, 50_000)
WORDS = ('', '1', '11', '12', '111', '112', '113', '121', '122', '123')
PREFIXES = ((), (2,), (3,), (5,), (2, 3), (2, 5), (3, 5), (2, 3, 5))


def sieve(n):
    flags = bytearray([1]) * (n + 1)
    flags[0:2] = bytes(2)
    for d in range(2, isqrt(n) + 1):
        if flags[d]:
            flags[d*d::d] = bytes((n - d*d) // d + 1)
    return flags


def pack(flags):
    bits = bytearray((len(flags) + 7) // 8)
    for i, flag in enumerate(flags):
        if flag:
            bits[i // 8] |= 1 << (i % 8)
    return bits


def prime_tables(prime):
    # Bit j of table[b][r] tests 1 + 2*(r + b*j). The largest possible
    # fourth candidate uses the last two terms at every step, giving
    # 3*(smaller-1) + 5*(larger-1) + 1 < 21*X and slope at most 5.
    return {b: [pack(prime[1+2*r::2*b]) for r in range(b)] for b in range(1, 6)}


def classify(table, p, lo, hi, first):
    """Each bit corresponds to one odd q in [lo,hi]. Forms are 1+c+b*(q-1)."""
    start = lo | 1
    width = (hi - start) // 2 + 1

    def tests(c, b):
        # For q = start + 2*i, the required bit is at j+i in table[b][r].
        # Any extra high bits are discarded by intersection with live seeds.
        shift, r = divmod(c // 2, b)
        j = shift + start // 2
        assert j + width <= 8 * len(table[b][r])
        data = table[b][r][j // 8:(j + width + 7) // 8]
        return int.from_bytes(data, 'little') >> (j % 8)

    exact, stable = {}, {}

    def visit(history, word, live, safe):
        c, b = history[-1]
        if first:
            # 2 gives an even composite. Exclude 3 and 5 at every row,
            # including the terminal row, to allow all eight subsets.
            safe &= ~(tests(c+2, b) | tests(c+4, b))
        for i, (a, d) in enumerate(history[:-1], 1):
            candidate = c+a, b+d
            won = live & tests(*candidate)
            live ^= won  # The first prime candidate wins.
            if won and len(word) < 3:
                visit(history + (candidate,), word + str(i), won, safe & won)
        exact[word] = live
        if first:
            stable[word] = safe & live

    seeds = tests(0, 1) & ((1 << width) - 1)
    history = ((p-1, 0), (0, 1))
    visit(history if first else history[::-1], '', seeds, seeds)
    return seeds, exact, stable


@cache
def trial(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def direct(seed):
    """Literal minimum over all earlier partners, independent of the sieve."""
    history = list(seed)
    word = ''
    while len(word) < 4:
        winner = min(((history[-1]+v-1, i) for i, v in enumerate(history[:-1], 1)
                      if trial(history[-1]+v-1)), default=None)
        if winner is None:
            break
        value, i = winner
        history.append(value)
        word += str(i)
    return word, history[len(seed):]


def check_row(p, lo, hi, first, seeds, exact, stable):
    expected, robust = Counter(), Counter()
    mask = 0
    for q in range(lo, hi + 1):
        if not trial(q):
            continue
        bit = 1 << ((q - (lo | 1)) // 2)
        mask |= bit
        seed = (p, q) if first else (q, p)
        word, terms = direct(seed)
        if len(word) < 4:
            expected[word] |= bit
            if first and all(direct(prefix + seed)[1] == terms for prefix in PREFIXES):
                robust[word] |= bit
    assert mask == seeds
    assert expected == Counter(exact) and robust == Counter(stable)


def boxes(X, prime, table):
    small, large, prefix = Counter(), Counter(), Counter()
    coverage = [0] * 4
    ps = [p for p in range(X, 2*X + 1) if prime[p]]
    if X == SCALES[0]:
        assert ps == list(filter(trial, range(X, 2*X + 1)))

    def count_row(p, lo, hi, first):
        seeds, exact, stable = classify(table, p, lo, hi, first)
        if X == SCALES[0]:
            check_row(p, lo, hi, first, seeds, exact, stable)
        counts = small if first else large
        counts['total'] += seeds.bit_count()
        counts.update({w: m.bit_count() for w, m in exact.items()})
        if first:
            prefix.update({w: m.bit_count() for w, m in stable.items()})
            return stable
        return exact

    for p in ps:
        forward = count_row(p, p+1, 3*X, True)
        reverse = count_row(p, (X+1)//2, p-1, False)
        # A different q is allowed for each length and position.
        for k in range(4):
            if not (forward.get('122'[:k]) and reverse.get('111'[:k])):
                break
            coverage[k] += 1
    entries = small['total'] + large['total']
    assert entries == len(ps) * (sum(prime[(X+1)//2:3*X+1]) - 1)
    print(f'X={X} primes p={len(ps)} simultaneous p through k=0,1,2,3', *coverage)
    for label, counts in (('p<q', small), ('q<p', large), ('prefix', prefix)):
        row = [counts[w] for w in WORDS]
        if label != 'prefix':
            row.extend([counts['total'] - sum(row), counts['total']])
        print(label, *row)
    return entries


def parallel(X, prime):
    """Count 112 in the separate projection box, grouping seeds by s."""
    ps = [p for p in range((X+5)//6, X//3 + 1) if prime[p]]
    T = V = T0 = V0 = pairs = stops = 0
    for s in range(X, 2*X + 1):
        eligible = prime[s] and prime[2*s-1]
        terminal = eligible and not prime[3*s-2]
        hits, ends = set(), set()
        if eligible:
            for p in ps:
                if prime[s+1-p] and prime[s+p-1] and not prime[s+2*p-2]:
                    hits.add(p)
                    if terminal and not (prime[2*s+p-2] or prime[3*s-1-p] or prime[3*s+p-3]):
                        ends.add(p)
        if X == SCALES[0]:
            assert eligible == (trial(s) and trial(2*s-1))
            assert terminal == (eligible and not trial(3*s-2))
            words = {p: direct((p, s+1-p))[0] for p in range(2, X)
                     if X <= 6*p <= 2*X and trial(p) and trial(s+1-p)}
            assert hits == {p for p, w in words.items() if w.startswith('112')}
            assert ends == {p for p, w in words.items() if w == '112'}
        T += eligible
        T0 += terminal
        V += bool(hits)
        V0 += bool(ends)
        pairs += len(hits)
        stops += len(ends)
    print(X, T, V, T0, V0, pairs, stops)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions are required')
    prime = sieve(21 * max(SCALES))
    table = prime_tables(prime)
    print('p in [X,2X], q in (p,3X] or [X/2,p), increasing seed order')
    print('L0 means immediate stop. Each word counts exact stops after its last index.')
    print('prefix restricts p<q to unchanged outputs and stop for all subsets of {2,3,5}')
    print('simultaneous requires prefix for 122 and q<p for 111, truncated at each length')
    print('box L0 1 11 12 111 112 113 121 122 123 L>=4 total (last two omitted for prefix)')
    checked = [boxes(X, prime, table) for X in SCALES]
    print('112 projection with s=p+q-1 in [X,2X] and p in [X/6,X/3]')
    print('T counts s with s and 2s-1 prime. T0 also requires 3s-2 composite.')
    print('V counts distinct s realized by 112. V0 also requires an exact stop.')
    print('X T V T0 V0 seeds_with_112_prefix seeds_stopping_at_112')
    for X in SCALES:
        parallel(X, prime)
    print(f'Direct checks at X={SCALES[0]} passed for {checked[0]} box entries and every projection s')
