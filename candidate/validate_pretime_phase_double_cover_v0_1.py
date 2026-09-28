from __future__ import annotations

def H(x,L):
    r,s=x
    return (r,1) if s==0 else ((r+1)%L,0)

def S(x,L):
    r,s=x
    return ((r+1)%L,s)

def order(f,x,L):
    y=x
    for k in range(1,2*L+2):
        y=f(y,L)
        if y==x:
            return k
    raise AssertionError("orbit did not close")

for L in range(1,101):
    for r in range(L):
        for s in (0,1):
            x=(r,s)
            assert H(H(x,L),L)==S(x,L)
            assert order(S,x,L)==L
            assert order(H,x,L)==2*L

print({"status":"PASS","L_checked":"1..100","identity":"H^2=S","orders":"S:L,H:2L"})
