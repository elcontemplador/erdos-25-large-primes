# Weighted Fourier approximation for sparse congruence unions

We use normalized averages on finite cyclic groups. For a character $\chi$, let $a(\chi)$ be its conductor, the least positive period. Write $\Omega(n)$ for the total number of prime factors with multiplicities, $\Omega(1)=0$. An indicator of a residue class $b$ modulo $d$ is written $A_{d,b}$.

## 1. Two exponential tails

Let $D\ge3$ and $k\ge1$ be integers. On a common period $L$ consider the indicator $f$ of **any** union of congruences, all with moduli $d\mid L$ satisfying $d\le D$ and $\Omega(d)\le k$. Then, with absolute positive constants $C,c$, for every $s\ge0$,
$$
 \sum_{a(\chi)>D^s}|\widehat f(\chi)|^2\le C e^{-cs},\qquad
 \sum_{\Omega(a(\chi))>ks}|\widehat f(\chi)|^2\le C e^{-cs}.             \tag{B.1}
$$
This follows directly from [the affine digit argument](INTERVAL.md), sections 1 and 2. First pass to the lcm of the moduli used. It divides both $L$ and $\operatorname{lcm}(1,\ldots,D)$. Enlarging a period preserves the coefficients of the original characters and gives zero for every other character. We may therefore apply the digit argument on $\operatorname{lcm}(1,\ldots,D)$. For the first bound use $w=\lceil\log_2 D\rceil$ and take $l=\lfloor s/2048\rfloor$ in (B). Then $8\cdot128 w l\le s\log_2 D$. If $l=0$ increase $C$ and use Parseval. For the second bound use **one bit per prime-power digit**, even at odd primes. The digit range $\{0,1\}$ is valid at every prime and the restricted width is at most $k$. The active bit count $M$ for a character is now $\Omega(a(\chi))$. As before at least one third of the mean mass lies at degrees above $M/4$ if $M>0$. Use $w=k$ and the same $l$. Both bounds hold as well for the complement.

## 2. A restriction inequality

For any complex $g$ on this period, and $d\mid L$,
$$
 \mathbb E A_{d,b}|g|^2
  \le \frac{\tau(d)}d \sum_\chi (a(\chi),d)|\widehat g(\chi)|^2,            \tag{B.2}
$$
where $(a,d)$ denotes the greatest common divisor and $\tau$ the divisor count.

To see this, condition on $x=b+dz$ with $z$ uniform. Frequencies group according to the character $z\mapsto\chi(dz)$, and different groups are orthogonal. Within a group split further by $v=(a(\chi),d)$. There are at most $\tau(d)$ choices. Each such subcollection contains at most $v$ frequencies. Indeed the conductor of $\chi(d\,\cdot)$ is $a(\chi)/v$, fixed within the group. Hence $a(\chi)$ itself is fixed in the subcollection. Ratios of the characters there have conductor dividing both $d$ and $a(\chi)$, hence dividing $v$. There are exactly $v$ characters of conductor dividing $v$. Cauchy–Schwarz over the subcollections and then inside each one gives (B.2), since $\Pr(x\equiv b\bmod d)=1/d$.

For an arbitrary choice of a residue $b(d)$ at each included $d$ let the sum below run through any subset of divisors $d\mid L$, $d\le D$, $\Omega(d)\le k$. Define
$$
 V_k(m)=\sum_{j=0}^k {m\choose j}.
$$
Summing (B.2) gives
$$
 \sum_d\mathbb E A_{d,b(d)}|g|^2
 \le 2^k(1+\log D)\sum_\chi V_k(\Omega(a(\chi)))|\widehat g(\chi)|^2.      \tag{B.3}
$$
Indeed, $\tau(d)\le2^k$ and
$$
 \sum_d\frac{(a,d)}d\le
 \sum_{\substack{v\mid a\\\Omega(v)\le k}}\varphi(v)
      \sum_{j\le D/v}\frac1{vj}
 \le (1+\log D)V_k(\Omega(a)).
$$
The divisors in question can be formed by choosing at most $k$ of the $\Omega(a)$ prime factors, counted with their positions. The same bound in (B.3), multiplied by $B$, holds for a nonnegative weighted sum of classes whose total weight at each $d$ is at most $B$, by (B.2).

## 3. Weighted tail

Write $P$ for the Fourier projection of $f$ onto $a(\chi)\le R=D^s$, $s\ge1$, and $e=f-P$. It is real by conjugate symmetry. There are absolute $c_1,C_1>0$ such that
$$
 \sum_\chi V_k(\Omega(a(\chi)))|\widehat e(\chi)|^2
 \le C_1\exp\!\big(C_1 k\log(2k)-c_1s\big).                              \tag{B.4}
$$
In fact the first inequality in (B.1) bounds $\sum|\widehat e|^2$ by $Ce^{-cs}$. For the other factor in Cauchy–Schwarz use $V_k(m)\le(1+m)^k$ and
$$
 \sum_\chi \exp\big(c\,\Omega(a(\chi))/(2k)\big)|\widehat f(\chi)|^2
   \ll 1.
