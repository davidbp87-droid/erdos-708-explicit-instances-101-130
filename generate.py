#!/usr/bin/env python3
"""Generate explicit split-band single-hub instances for Erdos #708, n=101..130.

Construction (Theorem 1 / Corollary 2 of iis:2612.00762, erdos-sweep with
S. Keerthan): primes r_1..r_k in [3000,3150], q_1..q_h in [3450,3600],
A = {r_a r_b : a<=b} u {q_i r_a : a<=t_i}, hub u with v_{r_a}(u)=2,
v_{q_i}(u)=1 and no q_i^2 multiple in I=[u-floor(m/2), u-floor(m/2)+m-1],
m=max(A).  Exact minimum |B| = 2n-2k-h+1 (see README proof).
"""
import json, csv, math

def primes(a, b):
    s = [True]*(b+1)
    for i in range(2, int(b**0.5)+1):
        if s[i]:
            for j in range(i*i, b+1, i):
                s[j] = False
    return [i for i in range(a, b+1) if s[i]]

R = primes(3000, 3150)   # [X, 1.05 X], X=3000
Q = primes(3450, 3600)   # [1.15 X, 1.20 X]

def crt(pairs):
    x, M = 0, 1
    for r, mod in pairs:
        inv = pow(M, -1, mod)
        x += M * (((r - x) * inv) % mod)
        M *= mod
        x %= M
    return x, M

def instance(n):
    best = None
    for k in range(2, 30):
        base = k*(k+1)//2
        if base > n:
            break
        rem = n - base
        h = 0 if rem == 0 else -(-rem//k)
        if best is None or 2*k + h < best[0]:
            best = (2*k + h, k, h, rem)
    _, k, h, rem = best
    t, left = [], rem
    for i in range(h):
        ti = min(k, left - (h - i - 1))
        t.append(ti); left -= ti
    r, q = R[:k], Q[:h]
    A = sorted([r[a]*r[b] for a in range(k) for b in range(a, k)] +
               [q[i]*r[a] for i in range(h) for a in range(t[i])])
    assert len(A) == n and len(set(A)) == n
    m = max(A)
    pairs = [(ra*ra, ra**3) for ra in r]
    s_list = []
    for qi in q:
        lo, hi = -(-m//2), qi*qi - m//2 - 1
        cand = [s for s in range(1, qi) if lo <= qi*(qi-s) <= hi]
        assert cand, (n, qi, m)
        s = min(cand, key=lambda s: abs(2*s - qi))
        s_list.append(s)
        pairs.append((qi*s, qi*qi))
    u, modulus = crt(pairs)
    if u == 0:
        u += modulus
    s_a = [sum(1 for ti in t if ti >= a+1) for a in range(k)]
    offsets = [0]
    for a in range(k):
        offsets += [j*r[a] for j in range(1, k - 1 + s_a[a] + 1)]
    for i in range(h):
        offsets += [j*q[i] for j in range(1, t[i])]
    bound = 2*n - 2*k - h + 1
    assert len(offsets) == bound and len(set(offsets)) == bound
    return {
        "n": n, "k": k, "h": h, "t": t, "r": r, "q": q, "s": s_list,
        "A": A, "max_A": m, "hub_u": str(u),
        "interval_start": str(u - m//2), "interval_length": m,
        "cover_offsets": sorted(offsets), "exact_min_B": bound,
    }

def main():
    insts = [instance(n) for n in range(101, 131)]
    with open("instances.json", "w") as f:
        json.dump({"problem": "Erdos #708 ($100), Erdos-Suranyi g(n)",
                   "claim": "explicit (A,I) with exact min |B| for n=101..130",
                   "instances": insts}, f, indent=1)
    with open("table.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["n", "k", "h", "t", "max_A", "exact_min_B", "g_lower_bound"])
        for d in insts:
            w.writerow([d["n"], d["k"], d["h"], " ".join(map(str, d["t"])),
                        d["max_A"], d["exact_min_B"], d["exact_min_B"]])
    for d in insts:
        print(d["n"], d["k"], d["h"], d["t"], d["max_A"], d["exact_min_B"])

if __name__ == "__main__":
    main()
