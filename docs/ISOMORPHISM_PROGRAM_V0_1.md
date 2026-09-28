# Biontology Isomorphism Programme v0.1

## 1. Goal

The programme tests whether apparently different systems share the same relational transformation algebra after explicit domain translation.

For systems `A` and `B`, a candidate map

\[
F:X_A\to X_B
\]

is tested against commuting diagrams rather than visual resemblance.

For each admitted operator `O`:

\[
F(O_A(x))\stackrel{?}{=}O_B(F(x)).
\]

## 2. Evidence ladder

A cross-domain correspondence is labelled:

- `ANALOGY` — qualitative resemblance only;
- `ENCODING` — states can be represented in a common format;
- `HOMOMORPHISM_CANDIDATE` — some operations commute in tested cases;
- `HOMOMORPHISM_VERIFIED` — declared operation set commutes on the tested domain;
- `ISOMORPHISM_CANDIDATE` — bijection and inverse are proposed;
- `ISOMORPHISM_VERIFIED` — bijection and both-direction preservation are demonstrated on the declared domain;
- `CATEGORY_EQUIVALENCE_CANDIDATE/VERIFIED` — presentation-level differences are quotiented appropriately.

No lower rung may be silently promoted to a higher rung.

## 3. DNA first test family

The first operator family uses structural genome transformations:

\[
D\leftrightarrow\text{duplication},\quad
I\leftrightarrow\text{inversion},\quad
T\leftrightarrow\text{translocation},\quad
R\leftrightarrow\text{recombination}.
\]

The test is not `prime <-> nucleotide`. The target is preservation of structural relations and operator composition.

For a biological state `x` and Biontology representation `F(x)`, test:

\[
F(Dx)=\widehat D F(x),
\]

and analogously for `I,T,R`, followed by all admissible words up to a bounded depth.

## 4. Cross-domain families

Candidate domains include:

- DNA/chromosomal structure;
- RNA and regulatory networks;
- chemical reaction networks;
- dynamical physical networks;
- memory/state-transition systems;
- distributed computational systems;
- cryptographic evolutionary search;
- cognitive/semantic relation graphs.

Each domain requires its own declared state space, observation algebra, admissible operator set, and falsification criteria.

## 5. Prime / twin / dyadic trajectory programme

Current NOEMA/DNCrypt experiments motivate a separate state-controller hypothesis based on

\[
\{g_n,h_m,v_2(p+1)\}
\]

projected over nested shells

\[
\{6,30,210,2310\}.
\]

Previous tests rule out several simple reductions. The surviving research direction is not absolute phase magnitude but **state-dependent ordering of noncommutative transformations**.

This is an experimental controller hypothesis, not part of the Biontology axioms.

## 6. Minimal falsification suite

For every claimed cross-domain isomorphism:

1. freeze the source and target state definitions;
2. freeze the observation algebra;
3. freeze operator semantics;
4. enumerate commuting-diagram tests;
5. test inverse preservation when claiming isomorphism;
6. test nontrivial negative controls;
7. identify collisions / information loss;
8. preserve provenance for every failed case;
9. state the exact domain over which the result holds;
10. prohibit extrapolation beyond that domain without a new test.

## 7. v0.2 phase-bridge update

The earlier prime/twin/dyadic controller paragraph is retained as historical context, but the current executable arithmetic bridge is narrower and more explicit.

On-Primes exports verified channel records

\[
(p,e_p,\rho_p,w_p)
\]

through the versioned schema

biontology.arpl-channel-record/v1.

BIONTOLOGY consumes those records without recomputing prime arithmetic and reconstructs:

- exact modular phase channels;
- the finite LCM refinement tower;
- phase hit vectors;
- phase-selected operator words.

The shared multi-h corpus currently validates five base separations

\[
h\in\{6,12,18,30,42\}
\]

and 26 active channel records.

This establishes a tested ENCODING / commuting-record bridge on the declared finite corpus. It does **not** establish an isomorphism between arithmetic and another domain.

## 8. Dynamic commuting diagrams

The v0.2 programme now distinguishes three maps that must be tested separately:

\[
\text{domain state}
\to
\text{phase observation},
\]

\[
\text{phase observation}
\to
\text{operator word},
\]

\[
\text{operator word}
\to
\text{structural behavior}.
\]

A cross-domain claim must identify which of these maps is proposed to commute.

Matching only the phase encoding does not imply matching operator algebra or matching behavioral quotient.

Likewise, matching selected words does not imply matching structural action.

This layered criterion is now the preferred route for future DNA, chemistry, memory, and physical-network tests.


## 9. First validated finite-domain operator isomorphism

The reference chromosome encoder now provides the first executable PASS above the ENCODING rung.

Declared source domain:

\[
24
\]

permutations of four distinct reference segments.

Declared target domain:

their RelationalState chain encodings.

Forward map:

\[
F=\operatorname{encode\_chromosome}.
\]

Inverse map:

\[
F^{-1}=\operatorname{decode\_chromosome}.
\]

Declared operator family:

three adjacent transpositions

\[
\sigma_1,\sigma_2,\sigma_3.
\]

Exhaustive validation gives:

- 24/24 state round trips PASS;
- 72/72 operator commuting diagrams PASS;
- injectivity PASS;
- surjectivity PASS;
- explicit inverse PASS.

Therefore the correct evidence label is:

\[
\boxed{
\text{FINITE-DOMAIN OPERATOR ISOMORPHISM VERIFIED}
}
\]

for this reference representation.

A wrong-lift negative control preserves the state bijection but breaks all 24 tested \(\sigma_1\) commuting diagrams.

This establishes that the validator is testing dynamics, not merely state relabelling.

The result is an isomorphism between two executable representations of the same abstract chromosome permutation system. It is not yet a cross-domain biological isomorphism.
