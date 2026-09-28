# BIONTOLOGY Braid Validation Gate v0.2

Status: **EXPLICIT ARTIN + INVERTIBILITY VALIDATOR**

## 1. Why this exists

Ordered noncommuting words are not automatically braids.

BIONTOLOGY therefore separates three claims:

1. order matters;
2. Artin braid relations hold;
3. the generators are invertible and define a braid representation on a declared domain.

Only the third deserves braid-representation language.

## 2. Artin relations

For adjacent generators:

\[
\sigma_i\sigma_{i+1}\sigma_i
=
\sigma_{i+1}\sigma_i\sigma_{i+1}.
\]

For distant generators:

\[
\sigma_i\sigma_j
=
\sigma_j\sigma_i,
\qquad |i-j|\ge2.
\]

The executable validator checks both structural equalities over every supplied validation state.

## 3. Invertibility

For each declared generator \(g_i\), a candidate inverse \(g_i^{-1}\) must satisfy both

\[
g_i g_i^{-1}(x)=x
\]

and

\[
g_i^{-1}g_i(x)=x
\]

for every supplied state.

## 4. Reference positive control

Adjacent transpositions of a four-segment chromosome provide a standard executable model:

- sigma1 swaps positions 0 and 1;
- sigma2 swaps positions 1 and 2;
- sigma3 swaps positions 2 and 3.

They satisfy adjacent Artin relations and distant commutation.

Each transposition is self-inverse.

Thus the reference system passes the complete finite-domain gate.

## 5. Negative controls

A rotation operator deliberately substituted for a compatible generator fails the Artin check.

The same rotation supplied as a false inverse fails the inverse gate.

The validator therefore records both positive and negative evidence.

## 6. Scope

A finite-domain PASS means exactly that the supplied operators satisfy the tested braid relations and inverse identities on the supplied states.

It does not establish:

- faithfulness;
- global closure over arbitrary states;
- physical braiding;
- topological quasiparticles;
- a biological braid mechanism.

Those require separate domain-specific proof.


## 7. Invariant-domain closure gate

The representation validator now checks more than relations and inverses.

For a declared finite domain

\[
X=\{x_1,\ldots,x_N\},
\]

every generator \(g_i\) and supplied inverse \(g_i^{-1}\) must preserve the domain at the structural-signature level:

\[
\boxed{
g_i(X)\subseteq X,
\qquad
g_i^{-1}(X)\subseteq X.
}
\]

A failure is recorded as a triple containing state index, generator index and direction.

This closes a previous terminology gap: relation identities sampled on a finite state set are not sufficient to claim a representation **on** that set if generator action leaves it.

## 8. Exhaustive reference invariant domain

For four distinct chromosome segments, the reference invariant domain is the complete set of

\[
4!=24
\]

segment permutations.

Adjacent swaps \(\sigma_1,\sigma_2,\sigma_3\):

- preserve this 24-state domain;
- satisfy adjacent Artin relations on all 24 states;
- satisfy distant commutation on all 24 states;
- are self-inverse on all 24 states.

Therefore the finite-domain braid representation gate passes exhaustively on this declared invariant domain.

The earlier smaller state samples remain useful relation tests but are no longer sufficient for representation-on-domain terminology.
