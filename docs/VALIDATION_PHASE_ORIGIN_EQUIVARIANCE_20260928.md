# BIONTOLOGY Phase-Origin Translation Equivariance — Validation Receipt

Date: 2026-09-28
Repository: AdrianLipa90/BIONTOLOGY
Branch: feat/relational-phase-core-v0.2

## Generic phase law

Reference moduli and targets:

\[
(2,1),\quad(3,1),\quad(5,2).
\]

Common modulus:

\[
L=30.
\]

A target translation by \(-7\) was compared against a time translation by \(+7\).

For every

\[
r=0,\ldots,29,
\]

the following were independently checked:

\[
\operatorname{hits}_{L[-7]}(r)
=
\operatorname{hits}_{L}(r+7),
\]

and the exact phase-to-target ranking produced identical operator-occurrence permutations.

Result:

\[
\boxed{
30/30\ \text{full-clock ticks PASS}.
}
\]

## Algebraic reason

For one channel with modulus \(q\) and target \(a\),

\[
r\equiv a-k\pmod q
\]

iff

\[
r+k\equiv a\pmod q.
\]

For the reference controller, circular distance on \(\mathbb Q/\mathbb Z\) is translation invariant, so the same equivalence holds for ranking, not only hit bits.

## Shared ARPL corpus check

The shared multi-h corpus contains \(h=6\) and \(h=12\) cases with common active channels

\[
p=5,7,11,13,19.
\]

Their periods and exact correction weights are unchanged, while every target phase at \(h=12\) equals the \(h=6\) target minus one local clock tick.

Therefore:

\[
\boxed{
L_{h=12}
=
L_{h=6}.\operatorname{shift\_targets}(-1)
}
\]

for the imported BIONTOLOGY phase laws.

Both common clocks have modulus

\[
90.
\]

## Consequence

A common target translation changes phase origin, not the finite controller dynamics up to cyclic time translation.

Therefore common modulus and cyclic word-graph statistics are invariant under this rebasing for the declared controller policy.

## Boundary

This receipt does not assert conjugacy for arbitrary controller policies or arbitrary parameter changes.
