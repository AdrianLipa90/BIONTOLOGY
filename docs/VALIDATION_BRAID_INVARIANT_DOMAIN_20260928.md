# BIONTOLOGY Invariant-Domain Braid Validation — 2026-09-28

Repository: AdrianLipa90/BIONTOLOGY
Branch: feat/relational-phase-core-v0.2

## Domain

Four distinct chromosome segments generate the exhaustive finite domain of all

\[
4!=24
\]

ordered permutations.

## Positive control

Generators:

\[
\sigma_1,\sigma_2,\sigma_3
\]

are adjacent transpositions.

Independent exhaustive recomputation over all 24 states gives:

- adjacent Artin relation failures: 0;
- distant commutation failures: 0;
- two-sided self-inverse failures: 0;
- finite-domain closure failures: 0.

Therefore the strengthened finite-domain braid representation gate is satisfied on the complete permutation domain.

## Wrong-inverse control

Using rotate-left as the supplied inverse of \(\sigma_1\):

- closure failures: 0;
- inverse failures: 24/24 states.

This isolates the inverse defect from domain-invariance defects.

## Noninvariant-domain control

Using only the singleton state (a,b,c,d) with generator \(\sigma_1\):

- relation gate: PASS for the one-generator family;
- two-sided self-inverse relation: PASS;
- generator closure: FAIL;
- inverse closure: FAIL.

Therefore the singleton set is not admitted as a finite representation domain.

## Phase-braid layer

Binding \(\sigma_1,\sigma_2,\sigma_3\) to the canonical phase channels with moduli \(2,3,5\) and targets \(1,1,2\) gives:

- common phase modulus: 30;
- distinct phase-selected braid words: 4;
- distinct behavioral classes on the 24-state invariant domain: 4;
- behavioral period: 30.

## CI boundary

Observed GitHub Actions jobs continue to terminate before workflow steps execute, so no new GitHub CI PASS is claimed.

The combinatorial braid/domain facts above were independently recomputed exhaustively.
