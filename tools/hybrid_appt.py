"""Hybrid exact APPT classification for rational spectra (Python 3.9+)."""
import argparse
import json
from fractions import Fraction as F
from itertools import combinations
from root_free_appt import screen

def validate(m,n,values):
    if type(m) is not int or type(n) is not int or min(m,n)<2:
        raise ValueError("Dimensions must be integers >=2")
    if any(type(v) not in (str,int,F) for v in values):
        raise ValueError("Use exact rational strings or integers")
    x=list(map(F,values))
    if len(x)!=m*n or sum(x)!=1 or any(v<0 for v in x) or x!=sorted(x,reverse=True):
        raise ValueError("Require descending nonnegative normalized spectrum")
    return x

def matrices(d,x):
    if d==2:
        return [[[2*x[-1],x[-2]-x[0]],[x[-2]-x[0],2*x[-3]]]]
    if d==3:
        a,b,c=x[:3]
        f,g,h,i,j,k=x[-6:]
        return [[[2*k,j-a,h-b],[j-a,2*i,g-c],[h-b,g-c,2*f]],
                [[2*k,j-a,i-b],[j-a,2*h,g-c],[i-b,g-c,2*f]]]
    raise ValueError("Complete criterion implemented only for smaller dimension 2 or 3")

def det(a):
    if len(a)==1: return a[0][0]
    return sum((-1)**j*v*det([row[:j]+row[j+1:] for row in a[1:]]) for j,v in enumerate(a[0]))

def minors(a):
    return [(idx,det([[a[i][j] for j in idx] for i in idx]))
            for k in range(1,len(a)+1) for idx in combinations(range(len(a)),k)]

def classify(m,n,values):
    x=validate(m,n,values)
    d=min(m,n)
    graph=screen(m,n,x)
    if d>3:
        return {"decision":graph["decision"],"method":"one-sided graph screen","violations":graph["violations"]}
    checks=[]
    for a in matrices(d,x):
        checks.append([{"indices":list(idx),"determinant":str(v)} for idx,v in minors(a)])
    ok=all(F(v["determinant"])>=0 for row in checks for v in row)
    if ok and graph["decision"]=="NON_APPT": raise ArithmeticError("Inconsistent valid criteria")
    return {"decision":"APPT" if ok else "NON_APPT","method":"Hildebrand exact LMI","principal_minors":checks,"graph":graph}

def noise_threshold(m,n,values,bits=24):
    x=validate(m,n,values)
    if min(m,n)>3: raise ValueError("Exact threshold requires smaller dimension <=3")
    if type(bits) is not int or not 1<=bits<=256: raise ValueError("bits must be 1..256")
    D=m*n
    mats=matrices(min(m,n),x)
    def passes(t):
        return all(v>=0 for a in mats for _,v in minors([[(1-t)*val+(2*t/D if i==j else 0) for j,val in enumerate(row)] for i,row in enumerate(a)]))
    if passes(F(0)): return {"lower":"0","upper":"0","lower_status":"APPT","upper_status":"APPT"}
    lo,hi=F(0),F(1)
    for _ in range(bits):
        mid=(lo+hi)/2
        if passes(mid): hi=mid
        else: lo=mid
    assert not passes(lo) and passes(hi)
    return {"lower":str(lo),"upper":str(hi),"lower_status":"NON_APPT","upper_status":"APPT"}

def self_test():
    def norm(x): return [F(v,sum(x)) for v in x]
    for m,n in [(2,2),(2,7),(3,3),(3,7),(4,4)]:
        assert classify(m,n,[F(1,m*n)]*(m*n))["decision"]==("APPT" if m<4 else "INCONCLUSIVE")
        assert classify(m,n,[1]+[0]*(m*n-1))["decision"]=="NON_APPT"
    # Independent examples requiring both inequalities.
    for v,want in [([195,190,173,164,161,154,127,116,16],[True,False]),
                   ([100,93,91,86,74,65,59,31,24],[False,True])]:
        assert [all(z>=0 for _,z in minors(a)) for a in matrices(3,norm(v))]==want
    x=norm([124,122,120,104,97,68,54,42,42])
    assert screen(3,3,x)["decision"]=="INCONCLUSIVE"
    assert classify(3,3,x)["decision"]=="NON_APPT"
    assert noise_threshold(3,3,x)=={"lower":"182173/16777216","upper":"91087/8388608","lower_status":"NON_APPT","upper_status":"APPT"}
    assert noise_threshold(2,2,[F(1,4)]*4)["upper"]=="0"
    for bad in ([.25]*4,[F(1,3)]*4,[0,0,0,1]):
        try: classify(2,2,bad)
        except ValueError: pass
        else: raise AssertionError("Invalid spectrum accepted")
    # Independent closed-form determinant checks with reproducible inputs.
    from random import Random
    r=Random(20261206)
    count=0
    def check(a,b,c,d,e,f):
        return min(a,d,f,a*d-b*b,a*f-c*c,d*f-e*e,
                   a*d*f+2*b*c*e-a*e*e-d*c*c-f*b*b)>=0
    for d in (2,3):
        for m in (d,d+1,d+4):
            for _ in range(800):
                a=sorted([r.randrange(201) for i in range(d*m)],reverse=True)
                if d==2:
                    want=4*a[-1]*a[-3]>=(a[0]-a[-2])**2
                else:
                    A,B,C=a[:3]
                    D,E,F0,G,H,I=a[-6:]
                    want=check(2*I,H-A,F0-B,2*G,E-C,2*D) and check(2*I,H-A,G-B,2*F0,E-C,2*D)
                assert (classify(d,m,norm(a))["decision"]=="APPT")==want
                count+=1
    print(f"PASS: {count} independent integer-formula comparisons; exact boundaries and regression controls")

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("spectrum",nargs="?",help="JSON file with m, n, eigenvalues")
    p.add_argument("--noise-bits",type=int,help="Also compute certified global white-noise bracket")
    p.add_argument("--self-test",action="store_true")
    a=p.parse_args()
    if a.self_test: self_test(); return
    if not a.spectrum: p.error("provide spectrum or --self-test")
    with open(a.spectrum,encoding="utf-8") as f: d=json.load(f)
    out=classify(d["m"],d["n"],d["eigenvalues"])
    if a.noise_bits is not None: out["global_noise"]=noise_threshold(d["m"],d["n"],d["eigenvalues"],a.noise_bits)
    print(json.dumps(out,indent=2))

if __name__=="__main__": main()
