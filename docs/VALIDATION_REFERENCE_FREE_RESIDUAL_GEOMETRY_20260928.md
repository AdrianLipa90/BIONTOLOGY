# Validation — Reference-Free Residual Phase Geometry

Date: 2026-09-28  
Repository: \`AdrianLipa90/BIONTOLOGY\`  
Branch: \`feat/relational-phase-core-v0.2\`

## Status

\[
\boxed{\text{EXACT REFERENCE-FREE RESIDUAL GEOMETRY IMPLEMENTED}}
\]

This receipt separates the arbitrary fixed reference used to define a coupling residual from the intrinsic pairwise geometry of the phase-selected transitions.

## 1. Fixed-reference residual

Let the structural transition at phase tick \(t\) be

\[
A_t.
\]

For a fixed reference transition \(B\),

\[
R_t=A_t-B.
\]

For a different fixed reference \(B'\),

\[
R'_t=A_t-B'.
\]

Therefore

\[
R_t-R_s=A_t-A_s=R'_t-R'_s.
\]

Hence the pairwise squared Frobenius geometry

\[
\boxed{
D^2_{ts}
=
\|R_t-R_s\|_F^2
}
\]

is exactly independent of the fixed reference word.

## 2. Exact behavior quotient

On the declared finite closed validation domain,

\[
D^2_{ts}=0
\iff
R_t=R_s
\iff
A_t=A_s.
\]

Thus zero-distance classes are exactly the structural behavior classes.

The executable profile records:

- the exact squared-distance matrix;
- the phase-tick class assignment;
- the number of distinct classes;
- the behavior period recovered from distance alone.

The resulting period obeys

\[
\boxed{
P_{\rm distance}
=
P_R
=
P_{\rm behavior}.
}
\]

## 3. Lag-distance scalar

Define

\[
d_\ell^2
=
\frac1L
\sum_{t=0}^{L-1}
\|R_t-R_{t+\ell}\|_F^2.
\]

Let

\[
a_\ell
=
\frac1L
\sum_t
\langle R_t,R_{t+\ell}\rangle_F
\]

be the residual phase-kernel autocorrelation.

Exact expansion gives

\[
\boxed{
d_\ell^2
=
2(a_0-a_\ell).
}
\]

Therefore

\[
\boxed{
P_d=P_a=P_R.
}
\]

## 4. Dynamic support without reference/DC

Let

\[
\bar R
=
\frac1L\sum_tR_t
\]

and

\[
\widetilde R_t=R_t-\bar R.
\]

Changing the fixed reference adds one constant matrix to all \(R_t\), so \(\widetilde R_t\) is reference independent.

In exact Fourier coordinates:

\[
\widehat{\widetilde R}_0=0,
\]

while

\[
\widehat{\widetilde R}_k
=
\widehat R_k
\qquad(k\ne0).
\]

Thus

\[
\boxed{
S_{\widetilde R}
=
S_R\setminus\{0\}.
}
\]

This is the exact reference-free dynamic harmonic support.

## 5. Lag-distance support

For non-zero Fourier index \(k\),

\[
\widehat{d^2}_k
=
-2\widehat a_k
=
-\frac{2}{L}
\|\widehat R_k\|_F^2.
\]

Therefore

\[
k\ne0:
\qquad
\widehat{d^2}_k\ne0
\iff
\widehat R_k\ne0.
\]

For every nonconstant residual orbit, the DC term of \(d_\ell^2\) is positive.

Hence

\[
\boxed{
S_{d^2}
=
\{0\}
\cup
\left(S_R\setminus\{0\}\right)
}
\]

for nonconstant behavior.

For constant behavior,

\[
d_\ell^2\equiv0.
\]

## 6. Exact centered Gram

Classical exact double-centering gives

\[
H
=
I-\frac1L\mathbf1\mathbf1^T,
\]

and

\[
\boxed{
B
=
-\frac12HD^2H.
}
\]

This equals the Gram matrix of the centered vectorized residuals

\[
\operatorname{vec}(R_t-\bar R).
\]

The implementation checks:

- exact symmetry;
- exact zero row sums;
- non-negative squared radii;
- exact rank over \(\mathbb Q\).

The original pairwise distances reconstruct from \(B\) exactly:

\[
\boxed{
D^2_{ts}
=
B_{tt}+B_{ss}-2B_{ts}.
}
\]

## 7. Reconstruction class

The squared-distance matrix determines the labelled residual point configuration up to:

1. one common translation in vectorized residual space;
2. one common orthogonal transformation of that vectorized space.

This is the standard finite Euclidean distance-geometry ambiguity.

It is broader than the left/right matrix-frame ambiguity of the matrix-valued relational Gram.

## 8. Two-class orientation control

For the six-clock two-class control:

\[
D^2_{ts}
=
\begin{cases}
0,&t\equiv s\pmod2,\\
6,&t\not\equiv s\pmod2.
\end{cases}
\]

The exact tick classes are

\[
\boxed{
(0,1,0,1,0,1).
}
\]

The behavior period is

\[
\boxed{
2.
}
\]

The lag-distance scalar is

\[
\boxed{
(0,6,0,6,0,6).
}
\]

The centered Gram is

\[
B_{ts}
=
\begin{cases}
3/2,&t\equiv s\pmod2,\\
-3/2,&t\not\equiv s\pmod2.
\end{cases}
\]

Therefore

\[
\boxed{
\operatorname{rank}B=1.
}
\]

Every phase point has squared radius

\[
\boxed{
3/2.
}
\]

By contrast, the raw residual relational Gram has exact rank \(2\).

Thus the reference-free affine behavior geometry is strictly lower-dimensional than the raw residual span in this control.

## 9. Three-class scalar control

For the one-dimensional period-three residual orbit

\[
R=(0,1,2),
\]

the centered configuration is

\[
(-1,0,1),
\]

with exact centered Gram

\[
\boxed{
\begin{pmatrix}
1&0&-1\\
0&0&0\\
-1&0&1
\end{pmatrix}.
}
\]

Its affine rank is \(1\), and the squared radii are

\[
(1,0,1).
\]

The exact lag-distance is

\[
(0,2,2),
\]

with period \(3\).

## 10. Finite falsification sweep

Every scalar sequence over

\[
\{-1,0,1\}
\]

on clocks

\[
1\le L\le8
\]

was independently checked for:

- centered support equals residual support with only \(k=0\) removed;
- lag-distance support equals DC plus all non-zero residual harmonics for nonconstant sequences;
- lag-distance period equals residual minimal period.

All

\[
\boxed{9840/9840}
\]

cases passed.

The sweep is corroborative; the Fourier identities above provide the general finite derivation.

## 11. Current branch test state

At this snapshot, \`tests/test_cymatics.py\` contains

\[
\boxed{74\text{ tests}}.
\]

The exact full current-checkout pytest remains infrastructure-open because ordinary repository transport is not available inside the execution container. GitHub Actions are not used.

## 12. Boundary

Established:

- fixed-reference independence of pairwise residual geometry;
- exact behavior quotient from zero distance;
- exact dynamic support after DC removal;
- exact lag-distance period/support law;
- exact centered Gram and affine rank.

Not established:

- a physical metric;
- physical state-space distance;
- a spacetime geometry;
- a physical gauge symmetry.

The validated object is a finite relational geometry of phase-selected transition behavior.
