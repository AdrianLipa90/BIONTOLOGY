# Validation — Lagged Directed-Orientation Tensor

Date: 2026-09-28  
Repository: `AdrianLipa90/BIONTOLOGY`  
Branch: `feat/relational-phase-core-v0.2`

## Status

[
oxed{	ext{EXACT LAGGED ORIENTATION TENSOR IMPLEMENTED}}
]

This layer is designed specifically to retain directed/order information that may be erased by the instantaneous Gram field (R_t^TR_t).

It is finite representation mathematics only.

## 1. Definition

For exact directed residual blocks

[
R_t
]

and non-zero cyclic lag

[
ell,
]

define the lagged cross-response

[
X_t^{(ell)}
=
R_t^TR_{t+ell}.
]

Split it exactly into

[
S_t^{(ell)}
=
rac12
left(
X_t^{(ell)}
+
(X_t^{(ell)})^T
ight),
]

and

[
oxed{
Omega_t^{(ell)}
=
rac12
left(
X_t^{(ell)}
-
(X_t^{(ell)})^T
ight).
}
]

Then

[
(S_t^{(ell)})^T
=
S_t^{(ell)},
]

and

[
oxed{
(Omega_t^{(ell)})^T
=
-Omega_t^{(ell)}.
}
]

The implementation uses exact rational arithmetic.

API:

- `LaggedCrossResponseProfile`;
- `lagged_cross_response_profile`.

## 2. Orientation scalar

The profile also records

[
|Omega_t^{(ell)}|_F^2
]

exactly at every phase tick, and the finite-clock mean

[
oxed{
overline{omega}_{ell}
=
rac1L
sum_{t=0}^{L-1}
|Omega_t^{(ell)}|_F^2.
}
]

This is a representation-level orientation-strength scalar only.

## 3. Orientation-loss control

Use the two noncommuting transpositions

[
A=(01),
qquad
B=(12),
]

on the closed three-state domain, relative to the identity reference.

The two directed residual blocks correspond to opposite three-cycle directions.

Their instantaneous Gram energies are identical, so

[
P_E=1,
]

even though

[
P_R=2.
]

For lag

[
ell=1,
]

the exact result is:

[
oxed{
P_X=2,
}
]

[
oxed{
P_S=1,
}
]

[
oxed{
P_{Omega}=2.
}
]

Thus the symmetric lagged response collapses to the same shorter period as the Gram-like information, while the antisymmetric orientation tensor retains the directed period.

## 4. Exact orientation tensor magnitude

For every tick in the orientation-loss control,

[
oxed{
|Omega_t^{(1)}|_F^2
=
rac{27}{2}.
}
]

Hence

[
oxed{
overline{omega}_1
=
rac{27}{2}.
}
]

The orientation tensor alternates sign between the two phase classes:

[
Omega_{t+1}^{(1)}
=
-Omega_t^{(1)}.
]

Therefore its tensor period is exactly (2), despite its Frobenius magnitude being constant.

This is another explicit example showing that scalar magnitude alone can erase directed information.

## 5. Exact harmonic recovery witness

For the six-clock orientation-loss control:

[
S_R
=
{0,3},
]

and the instantaneous Gram-energy support is

[
S_E
=
{0}.
]

The lag-one orientation tensor has exact support

[
oxed{
S_{Omega}
=
{3}.
}
]

Therefore, on this declared control,

[
oxed{
S_{Omega}
=
S_Rsetminus S_E.
}
]

The orientation tensor recovers exactly the directed harmonic lost by the Gram map in this fixture.

This equality is not promoted to a universal theorem.

## 6. Identity-action negative control

For the ARPL-30 identity-action control,

[
R_t=0
]

for all (t).

Therefore

[
X_t^{(1)}=0,
qquad
S_t^{(1)}=0,
qquad
Omega_t^{(1)}=0.
]

The profile reports:

[
P_X=P_S=P_{Omega}=1,
]

and

[
overline{omega}_1=0.
]

A zero cyclic lag is rejected fail-closed because it cannot provide a directed temporal comparison.

## 7. Current test state

The branch now contains dedicated tests for:

- non-zero lagged orientation under Gram direction loss;
- exact antisymmetry;
- exact period separation (2/1/2);
- exact (|Omega|_F^2=27/2);
- identity-action zero control;
- zero-lag rejection;
- exact harmonic match
  [
  S_{Omega}={3}=S_Rsetminus S_E
  ]
  on the orientation-loss control.

At this snapshot, `tests/test_cymatics.py` contains

[
oxed{54	ext{ tests}}.
]

## 8. Boundary

(Omega_t^{(ell)}) is called an orientation tensor because it is the antisymmetric part of a lagged cross-response.

It is not automatically:

- Berry curvature;
- a connection curvature;
- angular momentum;
- vorticity;
- magnetic field strength;
- physical transport;
- a spacetime tensor.

Any such promotion requires an independent mathematical/physical binding.

The current validated role is narrower and useful: it is an exact finite witness for directed order information that may disappear from the instantaneous PSD Gram energy.


## 9. Phase-origin equivariance

Under a common target translation by (-s), the directed residual profile rotates cyclically:

[
R_t^{(s)}
=
R_{t+s}.
]

For fixed lag (ell),

[
X_t^{(ell,s)}
=
X_{t+s}^{(ell)},
]

[
S_t^{(ell,s)}
=
S_{t+s}^{(ell)},
]

and

[
oxed{
Omega_t^{(ell,s)}
=
Omega_{t+s}^{(ell)}.
}
]

Therefore the following are invariant under phase-origin translation:

- cross-response period;
- symmetric-response period;
- orientation period;
- mean orientation Frobenius scalar;
- exact harmonic support up to the corresponding cyclic relabelling.

The branch test checks shifts

[
sin{1,2,5}
]

on the six-clock orientation-loss control.

This is coordinate equivariance inside the declared finite modular representation only.
