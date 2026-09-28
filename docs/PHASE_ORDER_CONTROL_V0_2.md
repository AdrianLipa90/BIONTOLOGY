# BIONTOLOGY Phase-Ordered Operator Control v0.2

Status: **EXECUTABLE CONTROL LAYER — MATCHED-MULTISET ONLY**

## 1. Purpose

The existing BIONTOLOGY core establishes order-sensitive path memory when noncommuting operators act on a relational state.

The relational phase core provides exact modular observations.

This module connects the two layers through the constrained map

\[
\boxed{
\text{PhaseObservation}
\longrightarrow
\text{permutation of a frozen operator multiset}
\longrightarrow
\text{RelationalState}.
}
\]

The controller is intentionally weaker than a general policy engine. It is allowed to change execution order only.

## 2. Frozen multiset contract

Let

\[
W=\{O_1,\ldots,O_n\}
\]

denote concrete operator occurrences.

A valid phase controller returns a word

\[
w_\phi=(O_{\pi(1)},\ldots,O_{\pi(n)})
\]

for some permutation \(\pi\).

Therefore

\[
\boxed{
\operatorname{Multiset}(w_\phi)
=
\operatorname{Multiset}(W).
}
\]

The controller may not change operator parameters, insert new operators, or remove existing ones.

This is required so that an observed outcome difference can be attributed to order rather than to programme composition.

## 3. Channel bindings

Each concrete operator occurrence is bound to one declared phase channel.

The same operator object may appear more than once as multiple occurrences.

The implementation preserves duplicate occurrences by identity rather than by name.

Thus

\[
(D,D,T)
\]

is distinguished from

\[
(D,T).
\]

## 4. Exact circular alignment

For an observed phase

\[
x\in\mathbb Q/\mathbb Z
\]

and target

\[
a\in\mathbb Q/\mathbb Z,
\]

define the shortest circular distance in turns

\[
\boxed{
d_{\mathbb T}(x,a)
=
\min(|x-a|,1-|x-a|).
}
\]

The reference controller orders operator occurrences by increasing exact rational distance.

Ties are resolved deterministically by channel index and original occurrence index.

This reference rule is only one controller policy. It is not promoted as universally optimal.

## 5. Append-only provenance

After ordering, execution uses the existing BIONTOLOGY Operator and apply_word machinery.

Therefore the final state history records the actual selected word:

\[
\boxed{
\mathcal H
\gets
\mathcal H\Vert
(O_{\pi(1)},\ldots,O_{\pi(n)}).
}
\]

The phase ordering decision and the resulting transformation history remain separable objects.

## 6. Matched A/B control

To isolate the effect of ordering, compare

\[
w_\phi
\]

with a control word

\[
w_0
\]

only when

\[
\operatorname{Multiset}(w_\phi)
=
\operatorname{Multiset}(w_0)
\]

using the exact same concrete operator objects.

The executable compare_matched_orders function checks this condition before either word is run.

If it fails, evaluation stops with an error.

This operationalizes NG-006 from the no-go ledger.

## 7. Structural outcome test

For a matched pair, BIONTOLOGY executes both words from the same initial RelationalState and compares their structural signatures

\[
(\text{nodes},\text{relations}).
\]

Thus

\[
\boxed{
\text{different structural signature}
\Rightarrow
\text{order-sensitive outcome}.
}
\]

This does not by itself establish that the phase-selected order is superior.

A domain-specific metric is still required for any performance claim.

## 8. Braid boundary

The ordered-word algebra can later be tested for braid relations, but noncommutativity alone is insufficient.

A braid representation requires declared generators satisfying relations such as

\[
\sigma_i\sigma_j=\sigma_j\sigma_i
\quad
(|i-j|\ge2)
\]

and

\[
\boxed{
\sigma_i\sigma_{i+1}\sigma_i
=
\sigma_{i+1}\sigma_i\sigma_{i+1}.
}
\]

No braid-group representation is claimed in v0.2.

This is an explicit future test, not a semantic promotion.

## 9. Executable API

The reference control layer exposes:

- PhaseOrderBinding;
- PhaseRank;
- MatchedPhaseWordController;
- PhaseControlledResult;
- same_operator_multiset;
- MatchedOrderComparison;
- compare_matched_orders.

## 10. Validation

The exact controller test slice checks:

1. output is a permutation of the same operator multiset;
2. exact rational circular ranking;
3. phase-dependent order can change across observations;
4. execution history follows selected order;
5. duplicate operator occurrences are preserved;
6. invalid channel bindings fail;
7. matched A/B order differences are observable;
8. unmatched controls fail closed.

Independent incremental reconstruction result:

\[
\boxed{
8/8\ \text{controller tests PASS}
}
\]

with compile smoke PASS for the reconstructed core/phase/control slice.
