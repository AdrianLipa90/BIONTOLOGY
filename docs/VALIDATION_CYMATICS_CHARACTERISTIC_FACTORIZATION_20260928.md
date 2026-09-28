# Validation — Cymatic Characteristic Factorization and Spectral Gap

Date: 2026-09-28  
Repository: \`AdrianLipa90/BIONTOLOGY\`  
Branch: \`feat/relational-phase-core-v0.2\`

## Scope

This receipt continues the exact \(S_3\) × Fourier × refinement decomposition for the declared synthetic ARPL-30 carrier.

The result is a finite representation theorem. It does not assign a physical carrier to the spectrum.

## 1. Protected trivial-sector factor

For the state-trivial sector,

\[
E_k^{\rm triv}
=
\beta\lambda_k+\gamma d_k,
\]

where

\[
\lambda_k
=
4\sin^2\left(\frac{\pi k}{30}\right),
\]

and, for the \(6\to30\) refinement boundary,

\[
d_k
=
\begin{cases}
0,&5\mid k,\\
1,&5\nmid k.
\end{cases}
\]

Since

\[
\lambda_{30-k}=\lambda_k
\]

and

\[
d_{30-k}=d_k,
\]

the trivial-sector characteristic polynomial factors as

\[
\boxed{
\chi_{\rm triv}(z)
=
(z-E_0^{\rm triv})
(z-E_{15}^{\rm triv})
\prod_{k=1}^{14}
(z-E_k^{\rm triv})^2.
}
\]

Its degree is

\[
1+1+2\cdot14=30.
\]

## 2. Standard-sector quadratic factors

For \(k=0,\ldots,14\), define

\[
a_k
=
3\alpha
+
\beta\lambda_k
+
\gamma d_k
+
\frac{3\eta}{2},
\]

\[
b_k
=
3\alpha
+
\beta(4-\lambda_k)
+
\gamma d_k
+
\frac{3\eta}{2},
\]

and

\[
q_k(z)
=
\det(zI_2-B_k)
=
(z-a_k)(z-b_k)
-
\frac{9\eta^2}{4}.
\]

The standard state irrep has dimension two, so every Fourier-pair block contributes \(q_k(z)^2\).

For \(k=1,\ldots,7\),

\[
\lambda_{15-k}=4-\lambda_k,
\qquad
d_{15-k}=d_k.
\]

Thus \(B_{15-k}\) is obtained from \(B_k\) by swapping its two diagonal entries and therefore

\[
q_{15-k}(z)=q_k(z).
\]

Hence

\[
\boxed{
\chi_{\rm std}(z)
=
q_0(z)^2
\prod_{k=1}^{7}
q_k(z)^4.
}
\]

Its degree is

\[
2\cdot2
+
7\cdot2\cdot4
=
60.
\]

## 3. Full characteristic polynomial

The exact \(90\)-dimensional characteristic polynomial is

\[
\boxed{
\chi_{\mathcal C}(z)
=
\chi_{\rm triv}(z)
\chi_{\rm std}(z).
}
\]

Therefore the determinant problem is reduced from one \(90\times90\) determinant to:

- 16 scalar trivial-sector factors;
- one quadratic standard factor with exponent \(2\);
- seven quadratic standard factors with exponent \(4\).

This factorization follows from the invariant-sector decomposition and does not require a dense eigensolve.

## 4. Unit-coefficient kernel

Set

\[
\alpha=\beta=\gamma=\eta=1.
\]

In the trivial sector,

\[
E_k^{\rm triv}
=
\lambda_k+d_k.
\]

Since both terms are non-negative, a zero mode requires

\[
\lambda_k=0
\]

and

\[
d_k=0.
\]

On the 30-clock,

\[
\lambda_k=0
\iff
k=0.
\]

Therefore the trivial sector has exactly one zero mode.

In the standard sector,

\[
E_{k,-}
=
6.5+d_k
-
\sqrt{
4\cos^2\left(\frac{\pi k}{15}\right)
+
2.25
}.
\]

Because

\[
\cos^2\left(\frac{\pi k}{15}\right)\le1,
\]

\[
\sqrt{
4\cos^2\left(\frac{\pi k}{15}\right)
+
2.25
}
\le
2.5.
\]

Hence

\[
E_{k,-}
\ge
4+d_k
\ge
4.
\]

The standard sector contains no zero mode. Thus

\[
\boxed{
\dim\ker\mathcal C=1.
}
\]

## 5. Exact unit-coefficient spectral gap

Among coarse-compatible trivial modes \(5\mid k\),

\[
k\in\{0,5,10,15,20,25\},
\]

the phase-Laplacian eigenvalues are

\[
0,1,3,4,3,1.
\]

Therefore the smallest positive trivial-sector eigenvalue is

\[
1,
\]

at

\[
k=5,\ 25.
\]

Every refinement-detail trivial mode has

\[
d_k=1
\]

and \(\lambda_k>0\), so its eigenvalue is strictly larger than \(1\).

Every standard-sector eigenvalue is at least \(4\) by Section 4.

Therefore the full composite operator has exact spectral gap

\[
\boxed{
\operatorname{gap}(\mathcal C)=1,
}
\]

with first-positive-level multiplicity

\[
\boxed{2}.
\]

## 6. Exact \(E=4\) overlap

The trivial parity character \(k=15\) has

\[
E_{15}^{\rm triv}=4.
\]

The \(k=0\) standard block has lower eigenvalue

\[
E_{0,-}=4
\]

with state-standard multiplicity \(2\).

Therefore the full eigenvalue \(4\) has at least, and for this finite unit-coefficient fixture exactly, multiplicity

\[
\boxed{3}.
\]

## 7. Finite multiplicity cross-check

The branch test

\`test_arpl30_unit_block_spectrum_has_exact_gap_and_expected_multiplicities\`

assembles the full 90 eigenvalue entries from the closed-form trivial and standard blocks and checks:

- total dimension \(90\);
- nullity \(1\);
- spectral gap \(1\);
- gap multiplicity \(2\);
- \(E=4\) multiplicity \(3\);
- minimum standard-sector eigenvalue \(4\);
- 31 numerical eigenvalue clusters at \(10^{-10}\) tolerance.

An independent symbolic algebraic comparison of the finite closed-form values found the same 31 distinct values and no cross-sector equality other than \(E=4\).

The 31-count is recorded as a finite symbolic/numerical cross-check; the characteristic factorization, nullity, and gap statements above do not depend on that distinctness count.

## 8. Boundary

These are spectral facts of one declared finite synthetic representation.

They do not establish:

- a physical energy spectrum;
- a particle spectrum;
- physical mass gaps;
- a physical Hamiltonian;
- a new physical interaction.

The term “spectral gap” here means the smallest positive eigenvalue of the declared finite PSD cymatic matrix.
