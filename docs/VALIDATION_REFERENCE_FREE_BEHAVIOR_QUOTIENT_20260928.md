# Validation — Reference-Free Behavior Quotient

Date: 2026-09-28  
Repository: \`AdrianLipa90/BIONTOLOGY\`  
Branch: \`feat/relational-phase-core-v0.2\`

## Status

\[
\boxed{\text{REFERENCE-FREE BEHAVIOR QUOTIENT IMPLEMENTED}}
\]

This receipt validates reconstruction of the finite structural behavior quotient from residual distance geometry and cyclic phase order, without using operator-word labels.

## 1. Input geometry

For phase-selected structural transitions \(A_t\) and any fixed reference transition \(B\),

\[
R_t=A_t-B.
\]

Define

\[
D^2_{ts}
=
\|R_t-R_s\|_F^2.
\]

Because

\[
R_t-R_s=A_t-A_s,
\]

the complete distance matrix is independent of \(B\).

## 2. Behavior classes

On the declared closed validation domain,

\[
D^2_{ts}=0
\iff
A_t=A_s.
\]

Therefore zero-distance equivalence classes are exactly the finite structural behavior classes.

The executable profile assigns canonical class IDs by first phase-tick occurrence.

## 3. Quotient edges

Let \(c_t\) be the distance-derived class of phase tick \(t\).

The reference-free behavior transition multigraph is reconstructed from

\[
\boxed{
c_t\longrightarrow c_{t+1}
}
\]

for every phase tick, with cyclic wraparound.

This determines exactly:

- class counts;
- class masses;
- edge counts;
- edge masses;
- behavioral period.

No operator-word labels are required.

## 4. Agreement with the existing word-graph quotient

The existing

\`quotient_phase_word_graph_by_behavior\`

builds behavior classes from the action signatures of selected operator words.

The new distance quotient is compared against that object by the tick-induced bijection between their class labels.

The branch test verifies:

\[
\boxed{
\text{same tick partition}
}
\]

up to class relabelling,

\[
\boxed{
\text{same class counts and masses}
}
\]

and

\[
\boxed{
\text{same quotient edge counts and masses}.
}
\]

For the declared two-class noncommuting control,

\[
P_{\rm behavior}=2
\]

in both constructions.

## 5. Reference-word independence

The quotient was reconstructed using three distinct fixed references:

- the empty word;
- the frozen \((A,B)\) word;
- the reversed \((B,A)\) word.

All produced exactly the same

\`ReferenceFreeBehaviorQuotient\`.

Therefore:

\[
\boxed{
Q_{\rm behavior}^{(B)}
=
Q_{\rm behavior}^{(B')}
}
\]

for fixed-reference replacement.

## 6. Homometric no-go

Consider the exact six-clock scalar residual orbits

\[
x=(-1,-1,0,0,0,1),
\]

\[
y=(-1,0,-1,0,1,0).
\]

They have identical cyclic lag autocorrelation and identical harmonic support.

However their distance-derived behavior tick sequences differ, and so do their quotient edge sets.

Thus:

\[
\boxed{
a_\ell
\text{ does not determine }
Q_{\rm behavior}.
}
\]

The reference-free quotient retains labelled relational structure that lag averaging discards.

## 7. Deliberate information loss

The reference-free quotient does **not** reconstruct:

- concrete operator permutations;
- operator names;
- syntactic word multiplicity inside one behavior class;
- the full \`PhaseWordGraph\`.

Therefore the information hierarchy includes the strict distinction:

\[
\boxed{
\text{word syntax}
\longrightarrow
\text{behavior quotient}
}
\]

where the reverse map is not generally available.

The distance route reaches the behavior quotient directly:

\[
\boxed{
D^2
+
\text{cyclic tick order}
\longrightarrow
Q_{\rm behavior}.
}
\]

## 8. Current implementation

Public API:

- \`ReferenceFreeBehaviorClass\`;
- \`ReferenceFreeBehaviorEdge\`;
- \`ReferenceFreeBehaviorQuotient\`;
- \`reference_free_behavior_quotient\`.

At this snapshot,

\`tests/test_cymatics.py\`

contains

\[
\boxed{81\text{ tests}}.
\]

## 9. Boundary

This quotient is finite-domain structural behavior.

It does not establish:

- global operator equality;
- physical state equivalence;
- biological equivalence;
- physical observability;
- a universal quotient outside the declared validation domain.

Its value is exact and narrower: behavior classes and phase adjacency can be reconstructed without a reference word and without preserving syntactic operator identities.
