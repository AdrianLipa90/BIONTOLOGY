# Validation — Periodic Selector Refinement Activation

Date: 2026-09-28  
Repository: \`AdrianLipa90/BIONTOLOGY\`  
Branch: \`feat/relational-phase-core-v0.2\`

## Status

\[
\boxed{
\text{EXACT FINITE REFINEMENT-ACTIVATION RULE IMPLEMENTED}
}
\]

“Activation level” means the first declared refinement level whose canonical projector is compatible with a selector period. It is not a physical onset scale.

## 1. Setup

Let

\[
L_1\mid L_2\mid\cdots\mid L_n
\]

be a refinement tower with final clock \(L_n\).

Let a coefficient field on the final clock have minimal period

\[
q\mid L_n.
\]

For a coarse level \(L_j\), let

\[
E_j=U_jP_j
\]

be the canonical projector onto functions pulled back from \(\mathbb Z/L_j\mathbb Z\).

The established periodic-mask criterion is

\[
[M,E_j]=0
\iff
q\mid L_j.
\]

## 2. Refinement activation level

Define

\[
\boxed{
L_*(q)
=
\min\{L_j:q\mid L_j\}.
}
\]

Then:

- for \(L_j<L_*(q)\), the selector does not preserve that coarse/detail split;
- for every \(L_j\ge L_*(q)\) in the declared divisibility tower, the selector preserves that split.

The implementation is

\`periodic_mask_refinement_activation_level\`.

It fails closed when the tower is empty, contains non-positive levels, is not a divisibility chain, or when \(q\) is not a positive divisor of the final level.

## 3. Refinement-origin partition

A Fourier character on the final clock is assigned the earliest tower level from which it is canonically pulled back.

The periodic selector preserves every nested refinement-origin class iff it is compatible already with the first tower level:

\[
\boxed{
q\mid L_1.
}
\]

Equivalently,

\[
\boxed{
L_*(q)=L_1.
}
\]

This is exposed through

\`periodic_mask_preserves_refinement_origin_partition\`.

The branch test verifies the statement by explicit Fourier-coset/origin enumeration.

## 4. Multiple selectors

For selector periods

\[
q_1,\ldots,q_m,
\]

define

\[
\boxed{
Q=\operatorname{lcm}(q_1,\ldots,q_m).
}
\]

The combined harmonic algebra is compatible with a coarse level \(L_j\) exactly when

\[
Q\mid L_j.
\]

Thus the joint activation level is

\[
\boxed{
L_*(Q)
=
\min\{L_j:Q\mid L_j\}.
}
\]

The implementation exposes:

- \`combined_periodic_selector_period\`;
- \`combined_periodic_fourier_cosets\`.

## 5. Canonical ARPL tower

For

\[
2\to6\to30,
\]

the exact classification is:

| selector period \(q\) | activation level \(L_*(q)\) | preserves every origin class? |
|---:|---:|:---|
| 1 | 2 | yes |
| 2 | 2 | yes |
| 3 | 6 | no |
| 5 | 30 | no |
| 6 | 6 | no |
| 10 | 30 | no |
| 15 | 30 | no |
| 30 | 30 | no |

Examples for several generators:

\[
\operatorname{lcm}(2,3)=6
\Longrightarrow
L_*=6,
\]

\[
\operatorname{lcm}(2,5)=10
\Longrightarrow
L_*=30,
\]

\[
\operatorname{lcm}(2,3,5)=30
\Longrightarrow
L_*=30.
\]

The established ARPL-30 coupling-energy period is

\[
P_E=2,
\]

so

\[
L_*(2)=2.
\]

That is why its \(k\leftrightarrow k+15\) Fourier pairing preserves the full \(2\to6\to30\) refinement-origin classification.

## 6. Cross-tower executable checks

Current tests enumerate Fourier cosets and origin classes on

\[
(2,6,30),
\qquad
(3,6,12),
\qquad
(4,12,24).
\]

For every selector period dividing the final clock they verify:

1. the activation level is the first tower level divisible by \(q\);
2. the origin-preservation flag equals \(q\mid L_1\);
3. every Fourier coset has one origin class iff that flag is true.

## 7. Architectural consequence

The refinement tower now carries an exact selector-scale descriptor

\[
\boxed{
q\longmapsto L_*(q).
}
\]

For a family of coefficient fields,

\[
\boxed{
\{q_i\}
\longmapsto
Q=\operatorname{lcm}(q_i)
\longmapsto
L_*(Q).
}
\]

This answers, inside the declared finite representation:

> At which refinement level can this periodic coefficient field be represented without mixing an older coarse/detail split?

It does not answer when or where a physical process appears.

## 8. Boundary

Established:

- exact activation-level arithmetic;
- exact nested-origin preservation criterion;
- exact LCM rule for several selector periods;
- explicit Fourier-coset checks on multiple towers.

Not established:

- a physical hierarchy of scales;
- an energy threshold;
- causal emergence;
- a biological scale law;
- a universal natural fractal.
