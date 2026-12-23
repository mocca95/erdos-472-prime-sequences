"""Finite terminal-prime experiment. Run with Python 3.10+."""
from math import isqrt
from statistics import median_low


def sieve(limit):
    flag = bytearray([1]) * (limit + 1)
    flag[:2] = bytes(2)
    for d in range(2, isqrt(limit)+1):
        if flag[d]:
            flag[d*d::d] = bytes((limit-d*d)//d+1)
    return flag


def by_forms(s, k, prefix, flag):
    """Count distinct predecessors using the prescribed affine forms."""
    if any(flag[s+h-1] for h in prefix):
        return 0
    count = 0
    for q in range((4*s+4*k+2)//(4*k+3), 4*s//(4*k+1)+1):
        if not flag[q]:
            continue
        p = s - k*(q-1)
        if p <= prefix[-1] or p >= q or not flag[p]:
            continue
        if flag[s+p-1] or flag[s+q-1]:
            continue
        if any(flag[q+h-1] for h in prefix):
            continue
        for i in range(1, k):
            x = p+i*(q-1)
            if (not flag[x] or flag[x+p-1] or flag[s+x-1]
                    or any(flag[x+h-1] for h in prefix)):
                break
        else:
            count += 1
    return count


def direct(s, k, prefix):
    """Literal simulation over the whole q box and every prefix subset."""
    def prime(n):
        return n > 1 and all(n % d for d in range(2, isqrt(n)+1))

    predecessors = set()
    for q in range(2, s):
        if not (q*(4*k+3) >= 4*s >= q*(4*k+1)):
            continue
        p = s - k*(q-1)
        if not prefix[-1] < p < q or not (prime(p) and prime(q)):
            continue
        outputs = [p+i*(q-1) for i in range(1, k+1)]
        for mask in range(1 << len(prefix)):
            hist = [h for j, h in enumerate(prefix) if mask >> j & 1] + [p, q]
            start = len(hist)
            for _ in range(k+1):
                dest = min((hist[-1]+h-1 for h in hist[:-1]
                            if prime(hist[-1]+h-1)), default=None)
                if dest is None:
                    break
                hist.append(dest)
            if hist[start:] != outputs:
                break
        else:
            predecessors.add(hist[-2])
    return len(predecessors)


if __name__ == "__main__":
    prefix = [2, 3, 5]
    print("All subsets of [2,3,5], terminal prime s in [X,2X]")
    print("X primes eligible_s k=1 k=2 k=3 all_three median_counts_on_eligible_s")
    for x in (500, 5000, 50000):
        flag = sieve(4*x)
        primes = [s for s in range(x, 2*x+1) if flag[s]]
        eligible = [s for s in primes if not any(flag[s+h-1] for h in prefix)]
        table = []
        for s in primes:
            row = [by_forms(s, k, prefix, flag) for k in range(1, 4)]
            if x == 500:
                assert row == [direct(s, k, prefix) for k in range(1, 4)]
            if s in eligible:
                table.append(row)
            else:
                assert not any(row)
        counts = [sum(n > 0 for n in col) for col in zip(*table)]
        print(x, len(primes), len(table), *counts, sum(map(all, table)),
              *map(median_low, zip(*table)))
    print("Direct simulation of every prefix subset at X=500 passed")
