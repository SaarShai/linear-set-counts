"""Construct the binary representatives directly from the parameter orbits."""
import csv
from itertools import combinations
from collections import Counter
from pathlib import Path
from count import count

def span(basis):
    values=[0]
    for u in basis:
        values += [v^u for v in values]
    return values

def reps(items,step):
    seen=set()
    for x in sorted(items):
        if x in seen:continue
        yield x
        while x not in seen:
            seen.add(x)
            x=step(x)
    assert seen==set(items)

def generate(n,mod):
    N=1<<n
    M=N-1
    m=n//4
    q=1<<m
    exp=[]
    x=1
    for _ in range(M):
        exp.append(x)
        x<<=1
        if x>=N:x^=mod
    assert x==1 and len(set(exp))==M
    log={v:i for i,v in enumerate(exp)}
    def mul(a,b):return exp[(log[a]+log[b])%M] if a and b else 0
    def power(a,k):return exp[log[a]*k%M] if a else 0
    def basis(d):return [exp[i*(M//(2**d-1))] for i in range(d)]
    def linear(pairs,d):
        return [mul(a,t)+N*mul(b,t) for a,b in pairs for t in basis(d)]
    def cross(x):
        a,b,c,d=[power(x,q**i) for i in range(4)]
        return mul(mul(a^b,c^d),power(mul(a^c,b^d),-1))
    xs={0:basis(2*m)[1]}
    for x in exp:
        if power(x,q*q)!=x:
            z=cross(x)
            assert z^power(z,q)==1
            xs.setdefault(z,x)
            if len(xs)==q+1:break
    assert len(xs)==q+1
    def square(z):return mul(z,z)
    singles=list(reps(xs,square))
    def product(z,t):
        return linear([(1,0),(xs[z],0),(0,1),(0,xs[t])],m)
    def graphs(d,delta=0):
        Q=1<<d
        return [x+N*(power(x,Q)^mul(delta,power(x,Q**3))) for x in basis(n)]
    def parents():
        yield 'subline','*',product(0,0)
        if n==12:
            u=2
            yield 'cubic-club','-',linear([(1,0),(u,0),(0,1)],4)
            yield 'cubic-scattered','-',graphs(4)
        yield 'quartic-club','-',linear([(1,0),(2,0),(4,0),(0,1)],m)
        for z in singles:
            if z:yield 'equal',str(z),product(z,z)
            x=xs[z]
            y=power(x,3) if z else 2
            yield 'single',str(z),linear([(1,0),(x,0),(0,1),(y,x)],m)
        for z,t in reps(list(combinations(sorted(xs),2)),lambda pair:tuple(sorted(map(square,pair)))):
            yield 'pair',f'{z}/{t}',product(z,t)
        yield 'monomial','-',graphs(m)
        modulus=q*q-1
        items={min(i,modulus-i) for i in range(1,modulus) if i%(q-1)}
        for j in reps(items,lambda i:min(2*i%modulus,-2*i%modulus)):
            yield 'LP',str(j),graphs(m,exp[j])
    def weights(B):
        values=span(B)
        assert len(set(values))==len(values)
        slopes=Counter()
        for v in values[1:]:
            x,y=v%N,v//N
            slopes[mul(y,power(x,-1)) if x else N]+=1
        assert all(not (a&(a+1)) for a in slopes.values())
        return slopes
    rows=[]
    seen=set()
    for typ,label,B in parents():
        W=weights(B)
        U=weights(B[:-1])
        assert W.keys()==U.keys() and min(U.values())>=3
        seen.add(frozenset(U))
        rows.append([typ,label,len(U),min(U.values()).bit_length(),*B])
    assert len(seen)==len(rows)==count(2,1,n,1,2)
    with Path(__file__).with_name(f'degree-{n}.csv').open('w') as f:
        writer=csv.writer(f,lineterminator='\n')
        writer.writerow(['type','label','points','minimum',*[f'u{i+1}' for i in range(n-1)],'extra'])
        writer.writerows(rows)
    print(n,sorted(Counter(row[2] for row in rows).items()))

if __name__=='__main__':
    generate(12,4331)
    generate(16,0x1100b)
