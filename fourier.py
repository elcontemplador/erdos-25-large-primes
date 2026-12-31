#!/usr/bin/env python3
"""Exact finite checks of INTERVAL.md. Python 3.10 or later, standard library."""
from fractions import Fraction as Q
from itertools import product
from math import gcd, prod
from random import Random


def require(ok, *data):
    if not ok:
        raise ArithmeticError(data)


def hadamard(values):
    out = list(values)
    step = 1
    while step < len(out):
        for i in range(0, len(out), 2*step):
            for j in range(i,i+step):
                a, b = out[j], out[j+step]
                out[j], out[j+step] = a+b, a-b
        step *= 2
    return out


def embedding(factors):
    """Enumerate the deterministic digit map by decoding each word."""
    L = prod(p**e for p,e in factors)
    w = sum(e*(p.bit_length()-1) for p,e in factors)
    phi = []
    for z in range(1 << w):
        rem, x = z, 0
        for p,e in factors:
            radix = 1 << (p.bit_length()-1)
            t = 0
            for j in range(e):
                rem, digit = divmod(rem,radix)
                t += digit * p**j
            u = L // (p**e)
            x += t*u*pow(u,-1,p**e)
        phi.append(x % L)
    require(len(set(phi)) == len(phi), "embedding")
    return L,w,phi


def divisors(q):
    return [d for d in range(1,q+1) if q%d == 0]


def layers(f):
    """Exact orthogonal layers of each conductor by divisor inversion."""
    L = len(f)
    h = {}
    for d in divisors(L):
        means = [Q(sum(f[j::d]),L//d) for j in range(d)]
        h[d] = [means[i%d]-sum(v[i] for t,v in h.items() if not d%t)
                for i in range(L)]
    require(sum(sum(x*x for x in v) for v in h.values()) == sum(x*x for x in f),
            "Parseval")
    return h


def affine(factors, rng):
    L,w,phi = embedding(factors)
    n = len(phi)
    units = [u for u in range(L) if gcd(u,L)==1]
    conductors = divisors(L)
    # Summing the complex phases over all units gives the integer Ramanujan sum.
    ram = {}
    mass = {}
    for q in conductors:
        # c_q(d) = q 1_{q|d} - sum_{h|q, h<q} c_h(d).
        ram[q] = [q*(d%q==0)-sum(r[d] for h,r in ram.items() if not q%h)
                  for d in range(L)]
        coeff = [0]*n
        for i,x in enumerate(phi):
            for j,y in enumerate(phi):
                coeff[i^j] += ram[q][(x-y)%L]
        h = hadamard(coeff)
        mass[q] = [Q(sum(a for i,a in enumerate(h) if i.bit_count()==k),
                     ram[q][0]*n*n) for k in range(w+1)]
        M = sum(sum(q%p**j==0 for j in range(1,e+1))*(p.bit_length()-1)
                for p,e in factors)
        u = mass[q]
        require(sum(u)==1 and min(u)>=0 and not any(u[M+1:]),"support",q,u)
        require(2*sum(k*m for k,m in enumerate(u)) >= M,"mean",q,u)
        if M:
            require(3*sum(u[M//4+1:])>=1,"tail",q,u)
    # All congruences after all affine changes must give a subcube or nothing.
    # Testing the original d-classes suffices since the changes permute them.
    classes = 0
    for d in conductors:
        for a in range(d):
            hit = [j for j,x in enumerate(phi) if x%d==a]
            if hit:
                varying = 0
                for j in hit:
                    varying |= hit[0]^j
                require(len(hit)==1<<varying.bit_count(),"not a subcube",d,a)
                require(1<<(w-varying.bit_count()) <= d,"width",d,a)
            classes += 1
    trials = 0
    for _ in range(5):
        test = [(d,rng.randrange(d)) for d in rng.sample(conductors[1:],5)]
        f = [int(any(i%d==a for d,a in test)) for i in range(L)]
        energy = {d:sum(x*x for x in row)/L for d,row in layers(f).items()}
        total = [0]*(w+1)
        for u,t in product(units,range(L)):
            for j,v in enumerate(hadamard(f[(u*x+t)%L] for x in phi)):
                total[j.bit_count()] += v*v
        for k,b in enumerate(total):
            average = Q(b,len(units)*L*n*n)
            predicted = sum(energy[q]*mass[q][k] for q in conductors)
            require(average==predicted,"transfer",k,test,average,predicted)
        trials += len(units)*L
    return len(conductors), classes, trials


def sandwich(L,rng):
    tests = 0
    for _ in range(24):
        sizes = divisors(L)[1:]
        terms = [(d,rng.randrange(d)) for d in rng.choices(sizes,k=rng.randint(1,8))]
        cutoff = rng.choice(sizes)
        f, g, total = [0]*L, [Q(0)]*L, [0]*L
        worst = 0
        for d,a in terms:
            h = layers(f)
            p = [sum(v[i] for q,v in h.items() if q<=cutoff) for i in range(L)]
            worst = max(worst,sum((x-y)**2 for x,y in zip(f,p)))
            for i in range(a,L,d):
                total[i] += 1
                f[i] = 1
                g[i] += 1-p[i]
        lo = [2*x-x*x for x in g]
        hi = [z+t*(1-x)**2 for z,t,x in zip(lo,total,g)]
        require(all(a<=b<=c for a,b,c in zip(lo,f,hi)), "pointwise")
        require(sum(hi)-sum(lo) <= len(terms)**3 * worst,"gap")
        tests += L
    return tests


if __name__=="__main__":
    rng = Random(25)
    for system in [[(2,2),(3,1),(5,1)],[(2,3),(3,2)],[(3,2),(7,1)]]:
        counts = affine(system,rng)
        print("prime powers",system,"conductors / classes / affine samples",*counts)
    print("sandwich point checks",sum(sandwich(L,rng) for L in (36,60,72,84)))
