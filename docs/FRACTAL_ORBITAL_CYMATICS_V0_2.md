# BIONTOLOGY / PhaseNav Fractal-Orbital Cymatics v0.2

Date: 2026-09-28  
Branch: `feat/relational-phase-core-v0.2`

Status:

[
oxed{
	ext{FINITE MATHEMATICAL OPERATOR LAYER IMPLEMENTED}
}
]

This document uses **fractal-orbital cymatics** only as the name of a mathematical construction on the existing finite relational/phase stack. It is not a claim of a new physical law, physical cymatics, biological mechanism, or laboratory-time effect.

## 1. Existing substrate

The construction is built on already executable BIONTOLOGY objects:

[
	ext{RelationalState},
qquad
mathbb Z/L_nmathbb Z,
qquad
	ext{MatchedPhaseWordController},
]

with

[
L_n=operatorname{lcm}(e_1,ldots,e_n).
]

The finite joint state space is

[
X_n	imesmathbb Z/L_nmathbb Z.
]

For a state (xin X_n) and phase tick (t), the controller supplies an ordered operator word (W_t). The joint deterministic transition is

[
F_n(x,t)
=
left(
W_t(x),
t+1pmod{L_n}
ight).
]

The implementation requires the declared state domain to be invariant under every phase-selected word. Leaving the domain fails closed.

## 2. Transition representation

For a finite deterministic map (F), define its one-hot transition matrix (T_F) by

[
(T_F)_{xy}=1
quadLongleftrightarrowquad
F(x)=y.
]

The PhaseNav joint transition is therefore

[
T_{m joint}.
]

For a fixed reference word (W_0), define the orbital transition

[
T_{m orb},
]

and let (S_L) be the one-step cyclic phase shift on (mathbb Z/Lmathbb Z).

The separable reference is

[
oxed{
T_{m sep}
=
T_{m orb}otimes S_L.
}
]

## 3. Exact phase/operator coupling residual

The central coupling operator is

[
oxed{
K_{m op-phase}
=
T_{m joint}-T_{m sep}.
}
]

This has an exact negative control:

[
K_{m op-phase}=0
]

whenever the structural state transition is phase-independent relative to the declared reference word.

For deterministic one-hot transitions, every mismatched transition row contributes exactly two units to the squared Frobenius norm. Therefore the implementation reports the exact rational scalar

[
oxed{
f_{m coupled}
=
rac{|K_{m op-phase}|_F^2}
{2|X|L}.
}
]

Hence

[
0le f_{m coupled}le1,
]

and it equals the fraction of joint state/tick rows whose structural transition differs from the separable reference.

This is a finite structural coupling diagnostic. It is not a physical interaction strength.

## 4. Transport Laplacian

For any square transition matrix (T), define

[
oxed{
Delta_T
=
(I-T)^T(I-T).
}
]

Then for every real probe (v),

[
v^TDelta_Tv
=
|(I-T)v|^2
ge0.
]

This remains positive semidefinite even when the deterministic transition is not invertible.

For a cyclic phase shift, this produces the finite phase transport Laplacian.

The spectral problem

[
Delta_TPsi=lambdaPsi
]

is the first executable cymatic-mode problem in the present finite layer.

## 5. Exact refinement maps

Whenever

[
L_nmid L_{n+1},
qquad
b_{n+1}=rac{L_{n+1}}{L_n},
]

the implementation defines the canonical pullback

[
(U_nf)(t)
=
f(tmod L_n)
]

and fiber-average projection

[
(P_ng)(r)
=
rac1{b_{n+1}}
sum_{k=0}^{b_{n+1}-1}
g(r+kL_n).
]

For exact rational input this gives exact arithmetic and

[
oxed{
P_nU_n=I.
}
]

The refinement-detail operator is

[
oxed{
D_{n+1}
=
I-U_nP_n.
}
]

The normalized refinement defect is

[
oxed{
arepsilon_{m scale}
=
rac{|D_{n+1}Psi|^2}
{|Psi|^2}.
}
]

A non-divisible proposed refinement fails closed. It is never silently resampled.

## 6. Phase coherence scalar

For channel (a), observed phase (phi_a), target phase (ho_a), and finite channel weight (w_a), define

[
Z
=
sum_a
w_a
e^{2pi i(phi_a-ho_a)}.
]

The normalized scalar is

[
oxed{
chi
=
rac{|Z|^2}
{left(sum_a|w_a|ight)^2}.
}
]

The implementation enforces

[
0lechile1.
]

A zero total absolute channel weight fails closed.

## 7. Orbital and commutator residuals

After choosing an explicit finite linear representation, the orbital closure residual is

[
oxed{
arepsilon_gamma
=
rac{|O_gammaPsi-Psi|^2}
{|Psi|^2}.
}
]

The commutator residual is

