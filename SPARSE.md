# Large prime factors and the natural density of delayed congruences

## 1. Statement

Let $\mathcal Q$ be any set of positive integers, with a set of forbidden residues $R_q$ modulo each $q\in\mathcal Q$. Write
$$
 B=\{n\ge1:\ \exists q\in\mathcal Q,\ q\le n,\ n\bmod q\in R_q\},
 \qquad
 U_z=\bigcup_{q\in\mathcal Q,\ q\le z}\bigcup_{a\in R_q}[a]_q,\qquad
 \beta=\lim_{z\to\infty}\mu(U_z),
$$
where $\mu$ is periodic density for a finite union. In particular $U_z$ does not impose activation.

**Theorem.** Fix an integer $r\ge1$ and real numbers $\lambda\ge0$, $\theta>0$ with $2\theta+\lambda<1$. Assume $|R_q|\ll(\log(2q))^\lambda$. Suppose that, apart from finitely many $q\in\mathcal Q$,
$$
  \#\{p\text{ prime}:\ p>\exp((\log q)^\theta),\ v_p(q)=1\}\le r.       \tag{1}
$$
Then $B$ has natural density $\beta$. Moreover the proportion of the finite periodic union $U_X$ on any interval of $X$ consecutive integers tends to $\beta$ uniformly in its location. In particular the avoidance set in Erdős problem 25 has both natural and logarithmic density $1-\beta$ under (1), with $\theta<1/2$ and a single residue per modulus.

There is no bound on the number of smaller prime factors, including ones of exponent one. Higher powers are unrestricted. The residues need not agree at any prime. This is a partial result. The proof uses a fixed bound on the number of large primes. All unspecified logarithms are natural.

