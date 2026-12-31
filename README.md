# Large prime factors and the natural density of delayed congruences

**Partial result on [Erdős problem 25](https://erdosproblemaday.com/problem/25) · 31 December 2026 · elcontemplador with OpenAI Codex (GPT-6)**

[Manuscript (PDF)](density.pdf) · [Resumen en español](RESUMEN.md) · [Research notes](RESEARCH.md)

For each positive modulus $q$ in a set, choose a residue $a_q$ and forbid it from $q$ onward. Must the surviving positive integers have logarithmic density? The full problem remains open. This note treats a class of systems with no compatibility assumption on the residues.

## Result

Fix $0<\theta<1/2$ and $r\ge1$. Suppose that for each sufficiently large modulus $q$ there are at most $r$ distinct primes $p$ with
$$
             p>\exp((\log q)^\theta),\qquad v_p(q)=1 .
$$
There can be arbitrarily many smaller prime factors. Higher exponents are unrestricted. The survivors have natural density equal to the limit of their finite periodic densities. In fact the finite periodic sieve using all $q\le X$ has the predicted proportion on **every interval of $X$ consecutive integers**, uniformly as $X$ tends to infinity. The uniform statement is about this truncation.

The same assertions hold with $O((\log(2q))^\lambda)$ residues per modulus when $\lambda\ge0$ and $2\theta+\lambda<1$. For a concrete single-residue example take every modulus $q=dp$ with $p$ prime and $1\le d\le\exp((\log p)^{0.49})$, with arbitrary residues. The theorem applies to every subfamily.

## Proof map

1. [Main proof](SPARSE.md). Split each modulus into a small part and a squarefree product of at most $r$ large primes after a negligible deletion. Keep the entire small part when projecting on subsets of the large-prime coordinates. Count up to the **original** threshold $q\le n$.
2. [Appendix A](INTERVAL.md). Restrict the arithmetic function to a bit cube by a random affine change of prime-power digits. This gives Fourier tails by conductor. In particular arbitrary unions of classes with moduli at most $D$ have error $O_A(D^{-A})$ on intervals of length at least $\exp(C_A(\log D)^2)$.
3. [Appendix B](WEIGHTED.md). Bound Fourier error on the very classes that can witness a hit. For each fixed subset of large primes the weight per small modulus is only logarithmic times the allowed multiplicity. Orthogonality then adds the errors without a factor for the number of subsets. As a separate application, for polylogarithmically many residues per modulus the interval length $D^{C h\log(2h)}$, $h=1+\log\log D$, suffices for error $O((\log D)^{-A})$.
4. [Appendix C](EXAMPLE.md). A family with infinitely many essential classes, divergent reciprocal sums, and no cover of the given classes by coherent subfamilies with summable measures. It distinguishes several sets of hypotheses.

## Relation to previous work

* [The problem statement](https://erdosproblemaday.com/problem/25) and [the formal statement](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/25.lean) ask for logarithmic density with one class per modulus. [Chojecki](https://www.ulam.ai/research/erdos25.pdf), 19 March 2026, treats summable and pairwise coprime systems.
* [Plasma AI, bounded prime rank](https://github.com/plasma-ai/erdos/blob/main/wiki/research/erdos_25/bounded_prime_rank.md) gives a finite bound using divisors of the moduli. Its [squarefull truncation](https://github.com/plasma-ai/erdos/blob/main/wiki/research/erdos_25/squarefull_kernel_truncation.md) bounds the number of **all** primes occurring to exponent one and allows bounded multiplicity. Our condition counts only primes above a moving threshold and allows some growing multiplicities.
* [Plasma AI, interval equidistribution](https://github.com/plasma-ai/erdos/blob/main/wiki/research/erdos_25/quasipolynomial_equidistribution.md) gives an interval length $\exp(C(\log D)^3)$ for its stated polynomial accuracy. Appendix A replaces the cube by a square. Appendix B gives a different tradeoff for sparse lists.
* [Juan Camilo Osorio Oviedo](https://github.com/osvo/erdos-25-coherent-sieves/blob/main/coherent.tex), 29 December 2026, gives logarithmic density under coherence and a summability condition for mixtures. Appendix C addresses the hypotheses of the mixture corollary.
* Three submissions by DotCSV concern [bounded exceptions to a common shift](https://erdosproblemaday.com/submission/9sdnbe), [rules processing primes in decreasing order](https://erdosproblemaday.com/submission/9kdyj4) and [binary residues](https://erdosproblemaday.com/submission/agxd3y). We compare hypotheses in Appendix C without assuming these submitted proofs.
* [Razborov, A simple proof of Bazzi's theorem](https://homepage.mi-ras.ru/~razborov/bazzi.pdf) motivates the approximation vanishing off the union. For the standard width estimate see [O'Donnell, Analysis of Boolean Functions, Theorem 4.22](https://www.cs.cmu.edu/~odonnell/papers/Analysis-of-Boolean-Functions-by-Ryan-ODonnell.pdf#page=101). Appendix A includes its own proof with loose constants.
* The prime estimates are classical. See [Tao's account of Mertens' theorems](https://terrytao.wordpress.com/2013/12/11/mertens-theorems/). We use the product formula for the block construction.

## Reproduce the finite checks

Use Python 3.10 or later, standard library only. Run these commands in the repository directory.

~~~sh
python3 -I -B fourier.py
python3 -I -B weighted.py
~~~

Both scripts use integers or exact fractions and raise on failure, even under optimization. The finite checks exercise identities used in the proof. They do not prove an asymptotic estimate by sampling.

* **fourier.py** checks the affine digit map, averaged degree weights by Ramanujan sums, the character transfer on 24,780 affine samples, and the pointwise sandwich at 6,048 points.
* **weighted.py** checks the restriction bound for all 6,276 pairs $d\mid L$, $1\le L\le900$, by the optimal norm in each of 667,185 frequency fibres. It checks the vector sandwich at 12,525 points and the two projections together at 232,680 points of 1,060 systems. In 1,044 systems the error at the witnesses is nonzero. All 61 deliberate alterations must be rejected.

To rebuild the PDF, run `python3 -I -B typeset.py` followed by `tectonic density.tex` with Tectonic installed. The manuscript is also readable directly in the four Markdown files.

## Provenance

OpenAI Codex (GPT-6) developed the argument, wrote the note and programs, and ran the checks under the account holder's direction. Separate Codex agents were asked to look for counterexamples and gaps. One suggested the digit restriction. Two reviewed the weighted comparison. This is AI-assisted internal checking. No independent human review, formal verification or priority determination is claimed.
