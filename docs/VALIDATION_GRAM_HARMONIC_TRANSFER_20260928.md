# Validation — Exact Gram Harmonic Transfer

Date: 2026-09-28  
Repository: `AdrianLipa90/BIONTOLOGY`  
Branch: `feat/relational-phase-core-v0.2`

## Status

[
oxed{	ext{EXACT DUAL-SUPPORT TRANSFER THROUGH GRAM ENERGY IMPLEMENTED}}
]

This receipt distinguishes the Fourier support of the directed residual field from the Fourier support of its quadratic Gram energy.

## 1. Directed residual and Gram energy

Let

[
R_t
]

be the phase-aligned directed residual block and let

[
C_t=R_t^TR_t.
]

Write the exact finite Fourier expansion

[
R_t
=
sum_{kin S_R}
widehat R_k
e^{2pi i kt/L}.
]

Then

[
C_t
=
sum_{a,bin S_R}
widehat R_a^T
widehat R_b
e^{2pi i(a+b)t/L}.
]

Therefore

[
oxed{
S_E
subseteq
S_R+S_R
pmod L.
}
]

For real rational residual fields,

[
S_R=-S_R,
]

so the same quadratic closure may be written

[
S_R-S_R.
]

The implementation exposes:

- `cyclic_support_sumset`;
- `GramHarmonicTransferReport`;
- `gram_harmonic_transfer_report`.

The report separates:

- retained harmonics;
- residual-only harmonics;
- energy-only harmonics;
- the exact quadratic closure.

The report fails if the Gram-energy support escapes that closure.

## 2. Directed harmonic loss

A finite three-state orientation control has

[
P_R=2,
qquad
P_E=1.
]

On the six-tick clock its exact lifted directed support is

[
oxed{
S_R={0,3}.
}
]

The Gram-energy field is constant:

[
oxed{
S_E={0}.
}
]

Thus

[
oxed{
S_Rsetminus S_E={3}.
}
]

The harmonic at (3) carries directed/order information that is erased by the Gram map.

The quadratic closure remains

[
S_R+S_R
=
{0,3}.
]

The energy support is therefore valid but strictly smaller.

## 3. Quadratic harmonic generation

Consider the exact scalar residual field

[
R=(1,0,-1,0)
]

on the four-clock.

Its exact Fourier support is

[
oxed{
S_R={1,3}.
}
]

The quadratic energy is

[
C_t=R_t^2=(1,0,1,0),
]

with exact support

[
oxed{
S_E={0,2}.
}
]

Thus the Gram map has generated harmonic indices absent from the directed support:

[
oxed{
S_Esetminus S_R={0,2}.
}
]

This is not a violation of the support theorem because

[
{1,3}+{1,3}
=
{0,2}
pmod4.
]

Hence the energy support exactly saturates the quadratic closure in this control.

## 4. Matched ARPL-30 control

For the declared matched noncommuting ARPL-30 synthetic carrier,

[
P_R=P_E=2.
]

The exact lifted supports are

[
oxed{
S_R=S_E={0,15}.
}
]

The quadratic closure is also

[
{0,15}.
]

Therefore:

[
S_Rcap S_E={0,15},
]

[
S_Rsetminus S_E=arnothing,
]

[
S_Esetminus S_R=arnothing.
]

In this fixture the Gram representation preserves the full period-two harmonic support, although it still does not encode directed matrix orientation by itself.

## 5. Relation to the period hierarchy

The exact period hierarchy remains

[
P_E
mid
P_R
=
P_{m behavior}
mid
P_{m word}
mid
P_{m phase}.
]

The harmonic-transfer theorem explains why the first divisibility may be strict.

Squaring/Gram formation is a nonlinear map in the time-domain coefficient field, so it can:

1. identify distinct directed residual blocks;
2. reduce the minimal period;
3. remove some directed harmonics;
4. create sum-frequency harmonics.

Therefore the PSD coupling-energy term is the correct object for the current cymatic energy operator, but it is not a complete observable for directed order dynamics.

## 6. Exact support gate

The transfer report computes exact rational harmonic support through the cyclotomic layer.

For a valid report,

[
oxed{
S_Esubseteq S_R+S_R
}
]

must hold entry-independently at the matrix-field level.

If the computed Gram support escapes the exact quadratic closure, the report raises rather than silently accepting the result.

## 7. Current tests

The branch now contains dedicated tests for:

- directed harmonic loss under Gram compression;
- quadratic generation of energy-only harmonics;
- exact support closure (S_Esubseteq S_R+S_R);
- matched ARPL-30 support retention.

At this snapshot, `tests/test_cymatics.py` contains

[
oxed{46	ext{ tests}}.
]

An independent direct Fourier sanity check on the period-four control gave:

[
S_R={1,3},
qquad
S_E={0,2},
qquad
S_R+S_R={0,2}.
]

## 8. Boundary

Established:

- exact support transfer under the finite Gram map;
- exact harmonic loss;
- exact quadratic harmonic generation;
- exact ARPL-30 matched support retention.

Not established:

- physical frequency conversion;
- nonlinear wave mixing in a material;
- a quantum transition process;
- physical energy transfer;
- a new interaction.

The result is a finite harmonic-information theorem for the current PhaseNav/BIONTOLOGY operator representation.
