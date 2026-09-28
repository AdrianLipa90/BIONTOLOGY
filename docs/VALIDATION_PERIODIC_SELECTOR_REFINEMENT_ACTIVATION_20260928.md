# Validation — Periodic Selector Refinement Activation

Date: 2026-09-28  
Repository: `AdrianLipa90/BIONTOLOGY`  
Branch: `feat/relational-phase-core-v0.2`

## Status

[
oxed{	ext{EXACT FINITE REFINEMENT-ACTIVATION RULE IMPLEMENTED}}
]

This receipt concerns periodic coefficient/selective fields on a declared nested finite phase-clock tower. “Activation level” means the first refinement level whose canonical projector is compatible with the selector period. It is not a physical onset scale.

## 1. Setup

Let

[
L_1mid L_2midcdotsmid L_n
]

be a refinement tower, with final clock (L_n).

Let a coefficient field on the final clock have minimal period

[
qmid L_n.
]

For a coarse level (L_j), let

[
E_j=U_jP_j
]

be the canonical projector onto functions pulled back from (mathbb Z/L_jmathbb Z).

The already established periodic-mask criterion is

[
[M,E_j]=0
iff
qmid L_j.
]

## 2. Refinement activation level

Define

[
oxed{
L_*(q)
=
min{L_j:qmid L_j}.
}
]

Then:

- for (L_j<L_*(q)), the selector does not preserve that coarse/detail split;
- for every (L_jge L_*(q)) in the declared divisibility tower, the selector preserves that split.

The implementation is:

`periodic_mask_refinement_activation_level`.

It fails closed when:

- the tower is empty;
- a level is non-positive;
- the levels do not form a divisibility chain;
- (q) is not a positive divisor of the final level.

## 3. Refinement-origin partition

A Fourier character on the final clock is assigned the earliest tower level from which it is canonically pulled back.

The periodic selector preserves every nested refinement-origin class iff it is already compatible with the first tower level:

[
oxed{
qmid L_1.
}
]

Equivalently,

[
oxed{
L_*(q)=L_1.
}
]

This is exposed through:

`periodic_mask_preserves_refinement_origin_partition`.

The branch test verifies the statement by explicit Fourier-coset enumeration, not merely by rechecking the arithmetic condition.

## 4. Multiple selectors

For selector periods

[
q_1,ldots,q_m,
]

define the joint period

[
oxed{
Q=operatorname{lcm}(q_1,ldots,q_m).
}
]

The combined harmonic algebra is compatible with a coarse level (L_j) exactly when

[
Qmid L_j.
]

Thus the joint activation level is

[
oxed{
L_*(Q)
=
min{L_j:Qmid L_j}.
}
]

The implementation exposes:

- `combined_periodic_selector_period`;
- `combined_periodic_fourier_cosets`.

## 5. Canonical ARPL tower

For

[
2	o6	o30,
]

the exact classification is:

| selector period (q) | activation level (L_*(q)) | preserves every origin class? |
|---:|---:|:---|
| 1 | 2 | yes |
| 2 | 2 | yes |
| 3 | 6 | no |
| 5 | 30 | no |
| 6 | 6 | no |
| 10 | 30 | no |
| 15 | 30 | no |
| 30 | 30 | no |

Examples for multiple generators:

[
operatorname{lcm}(2,3)=6
quadRightarrowquad
L_*=6,
]

[
operatorname{lcm}(2,5)=10
quadRightarrowquad
L_*=30,
]

[
operatorname{lcm}(2,3,5)=30
quadRightarrowquad
L_*=30.
]

The previously established ARPL-30 coupling-energy period is

[
P_E=2,
]

so it activates already at the first level:

[
L_*(2)=2.
]

That is the exact reason its (kleftrightarrow k+15) Fourier pairing preserves the full (2	o6	o30) origin classification.

## 6. Cross-tower executable checks

The current tests enumerate Fourier cosets and origin classes on:

[
(2,6,30),
qquad
(3,6,12),
qquad
(4,12,24).
]

For every selector period dividing the final clock they verify:

1. the computed activation level is the first tower level divisible by (q);
2. the origin-preservation flag equals (qmid L_1);
3. every Fourier coset has one origin class iff the flag is true.

A separate arithmetic sweep checked the divisor-based compatibility rule across clock sizes through (L=60), with no counterexample.

## 7. Architectural consequence

The refinement tower now carries an exact selector-scale descriptor:

[
oxed{
q
longmapsto
L_*(q).
}
]

For a family of coupling fields:

[
oxed{
{q_i}
longmapsto
Q=operatorname{lcm}(q_i)
longmapsto
L_*(Q).
}
]

This gives a deterministic answer to:

> At which declared refinement level can this periodic coupling be represented without mixing the older coarse/detail split?

It does not answer when or where a physical process appears.

## 8. Validation boundary

Established:

- exact arithmetic activation-level rule;
- exact nested-origin preservation criterion;
- exact LCM rule for several selector periods;
- explicit Fourier-coset tests on multiple towers.

Not established:

- a physical hierarchy of scales;
- an energy threshold;
- a causal emergence scale;
- a biological scale law;
- a universal natural fractal.

The result is finite representation theory for the current PhaseNav/BIONTOLOGY refinement machinery.
