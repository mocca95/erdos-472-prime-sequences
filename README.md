# Long but finite greedy prime sequences

**Tony Montero Canete · 23 December 2026 · Partial result for Erdős problem 472**

[Read the paper (PDF)](output/pdf/ulam.pdf) · [Main source](ulam.tex) · [Sieve arguments](bounds.tex) · [Research log in Spanish](RESEARCH.md)

Given a finite increasing seed of primes, append the least prime of the form
$q_n+q_i-1$ with $1\le i<n$, stopping if none exists.
[Ulam's question](https://erdosproblemaday.com/problem/472) asks whether
any seed continues forever. This question remains open.

## What the paper proves

Choose a uniform subset of $m$ primes up to $X$ and sort it. Write $L$ for
the number of successful extensions. For every fixed $B>0$, throughout
$m\le (\log X)^B$ the proportion of seeds with $L=\infty$ tends to zero.

* If $m/\log X\to0$, almost every seed stops immediately.
* If $m/\log X\to\lambda$ with $0<\lambda<\infty$, Theorem 1 gives
  the limiting law of $L$ in terms of independent Markov chains of residues
  at the primes. This is a theorem for random seeds in the ordinary primes.
* If $m/\log X\to\infty$, for every fixed $k$ the probability of
  $k\le L<\infty$ tends to one.

The proof counts both the proposed winning primes and smaller competing
candidates using [Bienvenu's Theorem 1.3](https://arxiv.org/abs/1607.06625).
Without 3 in the seed, a current term congruent to 2 modulo 3 forces eventual
termination. Corollary 4 treats the variant allowing $i=n$. Theorems 6 and
7 give a bound for a prescribed initial history and a lower bound on the
growth of every continuing sequence. In particular any infinite sequence
would have relative density zero in the primes.

## What was computed

Two independent deterministic programs agree through one billion terms
from $(3,5)$. The last prime is **63,015,107,567**. The largest gap is
**5,856**, first following term **938,160,854**. See [checkpoints](checkpoints.txt).
These finite results do not settle infinitude.

* [scan.cpp](scan.cpp) tests candidates in order using a segmented odd sieve.
* [verify.c](verify.c) enumerates all primes in order with a wheel modulo 30,
  then looks up the required partner by value. Both programs stop with an
  error if they cannot certify a step in the retained range.
* [experiment.py](experiment.py) checks 92 finite local identities with exact
  fractions. It also samples actual seeds and, separately, a truncation of
  the limiting process. See the [sample output](experiment.txt). Simulation
  and truncation errors in these illustrations have no role in the proofs.

## Reproduction

Use Make, a C11 compiler supporting the GCC/Clang trailing-zero builtin,
a C++17 compiler and Python 3.10 with its standard library. The Makefile
adds the SDK header path on macOS. To rebuild the PDF, install pdfLaTeX,
Latin Modern, microtype, mathtools and the other standard packages listed
in the source.

| Command | Check |
| --- | --- |
| `make quick` | Compare both programs with all checkpoints through one million terms |
| `make check` | Regenerate and compare all nine checkpoints through one billion terms |
| `make experiment` | Reproduce the local checks and seeded samples with CPython 3.10 |
| `make paper` | Build the PDF when the sources change. Use `make -B paper` for a fresh build |

The sampled output may vary with the Python implementation. The exact
checks do not require any random numbers.

## Attribution and review

The arguments, note, code and internal adversarial checks were developed
using OpenAI Codex (GPT-6). This is an AI-assisted research submission
for external scrutiny. No human mathematical review or priority is claimed.
The [original book, p. 94](https://mathweb.ucsd.edu/~ronspubs/80_11_number_theory.pdf#page=90),
the [July computation](https://erdosproblemaday.com/report/472) and
[Syn's report](https://maths.syn.gl/research-brief.html) are discussed in the paper.
