"""Prime p, base p**e, extension n, codimension c, threshold w."""
from math import gcd,isqrt

def parts(p,m):
    q=p**m
    def fixed(i):
        g=gcd(i,m)
        return 1+(p**g if (i//g)%2==0 else int(p!=2))
    single=pair=lp=0
    for i in range(2*m):
        f=fixed(i)
        single+=f
        pair+=(f*(f-1)+fixed(2*i)-f)//2
        for sign in (1,-1):
            a=sign*p**i-1
            lp+=gcd(q*q-1,a)-gcd(q+1,a)
    assert single%(2*m)==pair%(2*m)==lp%(4*m)==0
    return single//(2*m),pair//(2*m),lp//(4*m)

def count(p,e,n,c,w,*,linear=False):
    assert p>=2 and all(p%i for i in range(2,isqrt(p)+1))
    assert e>=1 and n>=2 and 0<=c<min(n,w) and w>=2
    assert all(n%r for r in range(5,n//(w+c)+1))
    R=[r for r in (2,3,4) if n%r==0 and n//r>=w+c]
    result=int(2 in R)+2*int(3 in R)
    if 4 in R:
        q=p**(e*(n//4))
        if linear:return result+q*q+2*q+2
        s,t,l=parts(p,e*(n//4))
        result+=1+2*s+t+l
    return result

def orbits(items,step):
    left=set(items)
    total=0
    while left:
        total+=1
        x=next(iter(left))
        while x in left:
            left.remove(x)
            x=step(x)
    return total

def direct(p,m):
    q=p**m
    N=q*q-1
    group={min(i,N-i) for i in range(1,N) if i%(q-1)}
    return orbits(group,lambda i:min(i*p%N,-i*p%N))

if __name__=='__main__':
    for p in (2,3,5,7):
        for m in range(1,20):
            if p**m>512:break
            assert parts(p,m)[2]==direct(p,m)
    for n in (12,16,20,24,28,32,36,40,48,64):
        h=n//4
        print(n,parts(2,h),count(2,1,n,1,h-1))
    assert count(2,1,12,1,2)==23 and count(2,1,16,1,2)==43
    assert count(2,1,12,1,2,linear=True)==85
    assert count(2,1,16,1,2,linear=True)==291
