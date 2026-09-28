# Validation — Parity / Refinement Compatibility Gate

Date: 2026-09-28  
Repository: \`AdrianLipa90/BIONTOLOGY\`  
Branch: \`feat/relational-phase-core-v0.2\`

## Result

Let \(L\) be a positive even fine clock and let

\[
c\mid L
\]

be a canonical coarse clock.

Let \(U\) be the canonical pullback, \(P\) the fiber-average projection, and

\[
D=I-UP
\]

the refinement-detail projector.

Let \(\Pi_{\rm odd}\) be multiplication by the indicator of odd fine-clock sites.

Then

\[
\boxed{
[D,\Pi_{\rm odd}]=0
\iff
2\mid c.
}
\]

For odd \(c\),

\[
\boxed{
\|[D,\Pi_{\rm odd}]\|_F^2
=
\frac{c}{2}.
}
\]

This is an exact finite theorem for the declared canonical refinement maps.

## Proof by refinement fibers

The fiber over residue \(r\in\mathbb Z/c\mathbb Z\) is

\[
\{r+jc:0\le j<L/c\}.
\]

The operator \(UP\) is the orthogonal projector, under counting measure, onto functions constant on each fiber.

If \(c\) is even, adding \(c\) preserves parity. Therefore every refinement fiber lies entirely in one parity class. Multiplication by \(\Pi_{\rm odd}\) preserves the fiber-constant subspace and its orthogonal complement, so

\[
[UP,\Pi_{\rm odd}]=0
\]

and hence

\[
[D,\Pi_{\rm odd}]=0.
\]

If \(c\) is odd, then \(L/c\) is even because \(L\) is even. Parity alternates along every fiber.

On one fiber of size

\[
b=L/c,
\]

the averaging projector is

\[
Q=\frac1bJ_b.
\]

Exactly half the sites have parity \(0\) and half parity \(1\). For the parity diagonal \(R\),

\[
[Q,R]_{ij}
=
\frac{r_j-r_i}{b}.
\]

There are

\[
2\left(\frac b2\right)^2
=
\frac{b^2}{2}
\]

ordered pairs with opposite parity, each contributing \(1/b^2\) to the squared Frobenius norm. Thus one fiber contributes

\[
\frac12.
\]

There are \(c\) disjoint fibers, so

\[
\|[Q,R]\|_F^2
=
\frac c2.
\]

Since \(D=I-Q\),

\[
[D,R]=-[Q,R],
\]

and therefore

\[
\boxed{
\|[D,\Pi_{\rm odd}]\|_F^2
=
\frac c2
}
\]

for odd \(c\).

## Fourier equivalent

Fine-clock characters inherited from the coarse clock satisfy

\[
k\equiv0\pmod{L/c}.
\]

Parity coupling sends

\[
k\longmapsto k+\frac L2.
\]

The inherited-character subgroup is preserved iff

\[
\frac{L}{c}
\mid
\frac L2,
\]

which is equivalent to

\[
\boxed{
2\mid c.
}
\]

Thus the time-domain fiber proof and Fourier selection-rule proof agree exactly.

## ARPL tower

For

\[
2\to6\to30,
\]

both coarse clocks \(2\) and \(6\) are even. Therefore parity/half-clock coupling respects both refinement boundaries.

This explains structurally why the previously derived

\[
k\longleftrightarrow k+15
\]

selection rule preserves refinement origin on the ARPL-30 tower.

An odd coarse clock does not have this property. For example, on \(5\to30\),

\[
[D_{5\to30},\Pi_{\rm odd}]\ne0
\]

and

\[
\|[D_{5\to30},\Pi_{\rm odd}]\|_F^2
=
\frac52.
\]

## Implementation

Helpers:

- \`parity_refinement_is_compatible(coarse_modulus, fine_modulus)\`;
- \`parity_refinement_commutator_frobenius_squared(coarse_modulus, fine_modulus)\`.

The first fails closed on odd fine clocks because the declared half-clock parity character is unavailable there.

## Validation

The theorem was checked directly against exact finite matrices for every divisor of

\[
L\in\{6,10,12,18,30\}.
\]

For every tested \(c\mid L\),

\[
[D,\Pi_{\rm odd}]=0
\]

occurred exactly when \(c\) was even.

For every odd tested \(c\),

\[
\|[D,\Pi_{\rm odd}]\|_F^2
=
\frac c2
\]

exactly, using rational arithmetic.

A compatible local cymatics reconstruction including this gate recorded

\[
\boxed{26/26\text{ PASS}}.
\]

The whole-repository BIONTOLOGY regression remains a separate gate.

## Boundary

This is a finite algebraic compatibility criterion between canonical refinement and parity-selective multiplication.

It is not a physical parity law, a physical scale-selection theorem, or evidence that natural systems must use even refinement clocks.

Its project-level use is fail-closed: parity/half-clock coupling may be declared refinement-preserving only across even coarse clocks.
