# Long but finite greedy prime sequences

**Tony Montero Canete · 23 December 2026 · Partial result for Erdős problem 472**

[First paper (PDF)](output/pdf/ulam.pdf) · [First paper source](ulam.tex) · [Sieve arguments](bounds.tex) · [Research log in Spanish](RESEARCH.md)

Given a finite increasing seed of primes, append the least prime of the form
$q_n+q_i-1$ with $1\le i<n$, stopping if none exists.
[Ulam's question](https://erdosproblemaday.com/problem/472) asks whether
any seed continues forever. This question remains open.

## Fifth paper · Prescribed lifetimes and rare interventions

[Fifth paper (PDF)](output/pdf/fifth.pdf) · [LaTeX source](fifth.tex) · [Research log](RESEARCH.md)

For almost every large prime $p$, each prescribed finite lifetime
in a fixed range occurs with $p$ in either position of a two-prime
seed. The other prime may depend on the lifetime and position.
[Theorems 1 and 2](chain5.tex) count true greedy trajectories,
including the final failure. [Theorem 20](terminal5.tex) fixes the
terminal prime and shows how many histories can reach the same
failure. See the [terminal-prime experiment](terminal5.py) and
[reference output](terminal5.txt).

[Theorem 7 and Corollary 8](repair5.tex) keep a single history
forever if one may use a missing smaller prime once at a failure.
The number of strict steps between these interventions can tend
to infinity. Any genuine trajectory with appended terms in $B$
distinct constructed blocks must contain at least $B-1$ terms
outside the constructed list. This prevents extracting an
infinite trajectory by deletions and finitely many additions.

* [Recurrent instructions](negative5.tex) impose prime patterns and
  divisibility constraints on certain hypothetical infinite paths.
* [Theorem 12](access5.tex) gives a **conditional** affirmative answer
  with positive-slope translates at polynomial heights. The required
  estimates are unproved. It uses lemmas from the fourth paper.
* [Five](rough5.tex), [three](tres5.tex) and [two](chen5.tex) prime
  factors at the destination give **modified** survival estimates.
  The two-factor result guarantees $\lfloor M^{0.004}\rfloor$ steps
  for every sufficiently large complete seed through $6M+1$ in
  the progression $1\bmod6$.
* [Pair enumeration](chain5.py) and [output](chain5.txt).
  [Intervention search and verification](repair5.py) and
  [output](repair5.txt). Run `make check-fifth` with Python 3.10+
  and `make fifth` with pdfLaTeX.

## Fourth paper · Complete seeds and simultaneous translates

[Fourth paper (PDF)](output/pdf/fourth.pdf) · [LaTeX source](fourth.tex) · [Research log](RESEARCH.md)

For almost every large prime $P$, the seed of all primes through $P$
makes at least $\lfloor(\log\log P)/43\rfloor$ further steps. This
**unconditional** estimate allows many earlier partners to be omitted,
even with different choices at each step. The initial list grows
with $P$. Theorem 7 gives a **conditional** answer for a single
finite seed under a uniform prime tuple estimate for ordinary
translates of the same sign. The hypothesis is unproved.

* [Complete seeds](complete4.tex) and [comparison sets](barrier4.tex).
  The same horizon bounds can hold in a subset of the primes
  in which every seed terminates.
* [Progressions from one extra form](ap4.tex) and [the conditional proof](positive4.tex).
  The hypothesis requires neither prescribed residue classes nor
  reflected forms.
* [Growth bounds and projection to one residue class](negative4.tex).
* [Restrictions on partners](veto4.tex) and [a simultaneous upper bound
  for every prefix](row4.tex). With all primality tests unchanged,
  forbidding some partners at just one row each can force every
  seed to stop. This is a modified rule.
* [Finite checks](complete4.cpp), [independent verification](verify_complete4.py)
  and [reference output](complete4.txt). Run `make check-fourth` to reproduce them and `make fourth` to build the paper.

## Third paper · Conditional survival and exact finite lifetimes

[Third paper (PDF)](output/pdf/third.pdf) · [LaTeX source](third.tex) · [Research log](RESEARCH.md)

Theorems 1 and 5 give two **conditional** affirmative answers. Each would
make every sufficiently long complete seed in the progression $1\bmod 6$
continue forever. They assume different uniform estimates for prime
tuples. Neither estimate has been proved. Theorem 8 rules out extending
the second estimate to long tuples with unrestricted polynomial shifts.
It leaves the usual conjecture for each fixed tuple untouched.

* [Small windows and residue restrictions](tuples.tex), [polynomial
  translations](polynomial.tex) and [the obstruction](obstruction.tex).
* [Exact lifetimes](dynamic.tex). For each fixed $a>0$ and all large
  $m$, one list of $m-1$ primes realizes all lifetimes up to $m^a$
  by varying only the last seed prime. The seed can start with an
  arbitrary fixed prefix.
* [Partner indices on long blocks](rigidity.tex) and [exceptional
  terminal rows for dense lists](dense.tex).
* [Reproducible finite examples](lifetimes.py) and [reference
  output](lifetimes.txt). Use `make check-third` with Python 3.9 or later
  for the integer checks and `make third` for the paper.

## Second paper · Fixed histories and criteria for infinite survival

[Second paper (PDF)](output/pdf/continuation.pdf) · [LaTeX source](continuation.tex) · [Research log](RESEARCH.md)

The second paper gives a uniform obstruction to arguments based on counts
of prime pairs. One can delete $o(X/(\log X)^2)$ primes up to $X$ and
make every finite seed terminate. The pair count with smaller member
up to $X$ changes by $o(X/(\log X)^2)$ uniformly for **every** difference
$1\le h\le X$. This result concerns a modified set. The existence question
for the full set of primes remains open.

* [Exact lifetimes](clusters.tex) from a common history, [certified
  shifts](certificates.tex) and [recurrence restrictions](recurrence.tex).
* [A conditional criterion](anchors.tex) and [a second random
  model](wheel.tex). These models assume independence.
* [The bound for individual histories](scarcity.tex) and [the comparison
  constructions](comparison.tex).
* [C++ certificates](certificates.cpp) and [independent C checker](covercheck.c)
  for Proposition 4. [Finite diagnostics](measure.cpp) and
  [exhaustive small examples](smallcheck.py) test the other constructions.

Use `make check-local` for the four comparisons with stored output and
`make continuation` for the second paper. The numerical diagnostics
use natural logarithms in the platform's long double arithmetic.
The finite assertion in Proposition 4 uses integer operations.

## What the first paper proves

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