We use several observations from the Plasma AI research record. The [bounded prime rank argument](https://github.com/plasma-ai/erdos/blob/main/wiki/research/erdos_25/bounded_prime_rank.md) gives a loss of at most $2^r$ for squarefree moduli with at most $r$ prime factors. The [squarefull truncation argument](https://github.com/plasma-ai/erdos/blob/main/wiki/research/erdos_25/squarefull_kernel_truncation.md) handles an unrestricted powerful part. Their [interval equidistribution lemma](https://github.com/plasma-ai/erdos/blob/main/wiki/research/erdos_25/quasipolynomial_equidistribution.md) applies when the sample interval is very long relative to every modulus. Here we use Fourier approximation only on the small factors, in a norm weighted by the given congruences. That extra weight permits a short interval estimate while retaining a uniform bound when errors are added over the remaining supports.

## 2. A finite comparison

Use an integer parameter $X\to\infty$ and put
$$
     h=1+\log\log X,\quad k=\lceil K h\rceil,\quad 3\le D\le X,
     \quad s=C h\log(2h),\qquad R=D^s,\qquad W=R^{12}.
$$
The notation $\Omega$ counts prime factors with multiplicity. Here $D$ is an integer tending to infinity, $K\ge1$ is fixed, and $C$ is sufficiently large in terms of $K,\lambda$. Split the relevant primes into two disjoint sets, small and large. Suppose that a finite family of congruences with moduli at most $X$ and at most $B_0(\log X)^\lambda$ choices at each modulus satisfies
$$
     q=d_q t_q,\qquad d_q\le D,\qquad \Omega(d_q)\le k,\qquad t_q\le X/W.
$$
The integer $d_q$ uses only small primes. Each $t_q$ is squarefree with at most $r$ prime factors, all large. Let $S$ be a periodic set whose period divides a fixed integer $L_0$ supported on the small primes. In particular $L_0\le D$ and $\Omega(L_0)\le k$ for large $X$. Write
$$
                  F=S\cap\bigcup_{(q,a)}[a]_q
$$
for the **periodic** set and also for its indicator. We claim, uniformly over these families and integers $m$,
$$
        \frac1X\sum_{n=m+1}^{m+X} F(n)\le 2^r\mu(F)+o(1).                   \tag{2}
$$

### Two projections

Use independent uniform residues at the relevant prime powers. Write $x$ for the small coordinates and $y=(y_p)_{p\in\mathcal P}$ for the large ones. Here $\mathcal P$ is the finite set of large primes in the family and $y_p$ is a residue modulo $p$, since every $t_q$ is squarefree. For $J\subseteq\mathcal P$ put $u_J=\prod_{p\in J}p$. Let $F_I(x,y_I)$ be the expectation of $F$ keeping $x$ and $y_I$ fixed and averaging the other large coordinates. Define
$$
       D_J(x,y_J)=\sum_{I\subseteq J}(-1)^{|J|-|I|} F_I(x,y_I).
$$
Inclusion–exclusion gives $F_T=\sum_{J\subseteq T}D_J$. Each $D_J$ has mean zero in every coordinate of $J$, by pairing subsets differing in that coordinate. Thus the $D_J$ are mutually orthogonal and
$$
                   \sum_J \mathbb E D_J^2=\mathbb E F^2=\mu(F).    \tag{3}
$$
These are the usual orthogonal projections in a product space.

If $F(x,y)=1$, choose a witnessing $(q,a)$ and let $T$ be the primes of $t_q$. For the given $x,y_T$ the witness works for every completion of $y$, so $F_T(x,y_T)=1$. In fact $F_T(x,y_T)=S(x)$ whenever the class $[a]_q$ holds, whether $x\in S$ or not.

Independently, let $P$ denote the Fourier projection of $F$ **in $x$ only** onto small-coordinate conductors at most $R$, and write $e=F-P$. We use subscripts $P_T,e_T$ for conditional averages retaining $x,y_T$ just as for $F_T$. Let $P^{[J]}$ and $e^{[J]}$ be the alternating projections defined as $D_J$ above, with $F$ replaced by $P$ and $e$ respectively. All these operations commute with the Fourier projection on the small coordinates. Orthogonality gives
$$
           \sum_J\mathbb E |P^{[J]}|^2=\mathbb E|P|^2\le\mu(F).
$$
For a witnessing class use $1=F_T=P_T+e_T$, $P_T=\sum_{J\subseteq T}P^{[J]}$ and $e_T=S-P_T$ there. Thus for every point,
$$
\sqrt F\le
 \left(2^r\sum_{J\in\mathcal J}|P^{[J]}|^2\right)^{1/2}
     +\left(\sum_{(q,a)}1_{[a]_q}|S-P_{T_q}|^2\right)^{1/2},                          \tag{4}
$$
where $T_q$ denotes the large primes of $t_q$ and $\mathcal J$ is the union of their power sets. This follows by Cauchy–Schwarz for at most $2^r$ terms. If there is no witness the right side is still nonnegative.

### Sampling the majorant

Each summand inside either square root on the right of (4) depends only on the small coordinates and the residues at a subset $J$ of some $T_q$. For a term of the second sum take $J=T_q$. Fix those residues. As a function of $x$ it is nonnegative, with all conductors at most $R^3$. For example, in the second sum the small indicator has period $d_q$, $S$ has period dividing $L_0$, and the square costs at most $R^2$. The conductor of a product of characters divides the product of their conductors.

With $u=u_J$, each residue class modulo $u$ occurs in $(m,m+X]$ on a progression of at least $\lfloor X/u\rfloor\ge W/2$ terms, of step coprime to the small period. By (B.5) in [the weighted lemma](WEIGHTED.md), the conditional average is at most $1+2R^9/W$ times its periodic mean. The proportion of integers in each such progression is at most $(1+1/W)/u$. Thus the sample average of either sum inside a square root is at most $(1+1/W)(1+2R^9/W)$ times its periodic mean. This tends to a factor of one and requires no count of the number of summands.

### Bounding the weighted error

We show that the periodic mean of the second sum in (4) tends to zero. On the given class $S-P_{T_q}=e_{T_q}$. Put $M=B_0(\log X)^\lambda$. First,
$$
 \sum_{(q,a)}\mathbb E 1_{[a]_q}|S-P_{T_q}|^2
 \le 2^r\sum_J\sum_{(q,a):J\subseteq T_q}
             \mathbb E 1_{[a]_q}|e^{[J]}(x,y_J)|^2.                   \tag{5}
$$
For fixed $J,y_J$ average out $y$ outside $J$. Each indicator gives, as a function of $x$, either zero or $u_J/t_q$ times the class $a\bmod d_q$. For a fixed $d_q=d$ the total weight is bounded by
$$
                M \sum_{\ell\le X/u_J}\frac1\ell\le M(1+\log X),
$$
because $\ell=t_q/u_J$ determines $q$ given $d,J$. Apply (B.3) of [the weighted lemma](WEIGHTED.md) to the function $e^{[J]}(\cdot,y_J)$ of the small coordinates with this weight bound. Then average in $y_J$ and sum in $J$. For each small-coordinate character $\chi$, orthogonality in the large variables gives
$$
   \sum_J\mathbb E_{y_J}|\widehat {e^{[J]}}(\chi,y_J)|^2
       =\mathbb E_y|\widehat e(\chi,y)|^2,
$$
where hats refer to the small variables only. Thus (5) is bounded by
$$
 2^{r+k}M(1+\log X)(1+\log D)
       \mathbb E_y\sum_\chi V_k(\Omega(a(\chi)))|\widehat e(\chi,y)|^2 .
$$
For each fixed $y$, $F(\cdot,y)$ is a union of small classes intersected with $S$. Express $S$ by its classes modulo $L_0$. Then the intersections are classes of moduli at most $D L_0\le D^2$ with $\Omega\le k+\Omega(L_0)\le2k$ or are empty. No bound on multiplicity is needed in (B.4) of the weighted lemma. Apply it with $D^2,2k,s/2$ to each such union, since $(D^2)^{s/2}=R$ and $V_k\le V_{2k}$. We obtain the upper bound
$$
 \ll 2^{r+k}M(1+\log X)^2
                  \exp\big(C_1(2k)\log(4k)-c_1s/2\big)=o(1)
$$
by the choice of $C$. Together with the sampling comparison this gives $L^2$ norm $o(1)$ for the second square root of (4) under the uniform measure on $(m,m+X]$. The first square root has norm at most $(2^r\mu(F))^{1/2}+o(1)$. The triangle inequality and squaring prove (2), since $0\le\mu(F)\le1$. The empty family is trivial.

## 3. Truncation and proof of the theorem

Fix $\xi>\theta$ with $2\xi+\lambda<1$. For large integer $X$ put
$$
     Y=\exp((\log X)^\theta),\qquad D=\left\lceil\exp((\log X)^\xi)\right\rceil,\qquad
     M=B_0(\log X)^\lambda.
$$
Use $h,k,s,R,W$ of section 2, choosing $B_0$ so $|R_q|\le M$ for $q\le X$. In particular $W=X^{o(1)}$. Take the small primes to be those up to $Y$. Fix an old cutoff $z$ including every exception to (1). For $X$ sufficiently large all moduli in $U_z$ are supported on the small primes and at most $D$. Take $S=U_z^c$.

We may discard any collection of moduli $q\le X$ with total reciprocal sum counted with multiplicity $o(1)$ as $X\to\infty$. Indeed on any interval of $X$ consecutive integers each class has at most $X/q+1\le2X/q$ representatives. This applies to the truncated periodic union $U_X$, hence also to the activated hits on $[1,X]$.

First discard $\Omega(q)>k$. Their reciprocal sum with multiplicity is $O(M(\log X)^{3/2}(3/2)^{-k})=o(1)$ by the argument for (B.6) in [the weighted lemma](WEIGHTED.md), taking $K$ sufficiently large. Also discard $q$ divisible by $p^2$ for some $p>Y$. Their total reciprocal sum is at most $M(1+\log X)\sum_{m>Y}m^{-2}=o(1)$. Now for $q\in\mathcal Q$ with $z<q\le X$, write $d_q$ for the part supported on the small primes and $t_q=q/d_q$. Since $Y\ge\exp((\log q)^\theta)$, (1) ensures that $t_q$ is squarefree with at most $r$ prime factors.

Discard the moduli with $d_q>D$. With $\sigma=1/\log Y$, the reciprocal sum of all these moduli is at most
$$
  M(1+\log X) D^{-\sigma}
            \prod_{p\le Y}(1-p^{-1+\sigma})^{-1}
   \ll M(1+\log X)\log Y\,\exp\big(-(\log X)^{\xi-\theta}\big)=o(1).
$$
Indeed $p^\sigma-1\ll\sigma\log p$ for $p\le Y$. Taking logarithms, the product differs from the ordinary Mertens product by a bounded multiplicative factor, since $\sum_{p\le Y}(\log p)/p\ll\log Y$ and the powers of order at least two contribute $O(1)$ for $\sigma\le1/4$.

Finally discard $t_q>X/W$. The number of squarefree $t\le T$ with at most $r$ prime factors is
$$
           \ll_r T(1+\log\log T)^{r-1}/\log T
$$
for $T\ge3$. Those below $\sqrt T$ are harmless. For the others remove the largest prime $p>T^{1/(2r)}$ (allow equality at the endpoint), count it by the prime upper bound $\pi(T/m)\ll_r T/(m\log T)$ for each remaining factor $m=t/p\le T^{1-1/(2r)}$, and sum $1/m$ by the reciprocal prime bound. Splitting $X/W<t\le X$ into dyadic intervals, each with logarithm of its top endpoint comparable to $\log X$, now bounds the discarded reciprocal sum by
$$
   \ll_r M(1+\log D)\,\frac{(1+\log\log X)^{r-1}(1+\log W)}{\log X}
     \ll_{r,B_0,C} (\log X)^{2\xi+\lambda-1} h^{r}\log(2h)=o(1).
$$
Here $1+\log D$ bounds the reciprocal sum of the allowed $d$.

The retained family satisfies (2). Its periodic union restricted to $S$ has measure at most $\mu(U_X)-\mu(U_z)\le \beta-\mu(U_z)$. The error in (2) tends to zero. The fixed periodic old union has proportion $\mu(U_z)+O_z(1/X)$ on each interval. Reinstating the discarded classes gives
$$
 \limsup_{X\to\infty}\ \sup_m\frac{|U_X\cap(m,m+X]|}{X}
     \le \mu(U_z)+2^r(\beta-\mu(U_z)).
$$
The lower bound follows uniformly from $U_z\subseteq U_X$ for $X\ge z$. Let $z$ tend to infinity. On $[1,X]$ we have $U_z\cap[z,X]\subseteq B\cap[1,X]\subseteq U_X\cap[1,X]$. This proves the claimed natural density. Partial summation gives the logarithmic assertion.

The uniform interval conclusion concerns $U_X$. In an interval far from the origin, the activated set $B$ may also use moduli larger than the interval length.

## 4. Scope

For example (1) allows moduli $dp$ with $p$ prime arbitrarily large, where $d$ may be **any** integer up to $\exp((\log p)^\theta)$. The smaller primes can be shared across arbitrarily many moduli and can carry different, incompatible residues. An unrestricted family may have more than $r$ large prime factors along an unbounded sequence. The proof uses fixed $r$ in (4) and (5), and gives no unconditional density assertion in that setting. See [the example](EXAMPLE.md) for a family separating several sufficient hypotheses.
