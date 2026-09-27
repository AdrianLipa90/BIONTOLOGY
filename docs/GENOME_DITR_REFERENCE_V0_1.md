# Genome D/I/T/R reference domain v0.1

Status: **FORMAL REFERENCE MODEL — NOT A CLAIM OF COMPLETE BIOLOGICAL GENOME DYNAMICS**

## Purpose

This fixture is the first executable Biontology commuting-diagram family. It asks a precise question: can the structural operator classes duplication, inversion, translocation, and recombination be represented in the same relational algebra without losing operator order?

The domain is deliberately finite and typed. A chromosome is an ordered word of uniquely identified oriented segments.

\[
C=(s_1^{\epsilon_1},\ldots,s_n^{\epsilon_n}),\qquad \epsilon_i\in\{-1,+1\}.
\]

## Operator classes

`D` duplicates a selected segment with a new lineage-qualified identity.

`I` reverses a selected interval and flips segment orientation.

`T` moves a selected segment to another position.

`R` keeps a prefix of the receiver and joins a namespaced suffix from a donor chromosome.

These are structural operator classes. Real chromosome biology contains additional mechanisms, constraints, repair processes, stochasticity, sequence dependence, and context not represented by this v0.1 fixture.

## Relational encoding

A chromosome is encoded as a directed path

\[
\mathrm{START}\to s_1\to s_2\to\cdots\to s_n\to\mathrm{END}
\]

with orientation carried in the segment node identity. On this declared reference domain the encoder and decoder are inverse.

For each operator `O`, define a lifted relational operator `O_hat`. The conformance condition is the commuting diagram

\[
F(O(C))=\widehat O(F(C)).
\]

Passing this test proves exact equivalence only for the declared reference domain and operator implementation. It does not prove that all molecular biology is captured.

## Order / memory test

With four operators fixed to one parameter set, all 24 permutations are evaluated. More than one terminal state demonstrates that the unordered multiset `{D,I,T,R}` is insufficient to represent the transformation history.

Thus the reference suite tests the Biontology proposition:

\[
\text{noncommuting transformation order}\Rightarrow\text{path information}.
\]

## Next biological gate

Move from the abstract ordered-segment fixture to empirical structural-variant data with explicit breakpoint coordinates and orientation, then test whether the same operator words reconstruct observed before/after states without ad-hoc per-case rules.