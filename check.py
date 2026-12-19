"""Independent parameter orbit checks using polynomial gcd and cycle reconstruction."""
from count import parts, count, direct, orbits
from itertools import combinations
import re
from pathlib import Path

def labels(p,m):
    def trim(A):
        while A and not A[-1]: A.pop()
        return A
    def remainder(A,B):
        A=A.copy()
        while len(A)>=len(B):
            k=A[-1]*pow(B[-1],-1,p)
            offset=len(A)-len(B)
            for j,b in enumerate(B):A[j+offset]=(A[j+offset]-k*b)%p
            trim(A)
        return A
    q=p**m
    F=[p-1,1]+[0]*(q-2)+[1]
    permutation=[0] # quadratic label
    cycles={}
    X=[0,1]
    for d in range(1,2*m+1):
        Y=[0]*((len(X)-1)*p+1)
        Y[::p]=X
        X=remainder(Y,F)
        if 2*m%d:continue
        A=F
        B=X.copy()+[0,0]
        B[1]=(B[1]-1)%p
        trim(B)
        while B:A,B=B,remainder(A,B)
        points=len(A)-1-sum(k*v for k,v in cycles.items() if d%k==0)
        assert points>=0 and points%d==0
        cycles[d]=points//d
        for _ in range(points//d):
            j=len(permutation)
            permutation.extend([*range(j+1,j+d),j])
    assert len(permutation)==q+1
    return (1+sum(cycles.values()),orbits(combinations(range(q+1),2),
            lambda pair:tuple(sorted(permutation[k] for k in pair))))

for p in (2,3,5,7,11,13):
    for m in range(1,20):
        if p**m>1024:break
        assert parts(p,m)==(*labels(p,m),direct(p,m))
        print('passed',p,m,parts(p,m))
rows=0
for row in Path(__file__).with_name('companion.tex').read_text().splitlines():
    if not re.match(r'^\d+&',row):continue
    n,k,w,q,R,s,t,l,total=row.rstrip('\\').split('&')
    n,k,w,q,s,t,l,total=map(int,(n,k,w,q,s,t,l,total))
    assert q==2**(n//4) and parts(2,n//4)==(s,t,l)
    assert list(map(int,re.findall(r'\d+',R)))==[r for r in range(2,n+1) if n%r==0 and n//r>=w+n-k]
    assert count(2,1,n,n-k,w)==total
    rows+=1
assert rows==5
print('All five manuscript rows passed.')
