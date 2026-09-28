from __future__ import annotations
from math import log, pi

for m in range(1,101):
    eps=1.0-1.0/m
    d=log(m)
    zero=(m==1)
    assert (abs(eps)<1e-15)==zero
    assert (abs(d)<1e-15)==zero

m=2
assert 1.0/m==0.5
assert 1.0-1.0/m==0.5
assert log(m)==log(2.0)
kappa=log(2.0)/(24.0*pi)
assert abs(kappa-0.009193150006360484)<1e-16
print({"status":"PASS","binary_survival":0.5,"binary_defect":0.5,"ln2":log(2.0),"kappa":kappa})
