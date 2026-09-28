# BIONTOLOGY / PhaseNav Fractal-Orbital Cymatics v0.2

Date: 2026-09-28  
Branch: \`feat/relational-phase-core-v0.2\`

## Status

\[
\boxed{\text{FINITE MATHEMATICAL OPERATOR LAYER IMPLEMENTED}}
\]

“Fractal-orbital cymatics” is used here only as the name of a mathematical construction on the existing finite relational/phase stack. It is not a claim of a new physical law, physical cymatics, biological mechanism, or laboratory-time effect.

## 1. Existing substrate

The construction is built on executable BIONTOLOGY objects:

\[
\text{RelationalState},
\qquad
\mathbb Z/L_n\mathbb Z,
\qquad
\text{MatchedPhaseWordController},
\]

with

\[
L_n=\operatorname{lcm}(e_1,\ldots,e_n).
\]

The finite joint state space is

\[
X_n\times\mathbb Z/L_n\mathbb Z.
\]

For a state \(x\in X_n\) and phase tick \(t\), the controller supplies an ordered operator word \(W_t\). The joint deterministic transition is

\[
F_n(x,t)
=
\left(
W_t(x),
t+1\pmod{L_n}
\right).
\]

The declared state domain must be invariant under every phase-selected word. Leaving the domain fails closed.

## 2. Transition representation

For a finite deterministic map \(F\), define its one-hot transition matrix \(T_F\) by

\[
(T_F)_{xy}=1
\quad\Longleftrightarrow\quad
F(x)=y.
\]

The joint transition is \(T_{\rm joint}\). For a fixed reference word \(W_0\), define the orbital transition \(T_{\rm orb}\), and let \(S_L\) be the one-step cyclic phase shift on \(\mathbb Z/L\mathbb Z\).

The separable reference is

\[
\boxed{
T_{\rm sep}
=
T_{\rm orb}\otimes S_L.
}
\]

## 3. Exact phase/operator coupling residual

Define

\[
\boxed{
K_{\rm op-phase}
=
T_{\rm joint}-T_{\rm sep}.
}
\]

This has an exact negative control:

\[
K_{\rm op-phase}=0
\]

whenever the structural state transition is phase-independent relative to the declared reference word.

For deterministic one-hot transitions, every mismatched transition row contributes exactly two units to the squared Frobenius norm. Therefore

\[
\boxed{
f_{\rm coupled}
=
\frac{\|K_{\rm op-phase}\|_F^2}
{2|X|L}.
}
\]

Hence

\[
0\le f_{\rm coupled}\le1,
\]

and \(f_{\rm coupled}\) equals the exact fraction of joint state/tick rows whose structural transition differs from the separable reference.

This is a finite structural coupling diagnostic, not a physical interaction strength.

## 4. Transport Laplacian

For any square transition matrix \(T\), define

\[
\boxed{
\Delta_T
=
(I-T)^T(I-T).
}
\]

Then for every real probe \(v\),

\[
v^T\Delta_Tv
=
\|(I-T)v\|^2
\ge0.
\]

Thus \(\Delta_T\) is symmetric positive semidefinite even when \(T\) is not invertible.

The finite spectral problem

\[
\Delta_T\Psi=\lambda\Psi
\]

is the first executable cymatic-mode problem in the present layer.

## 5. Exact refinement maps

Whenever

\[
L_n\mid L_{n+1},
\qquad
b_{n+1}=\frac{L_{n+1}}{L_n},
\]

define the canonical pullback

\[
(U_nf)(t)
=
f(t\bmod L_n)
\]

and fiber-average projection

\[
(P_ng)(r)
=
\frac1{b_{n+1}}
\sum_{k=0}^{b_{n+1}-1}
g(r+kL_n).
\]

For exact rational input,

\[
\boxed{
P_nU_n=I.
}
\]

The refinement-detail operator is

\[
\boxed{
D_{n+1}
=
I-U_nP_n,
}
\]

with

\[
D_{n+1}^2=D_{n+1},
\qquad
D_{n+1}U_n=0.
\]

The scale Laplacian is

\[
\boxed{
\Delta_{\rm scale}=D_{n+1}^TD_{n+1}.
}
\]

The normalized refinement defect is

\[
\boxed{
\varepsilon_{\rm scale}
=
\frac{\|D_{n+1}\Psi\|^2}
{\|\Psi\|^2}.
}
\]

A non-divisible proposed refinement fails closed and is never silently resampled.

## 6. Phase coherence scalar

For channel \(a\), observed phase \(\phi_a\), target phase \(\rho_a\), and finite weight \(w_a\), define

\[
Z
=
\sum_a
w_a
e^{2\pi i(\phi_a-\rho_a)}.
\]

The normalized scalar is

\[
\boxed{
\chi
=
\frac{|Z|^2}
{\left(\sum_a|w_a|\right)^2}.
}
\]

The implementation enforces

\[
0\le\chi\le1.
\]

A zero total absolute channel weight fails closed.

## 7. Orbital and commutator residuals

After choosing an explicit finite linear representation, define

\[
\boxed{
\varepsilon_\gamma
=
\frac{\|O_\gamma\Psi-\Psi\|^2}
{\|\Psi\|^2}
}
\]

and

\[
\boxed{
\nu_{AB}
=
\frac{\|AB\Psi-BA\Psi\|^2}
{\|\Psi\|^2}.
}
\]

These require the explicit linear representation supplied by the caller. BIONTOLOGY does not infer one from relational states.

Nonzero commutator residual is not automatically a braid witness. Zero orbital closure residual is not automatically a holonomy theorem.

## 8. Cymatic response tensor

Given directional derivative vectors \(D_i\Psi\) and non-negative component weights \(w_a\), define

\[
\boxed{
Q_{ij}
=
\sum_a
w_a
(D_i\Psi_a)^*
(D_j\Psi_a).
}
\]

This matrix is Hermitian. Its real part

\[
\boxed{
C_{ij}
=
\Re Q_{ij}
}
\]

is symmetric positive semidefinite, while its imaginary part

\[
\boxed{
\Omega_{ij}
=
\Im Q_{ij}
}
\]

is antisymmetric.

Current terminology is deliberately conservative:

- \(C\): directional response tensor;
- \(\Omega\): orientation tensor;
- \(Q=C+i\Omega\): Hermitian cymatic response tensor.

The implementation does not call \(\Omega\) Berry curvature without an independently declared bundle/connection construction.

## 9. Operator-response tensor

For an explicit linear state vector \(\Psi\) and linear operators \(O_a\),

\[
\delta_a\Psi
=
O_a\Psi-\Psi.
\]

Define

\[
\boxed{
Q^{\rm op}_{ab}
=
\langle
\delta_a\Psi,
\delta_b\Psi
\rangle.
}
\]

This measures similarity and orientation of actual operator-induced changes in the declared representation. It does not assert semantic equivalence between operators.

## 10. Refinement strain

For compatible directional tensors represented in the same basis,

\[
\boxed{
S^{(n)}_{ij}
=
C^{(n+1)}_{ij,\downarrow}
-
C^{(n)}_{ij}.
}
\]

Automatic cross-scale tensor transport is deliberately not guessed.

## 11. Composite finite cymatic operator

Let

\[
\Delta_{\rm orb}
=
(I-T_{\rm orb})^T(I-T_{\rm orb}),
\]

\[
\Delta_{\rm phase}
=
(I-S_L)^T(I-S_L),
\]

and, when an explicit coarse clock is supplied,

\[
\Delta_{\rm scale}
=
D^TD.
\]

Define the coupling energy

\[
\Delta_{\rm coupling}
=
K_{\rm op-phase}^T
K_{\rm op-phase}.
\]

All four terms are lifted to the common finite joint space. The executable central operator is

\[
\boxed{
\mathcal C
=
\alpha(\Delta_{\rm orb}\otimes I_L)
+
\beta(I_X\otimes\Delta_{\rm phase})
+
\gamma(I_X\otimes\Delta_{\rm scale})
+
\eta\Delta_{\rm coupling}.
}
\]

The implementation requires

\[
\alpha,\beta,\gamma,\eta\ge0.
\]

Therefore

\[
v^T\mathcal Cv\ge0
\]

for every real finite probe vector \(v\).

A nonzero \(\gamma\) requires an explicit coarse modulus dividing the fine clock. The implementation refuses to invent a scale map.

## 12. Relation to the PNCS hydrodynamic tensor

PNCS v0.27 already defines the distinct transport tensor

\[
G_{\rm eff}^{ij}
=
\rho\delta^{ij}+u^iu^j.
\]

The present cymatic response tensor is not a rename or replacement of \(G_{\rm eff}\).

\[
G_{\rm eff}
:
\text{phase-flow transport substrate},
\]

whereas

\[
Q=C+i\Omega
:
\text{response of a declared representation to chosen directions/operators}.
\]

Any future bridge between them requires a separately validated coupling law.

## 13. Fractal-orbital cymatic mode

A mode may be called a fractal-orbital cymatic mode only after all compatible spaces and maps are explicitly declared and

\[
\mathcal C_n\Psi_n
=
\lambda_n\Psi_n,
\]

\[
P_n\Psi_{n+1}
=
\mu_n\Psi_n,
\]

and

\[
O_\gamma\Psi_n
=
e^{i\theta_\gamma}\Psi_n
\]

are simultaneously meaningful and validated.

The v0.2 layer provides the finite transition, Laplacian, refinement, residual, tensor, and composite-operator primitives required to test such modes.

## 14. Fail-closed boundaries

The layer rejects or refuses to promote:

- empty validation domains;
- duplicate structural states;
- phase-selected transitions leaving the declared domain;
- non-square or dimensionally incompatible matrices;
- non-divisible refinement clocks;
- zero-norm residual references;
- zero-weight phase-coherence systems;
- negative or non-finite response weights;
- noncommutativity as braid by itself;
- orientation tensor as Berry curvature by itself;
- finite software structure as a physical law.

## 15. Validation boundary

The finite cymatics tests and dedicated validation receipts establish only the explicitly declared finite mathematical claims.

A full BIONTOLOGY branch-wide regression remains a separate gate and is not inferred from the cymatics-only results.
