#!/usr/bin/env python3
"""Finite checks for WEIGHTED.md and SPARSE.md. Only integers are used."""
from collections import Counter, defaultdict
from functools import cache
from itertools import product
from math import gcd, prod
from random import Random


def require(ok, *data):
    if not ok:
        raise ArithmeticError(data)


@cache
def divisors(n):
    return tuple(i for i in range(1,n+1) if n%i == 0)


def weights(bound):
    """Check all quadratic forms (B.2), all inputs g, by their optimal constants.

    On a fibre c of the restriction map, Cauchy with weights
    v=GCD(conductor,d) gives optimal factor sum(1/v) before the factor
    1/d. Constant phases from the residue do not change the norm. Multiply
    through by d so comparisons are of integers.
    """
    pairs = fibres = entries = strict = 0
    for L in range(1,bound+1):
        for d in divisors(L):
            sub = Counter()
            inv = defaultdict(int)
            for i in range(L):
                c = i*d%L
                a = L//gcd(i,L)
                v = gcd(a,d)
                sub[c,v] += 1
                inv[c] += d//v
            for (c,v),size in sub.items():
                require(size <= v, "fibre size",L,d,c,v,size)
            require(max(inv.values()) <= d*len(divisors(d)), "norm",L,d)
            strict += max(inv.values()) > d
            pairs += 1
            fibres += len(inv)
            entries += L
    print("restriction pairs / fibres / entries / cases needing loss",
          pairs,fibres,entries,strict)


def linear(f):
    """Conductor layers via conditional averages. Each layer is scaled by L."""
    L = len(f)
    h = {}
    for u in divisors(L):
        g = [u*sum(f[b::u]) for b in range(u)]
        h[u] = [g[i%u]-sum(z[i] for v,z in h.items() if u%v == 0)
                for i in range(L)]
    require(sum(sum(x*x for x in z) for z in h.values())==L*L*sum(x*x for x in f),
            "conductor energy")
    return h


def first_hit(L,terms,cut):
    hits = [[int(x%d == b) for x in range(L)] for d,b in terms]
    M = [sum(col) for col in zip(*hits)]
    prior = [0]*L
    g = [0]*L
    E2 = [0]*L
    for hit in hits:
        first = [v*(1-u) for u,v in zip(prior,hit)]
        prior = [u+v for u,v in zip(prior,first)]
        h = linear(first)
        for i in range(L):
            p = sum(z[i] for d,z in h.items() if d <= cut)
            g[i] += hit[i]*p
            E2[i] += (L*first[i]-p)**2
    for x in range(L):
        lo = 2*L*g[x]-g[x]**2
        gap = M[x]*(L-g[x])**2
        require(lo<=prior[x]*L*L<=lo+gap, "sandwich")
        require(gap<=M[x]**2*E2[x], "weighted error")
    return L


def large(f,P,T):
    """Orthogonal large-coordinate layers, scaled by a further factor T."""
    J = {}
    for u in divisors(T):
        J[u] = [[u*sum(f[x][b::u])-sum(z[x][b%v] for v,z in J.items() if u%v==0)
                 for b in range(u)] for x in range(P)]
    require(sum((T//u)*sum(c*c for row in z for c in row) for u,z in J.items())
            == T*T*sum(c*c for row in f for c in row), "large-coordinate energy")
    return J


def joint(P,primes,terms,S,cut,mutate=False):
    """On the full product check the pointwise bound, both projections,
    the error on each witness and the weight after averaging out digits."""
    T = prod(primes)
    require(gcd(P,T) == 1, "CRT")
    r = max((sum(t%p==0 for p in primes) for d,t,a in terms),default=0)
    active = {u for d,t,a in terms for u in divisors(t)}
    F = [[int(S[x] and any(x%d==a%d and b%t==a%t for d,t,a in terms))
          for b in range(T)] for x in range(P)]
    PF = [[0]*T for _ in range(P)]
    E = [[0]*T for _ in range(P)]
    for b in range(T):
        layers = linear([F[x][b] for x in range(P)])
        for x in range(P):
            PF[x][b] = sum(v[x] for d,v in layers.items() if d<=cut)
            E[x][b] = P*F[x][b]-PF[x][b]
    J = large(PF,P,T)
    K = large(E,P,T)
    if mutate:
        K[1][0][0] += 1
    for u in J:
        for b in range(u):
            a = linear([J[u][x][b] for x in range(P)])
            e = linear([K[u][x][b] for x in range(P)])
            require(all(not any(z) for d,z in a.items() if d>cut), "low support")
            require(all(not any(z) for d,z in e.items() if d<=cut), "high support")
    left = right = 0
    for x,b in product(range(P),range(T)):
        y = sum(J[u][x][b%u]**2 for u in active)
        error = 0
        for d,t,a in terms:
            if x%d!=a%d or b%t!=a%t:
                continue
            p = t*sum(PF[x][b%t::t])
            e = sum(K[u][x][b%u] for u in divisors(t))
            require(p+e==P*T*S[x], "class identity")
            require(p == sum(J[u][x][b%u] for u in divisors(t)), "commutation")
            error += e*e
            right += sum(K[u][x][b%u]**2 for u in divisors(t))
        # Compare P*T*sqrt(F) with sqrt(2**r*y)+sqrt(error) exactly.
        a = 2**r*y
        excess = (P*T)**2*F[x][b]-a-error
        require(excess <= 0 or excess*excess <= 4*a*error, "pointwise")
        left += error
    require(left <= 2**r*right, "error bound")
    by_weight = 0
    for d,t,a in terms:
        for u in divisors(t):
            by_weight += T//t * sum(K[u][x][a%u]**2 for x in range(a%d,P,d))
    require(right == by_weight, "averaged weights")
    return P*T, int(left>0)


def test():
    weights(900)
    rng = Random(31)
    cells = 0
    for L in [24,36,60,72,84,105,120]:
        for _ in range(25):
            terms = [(d,rng.randrange(d)) for d in rng.choices(divisors(L)[1:],k=10)]
            cells += first_hit(L,terms,rng.choice(divisors(L)[:-1]))
    print("first-hit point checks",cells)
    base = [(1,5,0),(2,1,1),(3,7,9),(3,7,17),(6,1,3),
            (6,5,7),(6,5,21),(2,7,10),(2,35,19),(1,35,8)]
    total = nonzero = rejected = mixed = 0
    for bits in range(1 << len(base)):
        terms = [z for i,z in enumerate(base) if (bits>>i)&1]
        args = (6,[5,7],terms,[int(i%3!=2) for i in range(6)],3)
        count,nz = joint(*args)
        total += count
        nonzero += nz
        mixed += 1
        if bits%17 == 0:
            try:
                joint(*args,mutate=True)
            except ArithmeticError as err:
                require(err.args[0][0]=="high support", "wrong reason")
                rejected += 1
            else:
                raise ArithmeticError("accepted altered spectrum")
    for P,primes in [(12,[5,7]),(8,[3,5,7]),(15,[2,7])]:
        for _ in range(12):
            T = prod(primes)
            terms = [(d,t,rng.randrange(d*t)) for d,t in
                     rng.choices(list(product(divisors(P),divisors(T)[1:])),k=8)]
            count,nz = joint(P,primes,terms,[rng.randrange(2) for i in range(P)],
                             rng.choice(divisors(P)[:-1]))
            total += count
            nonzero += nz
            mixed += 1
    print("joint families / points / nonzero errors / alterations rejected",
          mixed,total,nonzero,rejected)


if __name__=="__main__":
    test()
