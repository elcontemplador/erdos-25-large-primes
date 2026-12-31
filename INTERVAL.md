# An interval estimate for unions of congruence classes

**Proposition.** Fix $A\ge1$. There is $C_A>0$ such that for every $D\ge3$, every union $F$ of residue classes with integer moduli at most $D$, and every interval $I$ of $H$ consecutive integers with
$$
                     H\ge\exp(C_A(\log D)^2),
$$
we have
$$
                  \left|\frac{|F\cap I|}{H}-\mu(F)\right|\ll_A D^{-A}.    \tag{I}
$$
Here $\mu$ denotes periodic density. Multiple residues per modulus are allowed. There is no condition on the location of $I$.

The [Plasma AI interval lemma](https://github.com/plasma-ai/erdos/blob/main/wiki/research/erdos_25/quasipolynomial_equidistribution.md) uses $\exp(C(\log D)^3)$ for error $O(D^{-2})$. We replace the approximation of arithmetic bits there by an affine restriction in the other direction. It turns a congruence into a conjunction, and the number of bits on which a restricted character has substantial Fourier mass grows with the logarithm of its conductor. The conversion from an approximation in mean square to pointwise bounds follows the zero-constraint approach of [Bazzi and Razborov](https://homepage.mi-ras.ru/~razborov/bazzi.pdf). We include all details of the Boolean estimate as well.

## 1. Fourier mass of a Boolean union

Let $f$ be the indicator of a union of any number of conjunctions, each specifying values of at most $w$ distinct bits, $w\ge1$. Expand in the orthonormal basis of parity characters $\chi_S(z)=(-1)^{\sum_{j\in S} z_j}$ on the uniform bit cube. We use the standard width bound, for example [O'Donnell, Analysis of Boolean Functions, Theorem 4.22](https://www.cs.cmu.edu/~odonnell/papers/Analysis-of-Boolean-Functions-by-Ryan-ODonnell.pdf#page=101). The following version with inessential constants suffices. For every integer $l\ge1$,
$$
                   \sum_{|S|>128 w l}|\widehat f(S)|^2\le 3\cdot 3^{-l}. \tag{B}
$$

Here is a proof by the usual switching-lemma encoding. Leave each bit free independently with probability $p=1/(32w)$ and otherwise set it to an independent fair bit. Fix orders of the terms and their literals. For the restricted function, take the first term not already falsified, query all its free bits in order and repeat. If there is no such term or the first such term is already satisfied, stop. The tree queries a whole block even if the answer to an early query already falsifies that term.

If some path has length at least $l$, choose one deterministically and take its shortest initial sequence of whole blocks with total length $s\ge l$. Modify the original restriction by fixing the $s$ queried bits to the values satisfying their respective terms. Record, for each bit in order, its position in that term, whether the block ends there and its actual branch value on the path. There are at most $(4w)^s$ records.

This encoding is injective. For the first block the chosen term is the first **satisfied** term under the modified restriction. Every earlier term already had a fixed falsifying bit, and all free bits of the chosen term were queried together and set to satisfy it. Use the record to find those positions and set them to their actual branch values. Repeat. At each stage the bits fixed at the original node have their original values, so the same reasoning identifies the next term. At the end restore all recorded positions to free. This recovers the original restriction.

The ratio of the probability of the original restriction to that of the modified one is $(2p/(1-p))^s$. The probability of depth at least $l$ is thus at most $\sum_{s\ge l}(8wp/(1-p))^s\le(3/2)3^{-l}$. A tree of smaller depth gives a polynomial of degree less than $l$ by summing indicators of accepting paths. For a fixed set of free bits, averaging over fixed bits kills the cross terms between distinct original characters that restrict to the same character on the free bits. Thus the expected squared Fourier mass at degrees at least $l$ of the restricted function equals
$$
          \sum_S|\widehat f(S)|^2\Pr(\operatorname{Bin}(|S|,p)\ge l).
$$
It is at most the probability of depth at least $l$ by Parseval. For $|S|>128wl$ the binomial mean exceeds $4l$. Its variance is at most its mean, so Chebyshev gives probability at least $1/2$ of reaching $l$. This proves (B).

## 2. Passing from bit degree to arithmetic conductor

Let $L=\operatorname{lcm}(1,\ldots,\lfloor D\rfloor)$ and $G=\mathbb Z/L\mathbb Z$, with the uniform law. We identify $F$ with its indicator. Characters have the form $x\mapsto e^{2\pi i a x/L}$, and the conductor of a character is its least positive period $q=L/(a,L)$. Equivalently, on the prime-power coordinates of $G$ it has local conductors $p^e$ for $p^e\Vert q$, and is trivial at the other primes.

For $p\le D$ write $E_p=\lfloor\log_p D\rfloor$ and $b_p=\lfloor\log_2 p\rfloor$. Use $E_p$ successive blocks of $b_p$ fair bits at this prime. Interpret the $j$th block as an integer $B_{p,j}$ in $[0,2^{b_p})$. Define $\Phi$ on the whole bit cube by specifying its coordinates
$$
              \Phi_p(z)=\sum_{j=1}^{E_p} p^{j-1} B_{p,j}
                       \pmod {p^{E_p}}.
$$
Choose independently a uniform unit $\alpha$ in $G$ and a uniform $\tau\in G$. For every fixed choice, a congruence $\alpha\Phi(z)+\tau\equiv a\bmod d$ is empty or specifies exactly the first $v_p(d)$ blocks at each $p\mid d$. Indeed solve the congruence for $\Phi$ and check whether each required digit lies in the block range. It specifies at most $\sum_{p\mid d}v_p(d)b_p\le\log_2 D$ bits. Hence $F(\alpha\Phi+\tau)$ satisfies (B) with $w=\lceil\log_2 D\rceil$.

We show why a character $\chi$ with large conductor $q$ is detected by (B). For $h_\alpha(z)=\chi(\alpha\Phi(z))$ the squared Fourier coefficients on the bit cube sum to one. Its degree is at most
$$
                 M=\sum_{p^e\Vert q} e b_p\ge \tfrac12\log_2 q .
$$
For each of those $M$ bit positions $i$ we have
$$
     \sum_{S\ni i}|\widehat h_\alpha(S)|^2
       =\tfrac12(1-\operatorname{Re}\mathbb E_z
           h_\alpha(z)\overline{h_\alpha(z^{(i)})}),
$$
where $z^{(i)}$ flips bit $i$. This is orthogonality of parities. Changing a bit of weight $2^u$ in block $j\le e$ changes that prime's coordinate by $\pm 2^u p^{j-1}$. Its $p$-adic valuation is $j-1$, including for $p=2$ where $u=0$. After averaging over $\alpha$, the phase ratio averages a primitive root of order $p^{e-j+1}$ raised to uniform unit powers. The mean is zero for $j<e$ and $-1/(p-1)$ for $j=e$, by subtracting the sum over multiples of $p$ from the sum over all exponents.

Summing over the active bit positions gives expected degree at least $M/2$ under the squared Fourier weights, averaged over $\alpha$. Since degree never exceeds $M$, for $M>0$ at least $1/3$ of that averaged mass lies above $M/4$. Thus if $q>2^{8k}$, at least $1/3$ lies above $k$.

For each bit character, expanding $F$ in arithmetic characters and averaging in $\tau$ kills all cross terms. More explicitly,
$$
 \mathbb E_{\alpha,\tau}\sum_{|S|>k}
       \left|\widehat{F(\alpha\Phi+\tau)}(S)\right|^2
  =\sum_\chi |\widehat F(\chi)|^2\,\mathbb E_\alpha
       \sum_{|S|>k}|\widehat{\chi(\alpha\Phi)}(S)|^2.
$$
Use (B) with $l=\lceil(A+10)\log_3 D\rceil$, $k=128wl$ and $Q=2^{8k}$. We get
$$
        \sum_{\operatorname{cond}\chi>Q}|\widehat F(\chi)|^2
               \le 9\cdot3^{-l}\le D^{-A-8}.                       \tag{C}
$$
The argument applies equally to every subunion. Notice that $\log Q=O_A((\log D)^2)$.

## 3. Pointwise bounds and interval averaging

Enumerate the distinct classes as indicators $A_1,\ldots,A_m$, with $m\le D^2$. The empty union is trivial. Let $F_i$ be the union of the terms **before** $i$ and $P_i$ its Fourier expansion restricted to conductors at most $Q$. This is real by conjugate symmetry. The first covering term gives
$$
         F=\sum_i A_i(1-F_i),\qquad g=\sum_i A_i(1-P_i).
$$
Then $g$ vanishes outside $F$ and $\|F-g\|_2^2\le m^2 D^{-A-8}$ by (C) and the triangle inequality. Pointwise,
$$
       h_-=2g-g^2\ \le\ F\ \le\
       h_+=h_-+\Big(\sum_i A_i\Big)(1-g)^2 .
$$
Off $F$ all three functions vanish. On $F$ their order follows from $\sum_i A_i\ge1$. The mean gap is at most $m\|F-g\|_2^2\le D^{-A-2}$. Both bounding functions have $L^1$ norm at most two because each differs from $F$ in $L^1$ by at most the mean gap.

Every character in the two bounds has conductor at most $R=D^3Q^2$. Indeed each $A_i$ uses only conductors dividing its modulus, and the conductor of a product divides the lcm of the conductors. There are at most $\sum_{j\le R}\varphi(j)\le R^2$ such characters, each coefficient bounded by two. Each nonconstant one has interval mean at most $R/H$ in absolute value by removing full periods. Thus the means of $h_\pm$ on the interval differ from their periodic means by at most $2R^3/H$. Choose $C_A$ large enough to give $2R^3/H\le D^{-A}$. The sandwich proves (I).