$$
This follows by summing the second inequality of (B.1) over successive bands of length $k$, using Parseval in the initial band. The supremum over $m\ge0$ of $(1+m)^{2k}\exp(-cm/(2k))$ is at most $(C'(1+k)^2)^{2k}$ by differentiation. This proves (B.4).

## 4. A relative interval estimate for polynomials

If $h$ is nonnegative with Fourier support in conductors at most $U\ge1$, then on any interval of $H$ integers, or on any $H$-term progression of step coprime to its period,
$$
 \left|\mathbb E_{\rm sample}h-\mathbb E h\right|
         \le \frac{U^3}{H}\mathbb E h .                                  \tag{B.5}
$$
Every coefficient has modulus at most $\mathbb E h$, at most $U^2$ characters occur, and each nonconstant character averages to at most $U/H$ in modulus by deleting full periods.

## 5. An interval theorem at logarithmic accuracy

Fix $B_0\ge1$, $\lambda\ge0$, $A\ge1$. Suppose the number of specified classes at each modulus $d\le D$ is at most $B_0(\log D)^\lambda$. Denote their union by $U$. Then on every interval of $H$ consecutive integers,
$$
 \left|\frac{|U\cap I|}H-\mu(U)\right|\ll_{A,B_0,\lambda}(\log D)^{-A}
 \quad\text{if}\quad
 H\ge D^{C_{A,\lambda} h\log(2h)},\qquad h=1+\log\log D.                 \tag{B.6}
$$

Take $k=\lceil C_2 h\rceil$ with $C_2$ large depending on $A,\lambda$. Terms with $\Omega(d)>k$ have total reciprocal mass, including multiplicity, at most
$$
 B_0(\log D)^\lambda(3/2)^{-k}\prod_{p\le D}(1-3/(2p))^{-1}
 \ll B_0(\log D)^{\lambda+3/2}(3/2)^{-k}.
$$
Here and below we use the classical Mertens upper bound for the reciprocal sum of the primes. Discarding these terms costs $O_{A,B_0,\lambda}((\log D)^{-A})$ both in periodic density and on the interval, since $H\ge D$.

Enumerate the retained terms as $A_i$. Write $f_i$ for the indicator that term $i$ is the **first** true one, $f=\sum_i f_i$, $M=\sum_i A_i$. Use the vector extension of (B.4) given below. Project each $f_i$ at $R=D^s$, $s=C_3 h\log(2h)$, obtaining $P_i$ with error $e_i=f_i-P_i$. Put $g=\sum_i A_i P_i$. Off the union $g$ vanishes. On the union,
$$
 (1-g)^2=\left|\sum_i A_i e_i\right|^2\le M\sum_i|e_i|^2 .
$$
Consequently the bounds
$$
          2g-g^2\le f\le 2g-g^2+M(1-g)^2
$$
have mean gap at most $\mathbb E[M^2\sum_i|e_i|^2]$.

The products of two terms in $M^2$ are empty or single classes at a modulus $d\le D^2$ with $\Omega(d)\le 2k$. For a given lcm $d$, there are at most $\tau(d)^2 B_0^2(\log D)^{2\lambda}$ ordered pairs since both original moduli divide $d$. This is bounded by $2^{4k}B_0^2(\log D)^{2\lambda}$. Apply (B.3) with $D^2,2k$ and this multiplicity to each $e_i$. Then use the vector version of (B.4) with $2k$ in place of $k$ and the original $D$ in $R$. The gap is
$$
 \ll 2^{6k}B_0^2(\log D)^{2\lambda}(1+2\log D)
                 \exp\big(C_1(2k)\log(4k)-c_1s\big)
       \ll_{A,B_0,\lambda} (\log D)^{-A}
$$
by the choice of $C_3$. The bounding polynomials have $L^1$ norm at most one plus this gap. Their conductors are at most $D^3R^2$, by multiplication of characters. As in (B.5), each interval mean differs from its periodic mean by at most $(D^3R^2)^3/H$ times that $L^1$ norm. Taking $C_{A,\lambda}$ in (B.6) sufficiently large proves the claim.

### Verification of the vector extension

For the vector $(f_i)_i$ the first two bounds (B.1) hold with squared coefficients summed over all $i$. Indeed the switching argument of [INTERVAL.md](INTERVAL.md) already finds the **first** satisfied term when it stops. Its tree, encoding and probability bound are unchanged if the output is now the corresponding coordinate unit vector, or zero when no term is true. Impossible terms under pullback are discarded and the relative order of the rest is preserved. The output norm is at most one. For a tree of depth less than $l$, each coordinate has degree less than $l$. Parseval and the Fourier restriction identity apply coordinate by coordinate and can be added, as can the affine character identity. This proves the vector versions of (B) and (B.1) with the same constants. The argument for (B.4) applies to the measure $\sum_i|\widehat f_i(\chi)|^2$ on the characters.

### Consequence for delayed activation

In a system with $O((\log(2d))^\lambda)$ residues per modulus, suppose classes at modulus $d$ are activated permanently from some finite time $N_d$ with
$$
 N_d\ge d^{C h_d\log(2h_d)},\qquad h_d=1+\log\log d
$$
for all sufficiently large $d$, with $C$ sufficiently large in terms of $\lambda$. The union has natural density equal to the limit of finite periodic union densities. For the upper limit on $[1,X]$ keep every class which could activate by $X$. Their maximum modulus $D$ is either bounded or, once it is sufficiently large, $X\ge D^{C h_D\log(2h_D)}$. Use (B.6) with $A=1$. The lower limit contains the periodic contribution of every fixed initial family beyond a finite initial segment.

This implication concerns stronger activation. For the original threshold $n\ge d$ we use the weighted tail with a second projection in [the main proof](SPARSE.md).
