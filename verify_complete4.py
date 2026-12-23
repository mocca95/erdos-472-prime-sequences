"""Recompute complete4.txt independently of the C++ program.

Run python3 verify_complete4.py with Python 3.10+ and the standard library.
The only input is complete4.txt beside this script. No files are written.
Allow one CPU core, 256 MiB of RAM and a few minutes on a typical laptop.
The ranges below are fixed, regardless of the input. The largest band has
5,000,000 slots and the sieve covers odd integers below 60,000,000.

Final line on success
    OK: 714 direct history checks and 28 table rows match complete4.txt
Any failed comparison gives a nonzero exit status.
"""
from array import array
from bisect import bisect_left
from functools import cache
from itertools import combinations
from math import isqrt
from pathlib import Path


BANDS = (10_000, 100_000, 1_000_000, 5_000_000)
BUDGETS = (0, 1, 2, 4, 8, 16, 32)
THRESHOLDS = (1, 10, 100, 1000)


def prime_bits():
    """Sieve odd numbers in ordinary coordinates, then select 6h+1."""
    limit = 12 * max(BANDS)
    odd = bytearray([1]) * (limit // 2)  # index i represents 2i+1
    odd[0] = 0
    for p in range(3, isqrt(limit) + 1, 2):
        if odd[p // 2]:
            start = p * p // 2
            odd[start::p] = bytes(1 + (len(odd) - 1 - start) // p)
    flags = odd[::3]
    packed = bytearray((len(flags) + 7) // 8)
    for h, present in enumerate(flags):
        if present:
            packed[h // 8] |= 1 << (h % 8)
    return flags, packed


def depths(X, budgets, flags, packed):
    """Return starting slots and one array of guaranteed depths per budget."""
    slots = array('I', (x for x in range(X, 2 * X) if flags[x]))
    rank = array('I', [0]) * X
    scores = [array('I', [0]) * len(slots) for _ in budgets]
    needed = max(budgets) + 1
    for i in reversed(range(len(slots))):
        x = slots[i]
        rank[x - X] = i
        # A set bit h in the intersection means 6h+1 and 6(x+h)+1
        # are both prime. Since h < X, the partner is in every seed.
        width = min(512, 2 * X - x)
        while True:
            shifts = int.from_bytes(packed[:(width + 7) // 8], 'little')
            raw = packed[x // 8:(x + width + 7) // 8]
            targets = int.from_bytes(raw, 'little') >> (x % 8)
            mask = shifts & targets & ((1 << width) - 1)
            if mask.bit_count() >= needed or x + width == 2 * X:
                break
            width = min(2 * width, 2 * X - x)
        successors = []
        while mask and len(successors) < needed:
            bit = mask & -mask
            h = bit.bit_length() - 1
            successors.append(rank[x + h - X])
            mask ^= bit
        # With r omissions the adversary can choose any of the first
        # r+1 winners. When it can block them all, depth stays zero.
        for r, score in zip(budgets, scores):
            if len(successors) > r:
                score[i] = 1 + min(score[j] for j in successors[:r + 1])
    return slots, scores


@cache
def trial_prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def direct(history, ceiling, r):
    """Replay the small cases with actual primes and all omission subsets."""
    earlier = history[:-1]
    winners = set()
    for size in range(r + 1):
        for omitted in combinations(earlier, size):
            for q in earlier:
                y = history[-1] + q - 1
                if y >= ceiling:
                    return 0
                if q not in omitted and trial_prime(y):
                    winners.add(y)
                    break
            else:
                return 0
    return 1 + min(direct(history + (y,), ceiling, r) for y in winners)


def check_small(flags, packed):
    count = 0
    for X in range(1, 30):
        slots, scores = depths(X, range(3), flags, packed)
        primes = tuple(n for n in range(7, 12 * X + 1, 6) if trial_prime(n))
        starts = [(p - 1) // 6 for p in primes if p >= 6 * X + 1]
        if list(slots) != starts:
            raise SystemExit(f'Incorrect starting slots at X={X}')
        for i, x in enumerate(starts):
            seed = tuple(p for p in primes if p <= 6 * x + 1)
            for r, score in enumerate(scores):
                if score[i] != direct(seed, 12 * X + 1, r):
                    raise SystemExit(f'History mismatch at X={X}, M={x}, r={r}')
                count += 1
    return count


def table_rows(X, flags, packed):
    slots, scores = depths(X, BUDGETS, flags, packed)
    left = bisect_left(slots, (3 * X + 1) // 2)
    for r, score in zip(BUDGETS, scores):
        values = sorted(score)
        counts = [bisect_left(values, k) for k in THRESHOLDS]
        yield (X, r, len(slots), *counts, min(score[:left]),
               values[(len(values) - 1) // 2], values[-1])


def main():
    lines = Path(__file__).with_name('complete4.txt').read_text(encoding='ascii').splitlines()
    total = len(BANDS) * len(BUDGETS)
    if len(lines) != 4 + total or lines[3] != 'X r starts B_1 B_10 B_100 B_1000 min_left median max':
        raise SystemExit('Unexpected table size or column headers in complete4.txt')
    flags, packed = prime_bits()
    checks = check_small(flags, packed)
    if lines[0] != f'Direct history checks {checks} (X=1..29, r=0..2)':
        raise SystemExit(f'Expected {checks} direct history checks')
    line = 4
    for X in BANDS:
        for row in table_rows(X, flags, packed):
            if tuple(map(int, lines[line].split())) != row:
                raise SystemExit(f'Line {line + 1}: computed {row}, file has {lines[line]}')
            line += 1
        print(f'X={X}: all {len(BUDGETS)} omission budgets verified', flush=True)
    print(f'OK: {checks} direct history checks and {total} table rows match complete4.txt')


if __name__ == '__main__':
    main()
