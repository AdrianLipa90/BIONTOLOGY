# Validation — ARPL-30 Cymatic Spectrum and Refinement

Date: 2026-09-28  
Repository: \`AdrianLipa90/BIONTOLOGY\`  
Branch: \`feat/relational-phase-core-v0.2\`

## Scope

This receipt validates the first finite spectral/refinement experiment built on the canonical three-channel ARPL clock

\[
(e_5,e_7,e_{11})=(2,3,5),
\qquad
(\rho_5,\rho_7,\rho_{11})=(1,1,2),
\]

with exact weights

\[
(w_5,w_7,w_{11})
=
\left(
2,\frac43,\frac87
\right),
\]

and common clock

\[
L=\operatorname{lcm}(2,3,5)=30.
\]

The experiment separates a domain-neutral ARPL phase/refinement baseline from a deliberately synthetic noncommuting finite carrier. The latter is a structural control only and is not an ARPL physical interpretation.

## 1. Exact refinement intertwining

Let

\[
\Delta_L=(I-S_L)^T(I-S_L)
\]

be the cyclic transport Laplacian. For the canonical pullback

\[
U_{c\to f}:
\mathbb R^{L_c}
\to
\mathbb R^{L_f},
\qquad
(U\psi)(t)=\psi(t\bmod L_c),
\]

the implementation verifies exactly

\[
\boxed{
\Delta_6U_{2\to6}
=
U_{2\to6}\Delta_2
}
\]

and

\[
\boxed{
\Delta_{30}U_{6\to30}
=
U_{6\to30}\Delta_6.
}
\]

The finite-matrix residual is exactly zero in both cases.

## 2. Exact refinement-stable parity mode

At \(L=2\), take

\[
\psi_2=(1,-1).
\]

Then

\[
\Delta_2\psi_2=4\psi_2.
\]

Under canonical pullback,

\[
\psi_6
=
U_{2\to6}\psi_2
=
(1,-1,1,-1,1,-1),
\]

and

\[
\psi_{30}
=
U_{6\to30}\psi_6.
\]

The implementation verifies exactly

\[
\Delta_6\psi_6=4\psi_6,
\qquad
\Delta_{30}\psi_{30}=4\psi_{30},
\]

together with

\[
D_{2\to6}\psi_6=0,
\qquad
D_{6\to30}\psi_{30}=0.
\]

Therefore the parity mode survives

\[
\boxed{
2\to6\to30
}
\]

without phase-Laplacian eigenvalue drift and without refinement-detail penalty.

This is an exact finite theorem for the declared cyclic/refinement representation. Its mechanism is compatible with standard cyclic/Fourier refinement mathematics.

## 3. ARPL identity-action negative control

Three identity operator occurrences were bound to the three ARPL channels. Although the matched phase controller still produces nontrivial word-order syntax over the 30-tick clock, the structural action is phase independent.

The exact result is

\[
\boxed{
K_{\rm op-phase}=0,
\qquad
\|K\|_F^2=0,
\qquad
f_{\rm coupled}=0.
}
\]

Thus word-order diversity by itself does not imply structural phase/operator coupling.

## 4. Synthetic noncommuting carrier

For a structural control only, define a closed three-state domain

\[
X=\{0,1,2\},
\]

with

\[
A=(01),
\qquad
B=(12),
\qquad
I=\mathrm{id},
\]

bound respectively to the ARPL periods \(2,3,5\).

The frozen reference word is \((A,B,I)\). The phase controller selects four order classes over the 30-tick clock, and the relative order \(B\prec A\) occurs exactly on

\[
t=0,2,4,\ldots,28.
\]

Because \(A\) and \(B\) do not commute, these 15 source ticks differ structurally from the frozen reference.

The exact coupling result is

\[
\boxed{
\|K_{\rm op-phase}\|_F^2=90,
\qquad
f_{\rm coupled}=\frac12.
}
\]

Thus exactly half of the 90 joint state/tick rows differ from the separable reference transition.

## 5. Exact coupling-energy factorization

For this declared synthetic fixture,

\[
\boxed{
K^TK
=
(3I_3-J_3)
\otimes
\Pi_{\rm odd},
}
\]

where \(J_3\) is the \(3\times3\) all-ones matrix and

\[
\Pi_{\rm odd}
=
\operatorname{diag}(0,1,0,1,\ldots,0,1)
\]

acts on the 30 target-phase coordinates.

Since

\[
\operatorname{spec}(3I_3-J_3)=\{0,3,3\}
\]

and \(\Pi_{\rm odd}\) has rank \(15\),

\[
\boxed{
\operatorname{rank}(K^TK)=30,
}
\]

\[
\boxed{
\dim\ker(K^TK)=60,
}
\]

and all 30 nonzero eigenvalues of \(K^TK\) equal

\[
\boxed{3}.
\]

The trace identity is

\[
\operatorname{tr}(K^TK)
=
30\cdot3
=
90
=
\|K\|_F^2.
\]

## 6. Protected state-symmetric sector

Let

\[
\mathbf1_3=(1,1,1)^T.
\]

Then

\[
(3I_3-J_3)\mathbf1_3=0.
\]

Therefore

\[
K^TK
\left(
\mathbf1_3\otimes\phi
\right)
=
0
\]

for every phase vector \(\phi\).

The frozen orbital action is also a permutation action, so its transport Laplacian annihilates the state-symmetric vector. Consequently

\[
\boxed{
\operatorname{span}\{\mathbf1_3\}
\otimes
\mathbb R^{30}
}
\]

is an exact protected sector of the full composite operator.

## 7. Spectral observations

For unit phase and scale coefficients on the one-state ARPL baseline:

- \(L=2\): nullity \(1\), parity eigenvalue \(4\);
- \(L=6\): nullity \(1\), parity eigenvalue \(4\);
- \(L=30\): nullity \(1\), parity eigenvalue \(4\).

For the synthetic three-state carrier with unit orbital, phase, scale, and coupling coefficients:

\[
\eta=0:
\quad
\operatorname{tr}\mathcal C=432,
\]

\[
\eta=1:
\quad
\operatorname{tr}\mathcal C=522.
\]

The trace increase is exactly

\[
522-432=90
=
\operatorname{tr}(K^TK).
\]

The maximal eigenvalue at \(\eta=1\) is approximately

\[
9.9651756358.
\]

These floating-point values are diagnostic; the exact identities above are the primary result.

## 8. Validation status

The original finite cymatics suite passed \(14/14\). Four exact ARPL-30 tests were then added for refinement intertwining, parity-mode survival, identity-action zero coupling, and exact synthetic half-coupling/factorization.

The dedicated ARPL-30 cymatics slice reached

\[
\boxed{18/18\text{ PASS}}
\]

in the compatible local reconstruction recorded during this work.

A full BIONTOLOGY branch-wide regression remains a separate gate.

## 9. Boundary

Established on the declared finite representations:

- exact cyclic refinement intertwining;
- exact refinement-stable parity eigenmode;
- exact negative control \(K=0\);
- exact synthetic coupling fraction \(1/2\);
- exact tensor-product factorization of \(K^TK\);
- exact protected state-symmetric sector.

Not established:

- a physical cymatic medium;
- a physical ARPL carrier;
- a new law of nature;
- Berry curvature;
- physical braiding;
- a universal coupling theorem for arbitrary operators.

The correct conclusion is a finite multiscale spectral theorem plus an exact noncommuting coupling control on the canonical ARPL-30 clock.
