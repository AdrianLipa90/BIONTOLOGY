# Validation — Multi-Lag Directed-Orientation Spectrum

Date: 2026-09-28  
Repository: `AdrianLipa90/BIONTOLOGY`  
Branch: `feat/relational-phase-core-v0.2`

## Status

[
oxed{	ext{EXACT MULTI-LAG ORIENTATION FAMILY IMPLEMENTED}}
]

This layer extends the single-lag antisymmetric orientation tensor to every non-zero cyclic lag on the finite phase clock.

It is representation mathematics only.

## 1. Lag family

For a directed residual sequence

[
R_t,
qquad
tinmathbb Z/Lmathbb Z,
]

and every non-zero cyclic lag

[
ellin{1,ldots,L-1},
]

define

[
X_t^{(ell)}
=
R_t^TR_{t+ell},
]

and

[
Omega_t^{(ell)}
=
rac12
left(
X_t^{(ell)}
-
(X_t^{(ell)})^T
ight).
]

The implementation evaluates the complete family

[
left{
Omega^{(ell)}
:
ell=1,ldots,L-1
ight}
]

exactly.

API:

- `MultiLagOrientationSpectrum`;
- `multi_lag_orientation_spectrum`.

## 2. Reverse-lag identity

Let (-ell) denote the cyclic reverse lag.

Directly,

[
Omega_t^{(-ell)}
=
rac12
left(
R_t^TR_{t-ell}
-
R_{t-ell}^TR_t
ight).
]

But

[
Omega_{t-ell}^{(ell)}
=
rac12
left(
R_{t-ell}^TR_t
-
R_t^TR_{t-ell}
ight).
]

Hence

[
oxed{
Omega_t^{(-ell)}
=
-Omega_{t-ell}^{(ell)}.
}
]

Therefore reverse lags carry the same orientation magnitude, translated in phase and reversed in sign.

The implementation checks this identity exactly for every non-zero lag.

## 3. Lag-period bound

Assume the directed residual has minimal period

[
P_R.
]

Then

[
R_{t+P_R}=R_t.
]

Therefore

[
R_{t+ell+P_R}
=
R_{t+ell},
]

and thus

[
Omega_t^{(ell+P_R)}
=
Omega_t^{(ell)}.
]

Consequently every lag-domain observable constructed deterministically from the orientation tensor has a lag period dividing (P_R).

The implementation tracks:

- full orientation-family lag period;
- active/inactive lag pattern;
- activity lag period;
- mean orientation Frobenius magnitude at every lag;
- mean-magnitude lag period;
- exact lag-domain harmonic support of the mean-magnitude sequence.

The exact divisibility gate is

[
oxed{
P_{Omega,mathrm{lag}}
mid
P_R.
}
]

The same holds for the activity and mean-magnitude lag periods.

## 4. Six-clock orientation-loss control

For the declared three-state orientation-loss control,

[
P_R=2.
]

The exact active lag set is

[
oxed{
ellin{1,3,5}.
}
]

The orientation-inactive lags are

[
oxed{
ellin{2,4}.
}
]

Including the explicit zero-lag slot, the activity sequence is

[
(0,1,0,1,0,1),
]

so

[
oxed{
P_{m activity}=2.
}
]

The exact mean orientation magnitude sequence is

[
left(
0,
rac{27}{2},
0,
rac{27}{2},
0,
rac{27}{2}
ight),
]

hence

[
oxed{
P_{m mean}=2.
}
]

The complete orientation-tensor family also has lag period

[
oxed{
P_{Omega,mathrm{lag}}=2.
}
]

## 5. Exact lag-domain support

Treat the exact mean-orientation sequence as a scalar field on the lag clock.

Its true minimal period is (2), and its exact support lifted to the six-lag clock is

[
oxed{
S_{m lag}={0,3}.
}
]

Thus the lag family itself carries a DC component plus the parity harmonic.

This is a dual-space description of the odd/even lag selection pattern, not a physical frequency spectrum.

## 6. Strict-compression negative control

A one-dimensional exact residual sequence was declared with

[
P_R=3.
]

Because every (1	imes1) antisymmetric matrix is zero,

[
Omega_t^{(ell)}=0
]

for every phase and every lag.

Therefore:

[
P_{m activity}=1,
]

[
P_{m mean}=1,
]

[
P_{Omega,mathrm{lag}}=1,
]

despite

[
P_R=3.
]

Hence

[
oxed{
P_{Omega,mathrm{lag}}
<
P_R
}
]

is possible.

This explicitly rules out using the orientation lag family as a universal directed-period reconstructor.

## 7. Identity-action negative control

For the ARPL-30 identity-action control,

[
R_t=0
]

for all phase ticks.

Therefore every non-zero lag is orientation-inactive:

[
oxed{
mathrm{active_lags}=arnothing.
}
]

All lag-domain periods reduce to (1), and the exact mean-lag harmonic field is identically zero.

## 8. Correct interpretation

A non-zero multi-lag orientation family demonstrates antisymmetric directed cross-response on the declared representation.

A zero family does **not** imply trivial directed dynamics.

It may arise from:

- scalar state space;
- commuting or collinear residual blocks;
- symmetric cross-response;
- orientation-degenerate representation;
- zero residual.

Therefore the orientation family is a diagnostic, not a complete invariant.

## 9. Current validation state

The current branch includes exact tests for:

- odd/even lag classification;
- reverse-lag identity;
- lag-period divisibility;
- exact (27/2) active-lag orientation magnitude;
- exact lag-domain support ({0,3});
- identity-action all-lag zero control;
- strict period-compression negative control.

At this snapshot, `tests/test_cymatics.py` contains

[
oxed{59	ext{ tests}}.
]

The full exact current-checkout regression remains infrastructure-open because normal GitHub repository transport is unavailable inside the execution container. GitHub Actions are not used.

## 10. Boundary

This result establishes finite lagged antisymmetric response structure.

It does not establish:

- physical delay dynamics;
- causal propagation time;
- Berry curvature;
- vorticity;
- angular momentum;
- physical frequency response;
- a universal reconstruction theorem.

The validated role is narrower:

[
oxed{
	ext{exact orientation-sensitive lag diagnostics}
}
]

with an explicit no-go against treating them as a complete representation invariant.
