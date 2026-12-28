#!/usr/bin/env python3
"""Adversarial verification of instances.json (first implementation).

Checks, per instance, from the stored data alone:
- r/q prime (trial division), bands, A reconstruction, |A|=n, m=max(A);
- hub residues u = r_a^2 (mod r_a^3), u = q_i s_i (mod q_i^2), 1<=s_i<q_i;
- q_i^2-avoidance: (-u mod q_i^2) in [ceil(m/2), q_i^2-floor(m/2)-1];
- structural inequalities floor(m/2) < min_p p^2 and < min_{p<p'} p p'
  (hence every b in I, b!=u, has sum_p v_p(b) <= 1: two distinct P-primes
  dividing b would divide b-u, as would r_a^2; q_i^2 is excluded above);
- demands d_p = v_p(prod A) by factoring each a over P, sum d_p = 2n,
  hub supply 2k+h, lower bound 1+(2n-2k-h) = exact_min_B;
- explicit cover B = {u+offset}: distinct, inside I, valuations meet demands.
Negative controls must all be rejected.
"""
import json, copy, sys

def is_prime(x):
    if x < 2: return False
    i = 2
    while i*i <= x:
        if x % i == 0: return False
        i += 1 if i == 2 else 2
    return True

def vp(x, p):
    c = 0
    while x % p == 0:
        x //= p; c += 1
    return c

def check(d):
    n, k, h, t, r, q, s = d["n"], d["k"], d["h"], d["t"], d["r"], d["q"], d["s"]
    assert len(r) == k and len(q) == h and len(t) == h
    assert all(is_prime(x) and 3000 <= x <= 3150 for x in r)
    assert all(is_prime(x) and 3450 <= x <= 3600 for x in q)
    assert all(1 <= ti <= k for ti in t)
    assert k*(k+1)//2 + sum(t) == n
    A = sorted([r[a]*r[b] for a in range(k) for b in range(a, k)] +
               [q[i]*r[a] for i in range(h) for a in range(t[i])])
    assert A == d["A"] and len(set(A)) == n
    m = max(A); assert m == d["max_A"] == d["interval_length"]
    u = int(d["hub_u"]); start = int(d["interval_start"])
    assert start == u - m//2 and u > m
    for ra in r:
        assert u % ra**3 == ra*ra
    for qi, si in zip(q, s):
        assert 1 <= si < qi and u % (qi*qi) == qi*si
        assert -(-m//2) <= (-u) % (qi*qi) <= qi*qi - m//2 - 1
    P = r + q
    assert m//2 < min(p*p for p in P)
    assert m//2 < min(P[i]*P[j] for i in range(len(P)) for j in range(i+1, len(P)))
    demand = {p: sum(vp(a, p) for a in A) for p in P}
    assert sum(demand.values()) == 2*n
    assert all(demand[ra] >= 2 for ra in r) and all(demand[qi] >= 1 for qi in q)
    hub_supply = sum(min(vp(u, p), demand[p]) for p in P)
    assert hub_supply == 2*k + h
    assert 1 + (2*n - hub_supply) == d["exact_min_B"] == 2*n - 2*k - h + 1
    offs = d["cover_offsets"]
    assert len(offs) == d["exact_min_B"] and len(set(offs)) == len(offs)
    assert all(-(m//2) <= o <= m - 1 - m//2 for o in offs) and 0 in offs
    for p in P:
        assert sum(vp(u + o, p) for o in offs) >= demand[p], (n, p)
    return True

def main():
    data = json.load(open("instances.json"))
    insts = data["instances"]
    assert [d["n"] for d in insts] == list(range(101, 131))
    for d in insts:
        check(d)
    print(f"verify.py: {len(insts)}/{len(insts)} instances PASS")
    # negative controls
    base = insts[0]
    bad = []
    d = copy.deepcopy(base); d["hub_u"] = str(int(d["hub_u"]) + 1); bad.append(d)
    d = copy.deepcopy(base); d["cover_offsets"] = d["cover_offsets"][:-1]; bad.append(d)
    d = copy.deepcopy(base); d["exact_min_B"] += 1; bad.append(d)
    d = copy.deepcopy(base); d["r"][0] += 1; bad.append(d)
    d = copy.deepcopy(base); d["A"][0] += 1; bad.append(d)
    d = copy.deepcopy(base); d["s"][0] = 1; bad.append(d)
    for i, d in enumerate(bad):
        try:
            check(d)
        except AssertionError:
            print(f"negative control {i}: rejected OK")
        else:
            print(f"negative control {i}: NOT rejected"); sys.exit(1)
    print("verify.py: ALL PASS")

if __name__ == "__main__":
    main()