[
oxed{

u_{AB}
=
rac{|ABPsi-BAPsi|^2}
{|Psi|^2}.
}
]

These scalars require the explicit linear representation supplied by the caller. BIONTOLOGY does not infer one from relational states.

In particular:

- non-zero commutator residual is not automatically a braid witness;
- zero orbital closure residual is not automatically a holonomy theorem;
- no Berry terminology is promoted without the corresponding geometric structure.

## 8. Cymatic response tensor

Given directional derivative vectors

[
D_iPsi
]

and non-negative component weights (w_a), define

[
oxed{
Q_{ij}
=
sum_a
w_a
(D_iPsi_a)^*
(D_jPsi_a).
}
]

This matrix is Hermitian by construction.

Its real part is

[
oxed{
C_{ij}
=
Re Q_{ij},
}
]

which is symmetric and positive semidefinite.

Its imaginary part is

[
oxed{
Omega_{ij}
=
Im Q_{ij},
}
]

which is antisymmetric.

Current terminology is deliberately conservative:

- (C): directional response tensor;
- (Omega): orientation tensor;
- (Q): Hermitian cymatic response tensor.

The implementation does **not** call (Omega) Berry curvature without an independently declared connection/bundle construction.

Negative response weights fail closed because they would destroy the default PSD guarantee for (C).

## 9. Operator-response tensor

For an explicit linear state vector (Psi) and linear operators (O_a), define

[
delta_aPsi
=
O_aPsi-Psi.
]

The operator-response tensor is the same Gram construction applied to the operator displacements:

[
oxed{
Q^{m op}_{ab}
=
langle
delta_aPsi,
delta_bPsi
angle.
}
]

This object measures similarity and orientation of actual operator-induced changes in the declared representation.

It does not assert semantic equivalence between operators.

## 10. Refinement strain

For compatible directional tensors at adjacent refinement levels, define

[
oxed{
S^{(n)}_{ij}
=
C^{(n+1)}_{ij,downarrow}
-
C^{(n)}_{ij}.
}
]

The current primitive implements the tensor difference once both tensors are supplied in the same coordinate representation.

Automatic cross-scale tensor transport is deliberately not guessed.

## 11. Relation to PNCS hydrodynamic tensor

PNCS v0.27 already defines the separate symmetric PSD transport tensor

[
G_{m eff}^{ij}
=
hodelta^{ij}+u^iu^j.
]

The present cymatic tensor is not a rename or replacement of (G_{m eff}).

The distinction is:

[
G_{m eff}
;:;
	ext{phase-flow transport substrate},
]

whereas

[
Q=C+iOmega
;:;
	ext{response of a declared state representation to chosen directions/operators}.
]

Any future bridge between these objects requires a separate commuting diagram and validation gate.

## 12. Fractal-orbital cymatic mode

A future mode may be called a **fractal-orbital cymatic mode** only after all of the following are explicitly defined on compatible spaces:

[
mathcal C_nPsi_n
=
lambda_nPsi_n,
]

[
P_nPsi_{n+1}
=
mu_nPsi_n,
]

and

[
O_gammaPsi_n
=
e^{i	heta_gamma}Psi_n.
]

The present v0.2 layer provides the finite transition/Laplacian, refinement, residual, and tensor primitives needed to test such a definition.

It does not yet establish a non-trivial multiscale eigenmode theorem.

## 13. Current fail-closed boundaries

The layer rejects or refuses to promote:

- an empty validation domain;
- duplicate structural states;
- phase-selected transitions leaving the declared domain;
- non-square transition matrices;
- incompatible matrix dimensions;
- non-divisible refinement clocks;
- zero-norm residual references;
- zero-weight phase-coherence systems;
- negative or non-finite response weights;
- noncommutativity as braid by itself;
- orientation tensor as Berry curvature by itself;
- finite software structure as a physical law.

## 14. Current evidence

Implemented module:

`src/biontology/cymatics.py`

Validation module:

`tests/test_cymatics.py`

Current isolated executable validation:

[
oxed{10/10	ext{ PASS}}
]

including both positive and negative controls.

A full branch-wide regression remains a separate gate and must not be inferred from the isolated module result.


## Composite operator addendum

The executable layer also provides a finite composite operator on the joint state/phase space.

Its four components are:

- the lifted orbital transport Laplacian;
- the lifted cyclic phase transport Laplacian;
- the lifted refinement-detail Laplacian when an explicit coarse clock is supplied;
- the Gram energy of the phase/operator coupling residual.

With finite non-negative coefficients `alpha`, `beta`, `gamma`, and `eta`, the composite matrix is a non-negative weighted sum of symmetric positive-semidefinite components.

A non-zero scale coefficient is rejected unless the caller supplies an explicit coarse modulus dividing the current phase clock.

This makes the finite spectral problem executable while keeping the construction at the mathematical representation level.
