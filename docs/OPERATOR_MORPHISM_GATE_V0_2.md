# BIONTOLOGY Finite Operator Morphism Gate v0.2

Status: EXECUTABLE FINITE-DOMAIN COMMUTING-DIAGRAM VALIDATOR

## 1. Purpose

The BIONTOLOGY isomorphism programme requires more than common encodings or similar state descriptions.

For two declared systems \(A\) and \(B\), a candidate state map

\[
F:X_A\to X_B
\]

must be tested against corresponding operators.

For every declared operator name \(i\),

\[
\boxed{
F(O_i^A(x))
=
O_i^B(F(x))
}
\]

must hold on every declared source state.

The executable gate implements this test directly.

## 2. Declared finite domains

The validator accepts:

- a finite source domain \(X_A\);
- a finite target domain \(X_B\);
- canonical key functions for each domain;
- named deterministic operator families;
- a forward map \(F\);
- optionally, an inverse map \(F^{-1}\).

Canonical keys make equality and domain membership explicit.

Duplicate canonical keys fail closed because they make the declared finite domain ambiguous.

## 3. Closure

Before promotion, operator action must remain inside the declared domain:

\[
O_i^A(X_A)\subseteq X_A
\]

and

\[
O_i^B(X_B)\subseteq X_B.
\]

The forward map must also satisfy

\[
F(X_A)\subseteq X_B.
\]

Any closure failure blocks the homomorphism verdict.

## 4. Operator signature

The declared source and target operator-name sets must agree.

A shared state encoding with different operator signatures is not treated as the same dynamical algebra.

## 5. Homomorphism

The report marks homomorphism PASS only when:

1. canonical source/target domains are unambiguous;
2. operator signatures match;
3. source operators preserve the source domain;
4. target operators preserve the target domain;
5. the forward map remains inside the target domain;
6. every declared commuting diagram closes.

This operationalizes the HOMOMORPHISM_VERIFIED rung of the isomorphism programme on a finite declared domain.

## 6. Embedding

Injectivity is tested separately.

A commuting but noninjective map can be a homomorphism but is not promoted to an embedding.

Thus:

\[
\boxed{
\text{embedding}
=
\text{homomorphism}
+
\text{injective forward map}.
}
\]

## 7. Bijective homomorphism

Surjectivity is also reported separately.

The gate therefore distinguishes:

- homomorphism;
- injective embedding;
- bijective homomorphism.

A bijective state map is not enough when operator diagrams fail.

## 8. Conservative isomorphism promotion

The executable isomorphism verdict additionally requires an explicitly supplied inverse map.

Both round trips are checked:

\[
F^{-1}(F(x))=x
\]

for every source state, and

\[
F(F^{-1}(y))=y
\]

for every target state.

Hence the executable promotion rule is

\[
\boxed{
\text{finite-domain operator isomorphism}
=
\text{bijective homomorphism}
+
\text{explicit two-sided inverse round trip}.
}
\]

This is deliberately conservative.

## 9. Negative controls

The test suite includes independent failure modes:

- bijective map with a noncommuting target operator;
- commuting but noninjective map;
- source/target domain closure failure;
- operator-signature mismatch;
- bijective homomorphism without a declared inverse;
- duplicate canonical state keys.

Each case is expected to remain below the isomorphism rung.

## 10. Scope boundary

This module validates operator dynamics under declared canonical state keys.

It does not automatically establish:

- preservation of every labelled relation in the source/target semantics;
- a global unrestricted isomorphism;
- category equivalence;
- physical identity;
- biological identity.

Relational preservation and operator commuting must be combined explicitly when a stronger BIONTOLOGY isomorphism claim is attempted.

## 11. Next gate

The next useful integration is to combine:

\[
\boxed{
\text{state relation preservation}
+
\text{operator commuting}
}
\]

into one finite relational-system morphism report.

That combined gate should reuse the existing preserves_relations function and this operator morphism validator rather than introducing another parallel notion of isomorphism.
