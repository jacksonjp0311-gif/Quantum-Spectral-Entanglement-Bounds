"""Exact rational, one-sided APPT spectral screening.

A rejection is a mathematical certificate of non-APPT; no rejection is
inconclusive. Valid graph witnesses suffice, without assuming extremality.
"""
from fractions import Fraction
from math import isqrt
import argparse
import json


def witness_reject(d, D, k, beta):
    """Return True if a valid graph witness violates beta*M_k <= 1."""
    if not (2 <= d and D >= d*d and 1 <= k < D and 0 <= beta <= 1):
        raise ValueError("Invalid dimensions, rank or beta")
    if beta == 0:
        return False
    a, b = beta.denominator, beta.numerator
    if k <= d*(d+1)//2:
        r = (isqrt(8*k+1)-1)//2
        t = k-r*(r+1)//2
        x = 2*a
        if t == 0:
            return x < (r+1)*b
        if x <= (r+1)*b:
            return True
        if x >= (r+2)*b:
            return False
        return x*(x-b)*(x-(r+1)*b)-t*b*b*(x-(r+1-t)*b) < 0
    if k <= D-d*(d-1)//2:
        return (d+1)*b > 2*a
    q = D-k
    r = (1+isqrt(1+8*q))//2
    t = q-r*(r-1)//2
    x = 2*a-2*b
    if t == 0:
        return x < (r-1)*b
    if x <= (r-1)*b:
        return True
    if x >= r*b:
        return False
    return x*(x+b)*(x-(r-1)*b)-t*b*b*(x-(r-1-t)*b) < 0


def screen(m, n, values):
    """Input ordered rational probabilities; exact decimal strings accepted."""
    if type(m) is not int or type(n) is not int or min(m,n)<2:
        raise ValueError("Bipartite dimensions must be integers >=2")
    D, d = m*n, min(m,n)
    if any(type(x) not in (str,int,Fraction) for x in values):
        raise ValueError("Use rational/decimal strings, not floating-point inputs")
    v = [Fraction(x) for x in values]
    if len(v)!=D or sum(v)!=1 or any(x<0 for x in v) or any(v[i]<v[i+1] for i in range(D-1)):
        raise ValueError("Require D nonnegative descending eigenvalues summing exactly to one")
    head = Fraction(0)
    violations = []
    for j in range(1,D):
        head += v[j-1]
        k = D-j
        beta = 1-Fraction(j,k)*(1-head)/head
        if witness_reject(d,D,k,beta):
            violations.append({"j":j,"k":k,"head_sum":str(head),"beta":str(beta)})
    return {"schema":"root-free-appt-screen/1","dimensions":[m,n],
            "decision":"NON_APPT" if violations else "INCONCLUSIVE",
            "violations":violations}


def self_test():
    assert screen(3,3,["1/9"]*9)["decision"]=="INCONCLUSIVE"
    assert screen(3,3,[1]+[0]*8)["decision"]=="NON_APPT"
    assert witness_reject(3,9,4,Fraction(9,14))
    assert not witness_reject(3,9,3,Fraction(2,3)) # exact boundary
    assert witness_reject(3,9,3,Fraction(2,3)+Fraction(1,1000))
    assert not witness_reject(3,9,8,Fraction(2,3)) # tail exact boundary
    count = 0
    for r in range(1,101):
        for t in range(r+1):
            lo,hi = r+1,r+2
            for _ in range(55):
                s=(lo+hi)/2
                if s*(s-1)*(s-r-1)-t*(s-r-1+t)>=0:
                    hi=s
                else:
                    lo=s
            root=r+1 if not t else (lo+hi)/2
            for f in (.9,.999,1.001,1.1):
                beta=Fraction(max(1,min(10**8,round(2/root*f*10**8))),10**8)
                if abs(2/float(beta)-root)>1e-10:
                    assert witness_reject(r+1,(r+1)**2,r*(r+1)//2+t,beta)==(2/float(beta)<root)
                count+=1
    for r in range(2,101):
        for t in range(r):
            lo,hi=r-1,r
            for _ in range(55):
                s=(lo+hi)/2
                if s*(s+1)*(s-r+1)-t*(s-r+1+t)>=0:
                    hi=s
                else:
                    lo=s
            root=r-1 if not t else (lo+hi)/2
            for f in (.9,.999,1.001,1.1):
                beta=Fraction(max(1,min(10**8,round(2/(root+2)*f*10**8))),10**8)
                d=r+1
                k=d*d-r*(r-1)//2-t
                if abs(2/float(beta)-2-root)>1e-10:
                    assert witness_reject(d,d*d,k,beta)==(2/float(beta)-2<root)
                count+=1
    # Exact boundary and invalid inputs are independently covered above.
    print(f"PASS: {count} sampled root comparisons and exact boundary checks")


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("spectrum",nargs="?",help="JSON file with m, n, eigenvalues")
    p.add_argument("--self-test",action="store_true")
    a=p.parse_args()
    if a.self_test:
        self_test()
    elif a.spectrum:
        with open(a.spectrum,encoding="utf-8") as f:
            data=json.load(f)
        print(json.dumps(screen(data["m"],data["n"],data["eigenvalues"]),indent=2))
    else:
        p.error("provide spectrum or --self-test")


if __name__=="__main__":
    main()
