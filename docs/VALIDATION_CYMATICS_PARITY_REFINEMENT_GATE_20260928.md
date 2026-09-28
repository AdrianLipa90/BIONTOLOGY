# Validation — Parity / Refinement Compatibility Gate

Date: 2026-09-28  
Repository: `AdrianLipa90/BIONTOLOGY`  
Branch: `feat/relational-phase-core-v0.2`

## Result

Let (L) be a positive even fine clock and let

[
cmid L
]

be a canonical coarse clock.

Let (U) be the canonical pullback, (P) the fiber-average projection, and

[
D=I-UP
]

the refinement-detail projector.

Let

[
Pi_{m odd}
]

be multiplication by the indicator of odd fine-clock sites.

Then

[
oxed{
[D,Pi_{m odd}]=0
iff
c 	ext{is even}.
}
]

For odd (c),

[
oxed{
|[D,Pi_{m odd}]|_F^2
=
rac{c}{2}.
}
]

This is an exact finite theorem for the declared canonical refinement maps.

## Proof

The fiber over residue (rinmathbb Z/cmathbb Z) is

[
{r+jc:0le j<L/c}.
]

The operator (UP) is the orthogonal projector, under counting measure, onto functions that are constant on each such fiber.

If (c) is even, every point in one fiber has the same parity because adding (c) does not change parity. Therefore multiplication by (Pi_{m odd}) preserves every fiber-constant subspace and its orthogonal complement. Hence

[
[UP,Pi_{m odd}]=0
]

and therefore

[
[D,Pi_{m odd}]=0.
]

If (c) is odd, then (L/c) is even because (L) is even. Parity alternates along every fiber.

On one fiber of size

[
b=L/c,
]

the averaging projector is

[
Q=rac1bJ_b.
]

Exactly half the sites have parity (0) and half parity (1). For the parity diagonal (R), the commutator entries are

[
[Q,R]_{ij}
=
rac{r_j-r_i}{b}.
]

There are

[
2left(rac b2ight)^2
=
rac{b^2}{2}
]

ordered pairs with opposite parity, each contributing (1/b^2) to the squared Frobenius norm.

Thus one fiber contributes

[
rac12.
]

There are (c) disjoint fibers, so

[
|[Q,R]|_F^2
=
rac c2.
]

Since (D=I-Q),

[
[D,R]=-[Q,R],
]

and therefore

[
oxed{
|[D,Pi_{m odd}]|_F^2
=
rac c2
}
]

for odd (c).

## Fourier equivalent

Fine-clock characters inherited from the coarse clock satisfy

[
kequiv0pmod{L/c}.
]

Parity coupling sends

[
klongmapsto k+rac L2.
]

The inherited-character subgroup is preserved iff

[
rac{L}{c}
mid
rac L2,
]

which is equivalent to

[
oxed{2mid c}.
]

Thus the time-domain fiber proof and the Fourier selection-rule proof agree exactly.

## ARPL tower

For

[
2	o6	o30,
]

both coarse clocks (2) and (6) are even. Therefore parity/half-clock coupling respects both refinement boundaries.

This explains structurally why the previously derived (kleftrightarrow k+15) selection rule preserves refinement origin on the ARPL-30 tower.

An odd coarse clock would not have this property.

For example, on (5	o30),

[
[D_{5	o30},Pi_{m odd}]
e0
]

and

[
|[D_{5	o30},Pi_{m odd}]|_F^2
=
rac52.
]

## Implementation

New helpers:

- `parity_refinement_is_compatible(coarse_modulus, fine_modulus)`;
- `parity_refinement_commutator_frobenius_squared(coarse_modulus, fine_modulus)`.

The first fails closed on odd fine clocks because a half-clock parity character is not available in the declared form.

## Validation

The theorem was checked directly against the exact finite matrices for every divisor of

[
Lin{6,10,12,18,30}.
]

For every tested divisor (cmid L):

[
[D,Pi_{m odd}]=0
]

occurred exactly when (c) was even.

For every odd tested (c):

[
|[D,Pi_{m odd}]|_F^2
=
rac c2
]

exactly, using rational arithmetic.

Current local compatible cymatics suite:

[
oxed{26/26	ext{ PASS}}.
]

The whole-repository BIONTOLOGY regression remains a separate gate.

## Boundary

This is a finite algebraic compatibility criterion between one canonical refinement construction and parity-selective multiplication.

It is not a physical parity law, a physical scale-selection theorem, or evidence that natural systems must use even refinement clocks.

Its project-level value is as a fail-closed design rule: a parity/half-clock coupling may be declared refinement-preserving only across even coarse clocks.
