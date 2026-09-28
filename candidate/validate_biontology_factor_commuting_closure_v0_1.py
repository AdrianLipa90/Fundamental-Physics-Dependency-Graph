from __future__ import annotations
from itertools import product
from math import gcd

def minimal_period(seq):
    n=len(seq)
    if n==0:
        return 1
    for p in range(1,n+1):
        if n%p==0 and all(seq[i]==seq[i%p] for i in range(n)):
            return p
    return n

def lcm(a,b):
    return a*b//gcd(a,b)

cases=0
for L in range(1,11):
    for seq in product(range(2), repeat=L):
        pw=minimal_period(seq)
        assert L%pw==0
        for q0,q1 in product(range(2), repeat=2):
            beh=tuple((q0,q1)[x] for x in seq)
            pb=minimal_period(beh)
            assert pw%pb==0
            cases+=1

for mods in ((2,3,5),(2,4,6),(3,5,7,11),(1,),()):
    L=1
    for q in mods:
        L=lcm(L,q)
    sig=tuple(tuple(r%q for q in mods) for r in range(L))
    assert minimal_period(sig)==L

print({"status":"PASS","factor_cases":cases,"canonical_235_phase_period":30})
