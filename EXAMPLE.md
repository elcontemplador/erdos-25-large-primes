# An example outside several simpler criteria

We give a family in the theorem of [SPARSE.md](SPARSE.md) with one residue per modulus, $r=2$ and any prescribed $1/3<\theta<1/2$. It has the following properties.

* The limiting periodic density of the union is strictly between zero and one. Every class makes a positive contribution even after the others are included.
* In block $j$, each modulus has $2j+2$ distinct prime factors, all of exponent one. All exceed $\exp((\log q)^{1/3})$. At most two exceed $\exp((\log q)^\theta)$.
* The sum of the reciprocals in a **single** block tends to infinity. No cover of the given classes by coherent subfamilies has summable periodic union measures, even after deleting a reciprocal-summable set of moduli.
* In each block, projecting away **all** the coordinates indexed by $P\cup V$ maps the periodic union onto the entire space of $E$-coordinates. The sets $P,V,E$ are defined below.

These assertions compare hypotheses. They do not preclude a direct proof for this particular example.

## The blocks

Take integers $j\ge10$. At each step choose $L$ sufficiently large in terms of $j$ and all earlier choices, so every new prime exceeds every previous one. Let $C_j=\exp(j+2)$. Pick a finite set of primes $E$ in $(\exp L,\exp(C_jL)]$ with
$$
                       j\le \sigma=\sum_{\ell\in E}1/\ell\le j+1/100 .
$$
Let $\mathcal D$ be the set of products of $2j$ distinct primes in $E$. Fix $d_0\in\mathcal D$. Put $Z=\exp((2C_j L)^{1/\theta})$. Choose two prime sets
$$
   P\subset (Z,Z^2],\qquad V\subset (Z^2,Z^4],
   \qquad \sum_{p\in P}1/p,\ \sum_{v\in V}1/v\in[1/5,1/4],
$$
with both reciprocal sums in the indicated interval. The choices follow from Mertens' formula for the sum of prime reciprocals, stopping when the lower endpoint is reached. For precision, the version $\sum_{p\le x}1/p=\log\log x+c+o(1)$ follows by expanding the logarithm in [Mertens' product formula](https://terrytao.wordpress.com/2013/12/11/mertens-theorems/) and using $\sum_p1/p^2<\infty$. The full three intervals have limiting sums $j+2,\log 2,\log 2$ for fixed $j$. Since $|\mathcal D|,d_0\le\exp(2j C_j L)$ while $|P|\ge Z/5$, we can arrange $|P|\ge d_0$ and $v>|\mathcal D|$ for each $v\in V$.

Choose integers $c_p$, $p\in P$, covering all residues modulo $d_0$. For each $v\in V$ take an injection $b_v:\mathcal D\to\mathbb Z/v\mathbb Z$. Use every modulus $q=dpv$ with $d\in\mathcal D$, $p\in P$, $v\in V$. Its single residue is prescribed by
$$
         n\equiv c_p\pmod d,\qquad n\equiv0\pmod p,\qquad
         n\equiv b_v(d)\pmod v .
$$
All moduli are distinct by unique factorization. The small coordinates alone always admit a completion, using $d_0$ and a suitable $p$.

For $L$ large, $\log Z\le\log q\le 7\log Z$. Hence $(\log q)^\theta\ge 2C_j L$ and $(\log q)^{1/3}<L$, since $1/(3\theta)<1$ and $j$ is fixed during this choice. We thus have the stated separation of prime sizes. We can also require $\log Z>(\log q)^\theta$.

## Density and individual contributions

For a fixed $p$ let $N_p$ count the primes $\ell\in E$ for which $n\equiv c_p\bmod\ell$ under uniform residues. By independence,
$$
     \Pr(N_p\ge2j)\le 2^{-2j}\mathbb E 2^{N_p}
                       =4^{-j}\prod_{\ell\in E}(1+1/\ell)\le4^{-j}e^\sigma.
$$
A hit requires this event and $p\mid n$ for some $p\in P$. Therefore block $j$ has periodic measure at most $\tfrac14 e^{1/100}(e/4)^j$. Their sum over $j\ge10$ is below $1/10$.

For a prescribed triple $(d,p,v)$ require exactly the primes of $d$ to match $c_p$ in $E$. Require $p$ alone in $P$ to divide $n$. Impose the desired digit at $v$ and avoid $b_{v'}(d)$ at the other primes $v'\in V$. This is a positive-measure event on which exactly the prescribed class of this block holds. Other blocks use disjoint primes. Avoiding any finite number of them retains at least $9/10$ of this measure. Passing to the limit proves essentiality.

## Divergence and coherent pieces

Choose $2j$ independent primes of $E$ with probabilities $1/(\ell\sigma)$. The probability of a repeated draw is at most $\binom{2j}{2}/(\sigma e^L)<1/2$ for $L$ sufficiently large. Thus
$$
 \sum_{d\in\mathcal D}\frac1d\ge\frac{j^{2j}}{2(2j)!}\longrightarrow\infty
$$
by Stirling's formula. Multiplying by the two prime sums proves divergence block by block.

A coherent subfamily has a common shift, so all of its imposed digits at a fixed prime agree. In a block, at most one $d$ is possible for each pair $(p,v)$ because $b_v$ is injective. For a fixed member of this subfamily, condition on its class. The probability of hitting another member of this subfamily in this block is at most
$$
    \sum_{p'\ne p}1/p'+\sum_{v'\ne v}1/v'\le 1/2.
$$
Indeed every other member uses a new $p'$ or a new $v'$. Each such prime has a single required digit in the subfamily, independent of the conditioned class. Thus the union measure of any coherent piece, even just in this block, is at least $1/2$ times the sum of the reciprocals of its members there, by counting points unique to each member. Summing this bound over any cover by coherent pieces and then considering arbitrarily late blocks proves the assertion. Removing moduli of finite total reciprocal sum cannot change the divergence.

In particular the hypotheses of the [coherent mixture corollary of Osorio Oviedo](https://github.com/osvo/erdos-25-coherent-sieves/blob/main/coherent.tex), which asks for a finite sum of $\beta_i\log(e/\beta_i)$, cannot hold for these original classes. Nor is the number of primes of exponent one bounded as in the [squarefull truncation criterion](https://github.com/plasma-ai/erdos/blob/main/wiki/research/erdos_25/squarefull_kernel_truncation.md).

The same family also separates hypotheses of three submissions by DotCSV. Given a fixed common shift, choose $p$ so that $c_p$ differs from it at **every** prime of $d_0$, possible by the Chinese remainder theorem and the choice of the $c_p$. The number of disagreements is unbounded, unlike the [bounded-exception hypothesis](https://erdosproblemaday.com/submission/9sdnbe). For fixed $v$ and $p$, the largest prime $v$ must carry a different digit for every $d$. No deterministic rule reading primes in decreasing order can output that first digit using $v$ alone. This rules out the [decreasing-order hypothesis](https://erdosproblemaday.com/submission/9kdyj4) and its use for the [binary prescription](https://erdosproblemaday.com/submission/agxd3y). These are comparisons of statements, irrespective of the validity of their proposed proofs.
