"""Exhaust full rank-four parent supports for q=2,3 without type assumptions."""
from itertools import combinations,product
from collections import Counter

def test(q):
    N=q**4
    # X^4 = X+1 for q=2 and X^4 = 1-X for q=3
    def digits(x):
        return [(x//q**i)%q for i in range(4)]
    def pack(v):
        return sum((a%q)*q**i for i,a in enumerate(v))
    def mul(a,b):
        v=[0]*7
        for i,x in enumerate(digits(a)):
            for j,y in enumerate(digits(b)):
                v[i+j]+=x*y
        for i in (6,5,4):
            v[i-4]+=v[i]
            v[i-3]-=v[i]
        return pack(v[:4])
    M=[[mul(x,y) for y in range(N)] for x in range(N)]
    inverse=[0]+[M[x].index(1) for x in range(1,N)]
    sub=[[pack(a-b for a,b in zip(digits(x),digits(y))) for y in range(N)] for x in range(N)]
    slope=[[M[inverse[x]][y] if x else N for y in range(N)] for x in range(N)]
    supports=set()
    frames=0
    for i,j in combinations(range(6),2):
        free=[(r,k) for r,pivot in enumerate((i,j)) for k in range(pivot+1,6) if k!=j]
        for v in product(range(q),repeat=len(free)):
            B=[[0]*6 for _ in range(2)]
            B[0][i]=B[1][j]=1
            for (r,k),t in zip(free,v): B[r][k]=t
            S={0,1,N}
            # Coordinate axes span the constant terms. Only projective
            # coefficient pairs are needed for the two remaining rows.
            S.update(slope[x][y] for x in range(1,q) for y in range(q))
            for a,b in [(1,t) for t in range(q)]+[(0,1)]:
                z=[a*x+b*y for x,y in zip(*B)]
                x,y=q*pack(z[:3]),q*pack(z[3:])
                S.update(slope[x+k][y+l] for k in range(q) for l in range(q))
            supports.add(tuple(sorted(S)))
            frames+=1
    assert frames==(q**6-1)*(q**6-q)//((q*q-1)*(q*q-q))
    # Projective coordinates [x:1] and [1:0] at infinity.
    D=[row+[(-1)%q] for row in sub]+[[1]*N+[0]]
    F=[x for x in range(N+1)]
    for x in range(N):
        for _ in range(q-1):F[x]=M[F[x]][x]
    def partition(semilinear):
        left=supports.copy()
        sizes=Counter()
        while left:
            S=min(left)
            sizes[len(S)]+=1
            for _ in range(4 if semilinear else 1):
                for a in S:
                    for b in S:
                        if a==b:continue
                        t=[M[D[x][a]][inverse[D[x][b]]] for x in S if x!=b]
                        for c in t:
                            if c:
                                row=M[inverse[c]]
                                left.discard(tuple(sorted(row[x] for x in t))+(N,))
                S=tuple(sorted(F[x] for x in S))
        return dict(sorted(sizes.items()))
    linear=partition(False)
    semi=partition(True)
    print('q',q,'frames',frames,'supports',len(supports),'PGL',linear,'PGammaL',semi)
    assert sum(linear.values())==q*q+2*q+3
    return sum(semi.values())

if __name__=='__main__':
    assert test(2)==8
    assert test(3)==13
