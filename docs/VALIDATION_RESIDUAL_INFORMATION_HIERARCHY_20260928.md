# Validation — Residual Information Hierarchy

Date: 2026-09-28  
Repository: \`AdrianLipa90/BIONTOLOGY\`  
Branch: \`feat/relational-phase-core-v0.2\`

## Status

\[
\boxed{\text{EXACT RESIDUAL INFORMATION HIERARCHY IMPLEMENTED}}
\]

The current cymatics layer now distinguishes several levels of information extracted from the same directed residual sequence

\[
R_t.
\]

The levels are related exactly, but they have different invariance groups and different information loss.

## 1. Complete matrix-valued relational Gram

Let

\[
W=[R_0\ R_1\ \cdots\ R_{L-1}].
\]

The strongest implemented relational object is

\[
\boxed{
\mathcal G_R=W^TW,
}
\]

whose \((t,s)\) block is

\[
R_t^TR_s.
\]

It contains:

- every instantaneous Gram \(R_t^TR_t\);
- every lagged cross-response \(R_t^TR_{t+\ell}\);
- every symmetric lag tensor;
- every antisymmetric orientation tensor.

It is complete for the labelled residual family modulo one common left orthogonal frame.

## 2. Frobenius phase kernel

Taking the trace of each state block gives

\[
\boxed{
\kappa_{ts}
=
\operatorname{Tr}(R_t^TR_s)
=
\langle R_t,R_s\rangle_F.
}
\]

This is the Gram matrix of the vectorized residuals.

Therefore it determines the labelled vectorized residual configuration modulo one common orthogonal transform in

\[
\mathbb R^{d^2}.
\]

This is a larger invariance group than the common-left \(O(d)\) ambiguity of the matrix-valued relational Gram.

The implementation verifies exactly that

\[
\kappa_{ts}
=
\operatorname{Tr}\big((\mathcal G_R)_{ts}\big).
\]

## 3. Reference-free pairwise distance

From the phase kernel,

\[
\boxed{
D^2_{ts}
=
\kappa_{tt}
+
\kappa_{ss}
-
2\kappa_{ts}.
}
\]

Because

\[
R_t-R_s=A_t-A_s,
\]

this matrix is independent of the fixed reference transition.

The zero-distance classes are exactly the behavior classes.

Thus

\[
\boxed{
P_{\rm distance}
=
P_R
=
P_{\rm behavior}.
}
\]

## 4. Centered reference-free Gram

Double-centering gives

\[
H
=
I-\frac1L\mathbf1\mathbf1^T,
\]

\[
\boxed{
B
=
-\frac12HD^2H.
}
\]

This is the Gram matrix of

\[
\operatorname{vec}(R_t-\bar R).
\]

It is therefore complete for the labelled residual point cloud modulo:

- one common translation;
- one common orthogonal transform in vectorized residual space.

Its exact rank is the affine dimension of the residual phase orbit.

## 5. Lag autocorrelation

Cyclic diagonal averaging of the full phase kernel gives

\[
\boxed{
a_\ell
=
\frac1L
\sum_t
\kappa_{t,t+\ell}.
}
\]

Finite Wiener–Khinchin gives

\[
\boxed{
\widehat a_k
=
\frac1L
\|\widehat R_k\|_F^2.
}
\]

Therefore

\[
\boxed{
S_a=S_R,
\qquad
P_a=P_R.
}
\]

So \(a_\ell\) is a compact exact support/period invariant.

It is not a complete orbit invariant.

## 6. Homometric no-go

The exact six-clock scalar sequences

\[
x=(-1,-1,0,0,0,1)
\]

and

\[
y=(-1,0,-1,0,1,0)
\]

have identical lag autocorrelation

\[
\boxed{
a_\ell
=
\left(
\frac12,
0,
-\frac16,
0,
-\frac16,
0
\right),
}
\]

the same minimal period and the same harmonic support.

Yet they are not related by:

- cyclic shift;
- reversal;
- global sign.

Their full phase kernels differ, and their reference-free distance matrices differ.

Thus lag autocorrelation preserves power/support but loses Fourier phase / labelled geometry.

## 7. Lag distance

The reference-free lag-distance scalar is

\[
d_\ell^2
=
\frac1L
\sum_t
\|R_t-R_{t+\ell}\|_F^2.
\]

Exactly,

\[
\boxed{
d_\ell^2
=
2(a_0-a_\ell).
}
\]

Hence

\[
\boxed{
P_d=P_R.
}
\]

For nonconstant behavior,

\[
\boxed{
S_{d^2}
=
\{0\}
\cup
\left(S_R\setminus\{0\}\right).
}
\]

It retains every dynamic non-zero harmonic while discarding dependence on the absolute reference.

## 8. Centered dynamic support

With

\[
\widetilde R_t=R_t-\bar R,
\]

the exact support is

\[
\boxed{
S_{\widetilde R}
=
S_R\setminus\{0\}.
}
\]

Thus the reference-free dynamic content is precisely the non-zero harmonic sector of the directed residual.

For a nonconstant orbit its minimal period remains

\[
P_R.
\]

## 9. Lagged orientation family

For non-zero lag \(\ell\),

\[
\Omega_t^{(\ell)}
=
\frac12
\left(
R_t^TR_{t+\ell}
-
R_{t+\ell}^TR_t
\right).
\]

This is orientation-sensitive but not complete.

Its lag-family period obeys only

\[
\boxed{
P_{\Omega,\mathrm{lag}}
\mid
P_R.
}
\]

A one-dimensional period-three residual has zero orientation tensor at every lag, proving strict compression is possible.

## 10. Exact information flow

The implemented deterministic information flow is

\[
\boxed{
\{R_t\}
\longrightarrow
\mathcal G_R
\longrightarrow
\kappa
\longrightarrow
\begin{cases}
D^2\\
a_\ell
\end{cases}
}
\]

with

\[
D^2
\longrightarrow
\begin{cases}
B_{\rm centered}\\
d_\ell^2
\end{cases}.
\]

Additional tensor projections are obtained from off-diagonal blocks of \(\mathcal G_R\):

\[
R_t^TR_{t+\ell}
\longrightarrow
\begin{cases}
S_t^{(\ell)}\\
\Omega_t^{(\ell)}.
\end{cases}
\]

Every arrow is explicitly classified by its quotient/information loss.

## 11. Cross-validation report

The executable

\`ResidualInformationHierarchyReport\`

rebuilds the complete hierarchy from one residual profile and checks:

1. phase kernel equals traces of relational-Gram blocks;
2. squared distance reconstructs from the phase kernel;
3. centered distance Gram equals the centered phase kernel;
4. lag-autocorrelation period equals \(P_R\);
5. distance behavior period equals \(P_R\);
6. lag-distance period equals \(P_R\);
7. relational-Gram rank does not exceed \(d\);
8. phase-kernel rank does not exceed \(d^2\);
9. centered affine rank does not exceed uncentered kernel rank;
10. lag-orientation family period divides \(P_R\).

Representative exact controls cover:

- the three-state orientation-loss carrier;
- the one-dimensional period-three orientation-degenerate control;
- a single-tick clock with no lag layer.

## 12. Exact rank hierarchy in the orientation control

For the declared three-state two-class orientation control:

\[
\operatorname{rank}\mathcal G_R=2,
\]

\[
\operatorname{rank}\kappa=2,
\]

while

\[
\boxed{
\operatorname{rank}B_{\rm centered}=1.
}
\]

The drop from \(2\) to \(1\) is the removal of the arbitrary residual translation/reference direction.

## 13. Falsification sweeps

Independent finite sweeps over all scalar sequences in

\[
\{-1,0,1\}
\]

for clocks

\[
1\le L\le8
\]

checked the period/support identities.

All

\[
\boxed{9840/9840}
\]

cases passed for:

- autocorrelation period equality;
- centered-support DC removal;
- lag-distance period equality;
- lag-distance support rule.

The exhaustive sweep is corroborative; the finite Fourier derivations establish the general identities.

## 14. Current branch snapshot

At this snapshot,

\`tests/test_cymatics.py\`

contains

\[
\boxed{78\text{ tests}}.
\]

The current execution environment still cannot obtain a full exact GitHub checkout through ordinary repository transport, so no full-current \`pytest\` or whole-branch regression PASS is claimed.

GitHub Actions are not used.

## 15. Boundary

These objects are finite algebraic/Euclidean invariants of a declared operator representation.

They are not automatically:

- physical distances;
- physical correlations;
- quantum observables;
- gauge fields;
- causal kernels;
- spacetime geometry.

Their purpose is to make information loss and invariance explicit before any physical binding is attempted.
