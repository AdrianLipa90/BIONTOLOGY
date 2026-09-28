# Validation — Complete Residual Relational Gram

Date: 2026-09-28  
Repository: `AdrianLipa90/BIONTOLOGY`  
Branch: `feat/relational-phase-core-v0.2`

## Status

[
oxed{	ext{COMPLETE CROSS-TIME RESIDUAL GRAM IMPLEMENTED}}
]

This layer unifies the instantaneous Gram energy, lagged symmetric response, and lagged orientation tensor as projections of one exact finite relational object.

## 1. Complete residual configuration

For a finite directed residual sequence

[
R_0,ldots,R_{L-1}
inoperatorname{Mat}_d(mathbb Q),
]

form the horizontal concatenation

[
W
=
egin{bmatrix}
R_0 & R_1 & cdots & R_{L-1}
end{bmatrix}
inmathbb Q^{d	imes dL}.
]

Define the complete relational Gram matrix

[
oxed{
mathcal G_R
=
W^TW.
}
]

It is a symmetric (dL	imes dL) matrix.

Its state-space block at labelled phase pair ((t,s)) is exactly

[
oxed{
(mathcal G_R)_{ts}
=
R_t^TR_s.
}
]

API:

- `ResidualRelationalGramProfile`;
- `residual_relational_gram_profile`;
- `left_transform_residual_profile`.

## 2. Previous cymatic objects are projections

Let

[
G_{ts}
=
R_t^TR_s.
]

Then instantaneous coupling energy is the block diagonal:

[
oxed{
C_t
=
G_{tt}
=
R_t^TR_t.
}
]

For lag (ell), the symmetric lagged response is

[
oxed{
S_t^{(ell)}
=
rac12
left(
G_{t,t+ell}
+
G_{t+ell,t}
ight).
}
]

The antisymmetric orientation tensor is

[
oxed{
Omega_t^{(ell)}
=
rac12
left(
G_{t,t+ell}
-
G_{t+ell,t}
ight).
}
]

Thus the three previously separate diagnostics are one diagonal projection and two off-diagonal block projections of the same (mathcal G_R).

## 3. Common left-frame invariance

Let

[
Q^TQ=I
]

and transform every residual with the same left orthogonal frame:

[
R_t'
=
QR_t.
]

Then

[
(R_t')^TR_s'
=
R_t^TQ^TQR_s
=
R_t^TR_s.
]

Hence

[
oxed{
mathcal G_{R'}
=
mathcal G_R.
}
]

The branch control applies one exact signed-permutation orthogonal matrix to every residual block and verifies equality of the entire block Gram entry-by-entry.

## 4. Reconstruction theorem

Suppose two real finite residual families, represented in the same state dimension, satisfy

[
W^TW
=
(W')^TW'.
]

Their labelled column configurations have identical pairwise inner products.

The map that sends each column of (W) to the corresponding column of (W') is therefore an isometry between their column spans.

Every finite-dimensional isometry between subspaces of (mathbb R^d) extends to an orthogonal operator on (mathbb R^d).

Therefore there exists

[
Qin O(d)
]

such that

[
oxed{
W'=QW,
}
]

equivalently,

[
oxed{
R_t'=QR_t
qquad
	ext{for every }t.
}
]

Thus (mathcal G_R) is a complete invariant of the labelled residual sequence modulo one common left orthogonal frame.

## 5. Instantaneous energy is insufficient

In the three-state orientation-loss control, the two residual classes satisfy

[
R_0^TR_0
=
R_1^TR_1
=
3I_3-J_3.
]

Construct two six-tick sequences from the same residual blocks:

- alternating:
  [
  R_0,R_1,R_0,R_1,R_0,R_1;
  ]
- grouped:
  [
  R_0,R_0,R_0,R_1,R_1,R_1.
  ]

Every instantaneous Gram block is identical in the two sequences.

Nevertheless the off-diagonal temporal relations differ, and the complete relational Gram matrices satisfy

[
oxed{
mathcal G_{m alternating}

e
mathcal G_{m grouped}.
}
]

This is the exact finite witness that instantaneous energy alone does not encode labelled temporal ordering.

## 6. Exact rank

Because

[
mathcal G_R=W^TW,
]

[
oxed{
operatorname{rank}mathcal G_R
=
operatorname{rank}W
le d.
}
]

The implementation computes this rank exactly over (mathbb Q).

For the declared three-state orientation-loss control:

[
d=3,
]

while

[
mathcal G_R
inmathbb Q^{18	imes18},
]

but

[
oxed{
operatorname{rank}mathcal G_R=2.
}
]

Thus the large block object still lives on a low-dimensional residual configuration span.

## 7. Exact relation to all lagged profiles

For every non-zero lag (ell) and phase tick (t),

[
X_t^{(ell)}
=
R_t^TR_{t+ell}
=
G_{t,t+ell}.
]

The branch test verifies that every existing `LaggedCrossResponseProfile.cross_tensors[t]` is exactly the corresponding block of (mathcal G_R).

Therefore the complete relational Gram contains all lagged cross-response data simultaneously.

## 8. Interpretation of the orthogonal ambiguity

The transformation

[
R_tmapsto QR_t
]

with one common left orthogonal (Q) changes the chosen row-space frame but preserves all pairwise residual relations.

Within the current finite representation it is therefore a frame ambiguity of the relational Gram description.

It is **not** automatically a physical gauge symmetry.

## 9. Current tests

Dedicated tests verify:

- exact invariance under a common left orthogonal signed-permutation frame;
- exact rank (2) on the orientation-loss control;
- identical instantaneous Gram sequences but distinct complete relational Grams under reordered residual dynamics;
- exact containment of all lagged cross-response tensors as block entries.

At this snapshot, `tests/test_cymatics.py` contains

[
oxed{62	ext{ tests}}.
]

## 10. Boundary

Established:

- complete finite cross-time Gram construction;
- orthogonal left-frame invariance;
- reconstruction up to one common left orthogonal transform;
- temporal-order information beyond instantaneous energy;
- exact unification of energy/symmetric/orientation tensors.

Not established:

- a physical Hilbert-space gauge symmetry;
- a spacetime metric;
- physical temporal causality;
- a physical correlation tensor;
- quantum-state tomography.

The project-level meaning is narrower:

[
oxed{
	ext{complete labelled residual geometry modulo one common left frame}.
}
]
