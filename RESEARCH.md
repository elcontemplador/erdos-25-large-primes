# Research record

31 December 2026. Partial result for [problem 25](https://erdosproblemaday.com/problem/25). The [README](README.md) records the references, provenance, scope and commands to reproduce the finite checks.

## Route

* A preliminary second moment for first hits constrained the residue on a fixed old period when the allowed quotients have bounded reciprocal mass. This did not control all quotients or residues depending on the remaining factors. That preliminary argument is unnecessary for this paper.
* Applying the existing long-interval estimate after projecting onto large prime supports gave a candidate with $\theta<1/4$. Counting the supports of nonvanishing mixed differences avoided a factor equal to the number of large moduli.
* The affine bit embedding and a switching argument reduced the exponent of the sufficient interval length from a cube of a logarithm to a square. With the preceding projection this gave $\theta<1/3$.
* The proof here replaces the mixed-difference count. It measures the error only where a witness class is present. The restriction inequality, a second Fourier tail for the number of prime factors and orthogonality in the large coordinates give $\theta<1/2$. The same bounds give a separate interval estimate for sparse lists.
* Adversarial checks covered the switching encoding, the two tails, the weighted restriction, the vector version, the two projections, the truncation and the example. The example was clarified to project away the two **sets** of large prime coordinates. All tests are reproducible without a solver.

## Limits and next step

No unconditional unrestricted logarithmic density is proved. Two losses remain. In the endpoint terms the estimate uses all allowed small parts and all large products in the short logarithmic range near the sample length. For $\lambda=0$ it is no longer small at $\theta=1/2$. In the interior terms the factor $2^r$ requires a fixed bound on the number of large primes. A possible next test is to separate the contributions of different conductor sizes in logarithmic averages, so that a large conductor close to the sampling scale is charged only on the short range where it matters. Any such argument must also control terms from smaller conductors without paying the full divisor count.
