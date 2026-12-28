#!/usr/bin/env python3
"""Second implementation: full window scan (numpy) + big-integer divisibility.

For each instance, scan every offset in I and record, for each p in P,
whether p | u+offset and whether p^2 | u+offset.  Assert the only offset
with total capped valuation > 1 is the hub (offset 0, valuation 2 on each
r_a and 1 on each q_i), and every other offset has total <= 1.  Then the
exact minimum is min(2n [hub avoided], 1 + 2n-(2k+h) [hub used]) provided
enough singleton multiples of each p exist for the cover; the stored cover
is additionally checked by exact big-integer product divisibility.
"""
import json
import numpy as np
from math import prod

def main():
    insts = json.load(open("instances.json"))["instances"]
    for d in insts:
        n, k, h, r, q = d["n"], d["k"], d["h"], d["r"], d["q"]
        P = r + q; m = d["max_A"]; u = int(d["hub_u"]); half = m//2
        bits1 = np.zeros(m, dtype=np.uint32)   # p divides u+offset
        bits2 = np.zeros(m, dtype=np.uint32)   # p^2 divides u+offset
        for j, p in enumerate(P):
            bits1[half % p::p] |= np.uint32(1 << j)          # offset = 0 mod p
            res = (-u) % (p*p)                               # offset = res mod p^2
            first = (res + half) % (p*p)
            bits2[first::p*p] |= np.uint32(1 << j)
        if hasattr(np, "bitwise_count"):
            tot = np.bitwise_count(bits1).astype(np.int32) + np.bitwise_count(bits2)
        else:
            tot = np.zeros(m, dtype=np.int32)
            for j in range(len(P)):
                tot += ((bits1 >> np.uint32(j)) & 1).astype(np.int32)
                tot += ((bits2 >> np.uint32(j)) & 1).astype(np.int32)
        hub_idx = half
        assert tot[hub_idx] == 2*k + h, (n, tot[hub_idx])
        mask = np.ones(m, dtype=bool); mask[hub_idx] = False
        assert tot[mask].max() <= 1, (n, tot[mask].max())
        # singleton multiples available per prime (excluding hub)
        demand = {}
        for p in P:
            demand[p] = sum((a % p == 0) + (a % (p*p) == 0) for a in d["A"])
        assert sum(demand.values()) == 2*n
        for j, p in enumerate(P):
            singles = int((((bits1 >> np.uint32(j)) & 1) == 1).sum()) - 1
            need = demand[p] - (2 if p in r else 1)
            assert singles >= need, (n, p, singles, need)
        exact = min(2*n, 1 + 2*n - (2*k + h))
        assert exact == d["exact_min_B"]
        B = [u + o for o in d["cover_offsets"]]
        assert len(B) == exact and prod(B) % prod(d["A"]) == 0
        print(n, "scan+divisibility PASS exact", exact)
    print(f"verify2.py: {len(insts)}/{len(insts)} PASS")

if __name__ == "__main__":
    main()
