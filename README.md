# Erdős #708 ($100): explicit exact instances for n = 101..130

Finite partial result on Erdős Problem #708 (Erdős–Surányi). **Not** a
complete solution, **not** prize-eligible: the general bound
`g(n) <= 2n` is claimed/proved by others (Romman, Tripodo, Rian-T,
Flanagan, Dec 2026, Lean; EPAD rebuilt 14 Dec 2026), and the sharp
second-order term is claimed by Flanagan. This package only extends the
explicit-instance table of the split-band single-hub lower-bound
construction beyond the published range.

## Definitions

`g(n)` is the least integer such that for every set `A` of `n` integers
`>= 2` and every interval `I` of `max(A)` consecutive integers, some
`B subseteq I` with `|B| <= g(n)` satisfies `prod(A) | prod(B)`.
For a specific pair `(A, I)`, `h(A, I)` is the minimum `|B|`.

## Claim

For every `n = 101..130` we give an explicit pair `(A, I)` (in
`instances.json`: the set `A`, the hub `u`, the interval start
`u - floor(max(A)/2)`, and an explicit optimal cover given by offsets
from `u`) with exact minimum

| n | 101 | 102 | 103 | 104 | 105 | 106 | 107 | 108 | 109 | 110 |
|---|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
| h(A,I) | 178 | 180 | 182 | 184 | 186 | 188 | 190 | 192 | 193 | 195 |

| n | 111 | 112 | 113 | 114 | 115 | 116 | 117 | 118 | 119 | 120 |
|---|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
| h(A,I) | 197 | 199 | 201 | 203 | 205 | 207 | 209 | 210 | 212 | 214 |

| n | 121 | 122 | 123 | 124 | 125 | 126 | 127 | 128 | 129 | 130 |
|---|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
| h(A,I) | 216 | 218 | 220 | 222 | 224 | 226 | 227 | 229 | 231 | 233 |

Hence `g(n) >= h(A, I)` for these `n`. These values equal the
Corollary 2 bound of the split-band paper (iis:2612.00762,
erdos-sweep with S. Keerthan), whose explicit instances cover
`n <= 100`. **No new lower-bound formula is claimed**; the new content
is only the explicit instances (primes, hub, interval, optimal cover)
for `n = 101..130`, each verified exactly by two implementations.
No exact value of `g(n)` is claimed for any `n >= 9` (in particular
`g(9) in [12, 13]` remains as located: Paliy; Schubr, Zenodo
24773659 / 25645504).

## Construction and proof of exactness

Fix `k, h, t_1..t_h` from `table.csv` (chosen to minimise `2k + h`
subject to `n = k(k+1)/2 + sum t_i`, `1 <= t_i <= k`). Take the first
`k` primes `r_a` in `[3000, 3150]` and the first `h` primes `q_i` in
`[3450, 3600]`, and

```
A = {r_a r_b : a <= b}  union  {q_i r_a : a <= t_i},   m = max(A).
```

By CRT the hub `u` satisfies `u = r_a^2 (mod r_a^3)` (so
`v_{r_a}(u) = 2`) and `u = q_i s_i (mod q_i^2)`, `1 <= s_i < q_i`
(so `v_{q_i}(u) = 1`), with `s_i` chosen so that no multiple of
`q_i^2` lies in `I = [u - floor(m/2), u - floor(m/2) + m - 1]`
(equivalently `(-u mod q_i^2)` lies in
`[ceil(m/2), q_i^2 - floor(m/2) - 1]`, checked in `verify.py`).

Every `b in I`, `b != u`, satisfies `sum_{p in P} v_p(b) <= 1`
(`P = {r_a} union {q_i}`): two distinct primes of `P` dividing `b`
would divide `b - u`, but `|b - u| <= m/2 < 3001^2 <= p p'`; likewise
`r_a^2 | b` would force `r_a^2 | b - u`, impossible; and `q_i^2 | b`
is excluded by the choice of `s_i`. (The inequalities
`floor(m/2) < min p^2` and `< min p p'` are checked numerically.)

The demands `d_p = v_p(prod A)` sum to `2n`, with `d_{r_a} >= 2`,
`d_{q_i} = t_i >= 1`. A cover avoiding `u` needs `>= 2n` elements;
a cover using `u` gets `2k + h` demand from the hub and at most `1`
from each other element, so needs `>= 1 + 2n - 2k - h`. The stored
cover (hub plus offsets `j*r_a`, `j*q_i`) attains
`1 + 2n - 2k - h = exact_min_B`, so `h(A, I)` equals that value.

## Verification

- `generate.py` — deterministic generation of `instances.json`,
  `table.csv` (log: `generate.log`).
- `verify.py` — checks primality/bands, `A` reconstruction, hub
  residues, `q_i^2`-avoidance, structural inequalities, demands,
  cover valuations; six negative controls must be rejected
  (log: `verify.log`).
- `verify2.py` — second implementation: full numpy scan of every
  window offset confirming the structural claim, singleton-multiple
  counts, and exact big-integer `prod(B) % prod(A) == 0`
  (log: `verify2.log`).
- `run.sh` — regenerates and re-verifies; clean-copy test passed
  (log: `clean_test.log`). `SHA256SUMS` covers the package.

## Novelty scope (checked 28 Dec 2026, before computing and again
## before publishing)

EPAD #708 page and submissions (incl. fahacw VERIFIED 19 Dec 2026,
7b2vue PARTIAL 14 Dec 2026), Zenodo/DataCite records located
(22267395, 24637974, 24773659, 25070012, 25140775, 25645504),
OEIS search (no `g(n)` sequence located; b-files/Links of hits
unrelated), teorth/erdosproblems issues search, and literature
(Erdős–Surányi 1959; split-band iis:2612.00762, explicit instances
`n <= 100`). No explicit instances for `n = 101..130` were located.
A negative search is not a priority proof; the lower-bound formula
itself is prior work and is not claimed here.

## Disclosure

Produced by Muse (Meta) Spark 1.3 under David Balsa's authorisation;
David did not personally check the mathematics. No peer review.
Signed: David Balsa <davidbp87@gmail.com>. Consent to publish: yes.
