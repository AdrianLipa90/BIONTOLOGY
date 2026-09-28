# BIONTOLOGY Matched Permutation Experiments v0.2

Status: **FALSIFICATION HARNESS — EXECUTABLE DESIGN**

## 1. Goal

A phase-order claim is meaningful only if the control changes order and nothing else.

For a frozen set of concrete operator occurrences

\[
O_1,\ldots,O_n,
\]

the exhaustive matched null is the full permutation set

\[
S_n.
\]

Every candidate word contains exactly the same occurrences.

The experimental variable is therefore only

\[
\boxed{\text{operator order}.}
\]

## 2. Phase-selected word

Given a PhaseObservation, the matched phase controller produces one permutation

\[
\pi_\phi\in S_n.
\]

The experiment harness does not privilege this permutation during scoring.

It executes every allowed permutation from the same initial RelationalState.

## 3. Preregistered metric

The caller must supply:

- metric name;
- score function;
- direction: higher-is-better or lower-is-better.

The direction is part of the experiment definition, not an interpretation step after results are known.

This implements NG-007.

## 4. Exhaustive null

When

\[
n!\le M_{\max},
\]

the harness enumerates all \(n!\) occurrence-index permutations.

The phase permutation is identified inside that same set.

All other permutations form the matched control population.

Returned counts are:

- controls better than phase;
- controls equal to phase;
- controls worse than phase;
- whether phase is the unique optimum.

## 5. Negative evidence is valid output

The reference three-operator fixture deliberately demonstrates that the framework does not manufacture phase superiority.

For the same phase-selected word:

- maximizing relation count: three controls are better, two tie;
- minimizing relation count: zero controls are better, two tie.

Thus the phase word is not uniquely optimal under either direction.

This is a successful falsification-harness result, not a system failure.

## 6. Guards

The harness fails closed when:

- metric name is empty;
- factorial permutation count exceeds the declared cap;
- score is NaN or infinite.

A large operator set therefore requires a separately declared sampling design rather than silently pretending to be exhaustive.

## 7. Promotion rule

H5 may be promoted only if:

1. domain is declared;
2. operator multiset and parameters are frozen;
3. metric and direction are preregistered;
4. null construction is declared;
5. phase outcome is compared against the matched null;
6. holdout or independent replication survives.

A single favourable permutation comparison is insufficient.
