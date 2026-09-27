# Biontology Foundations v0.1

Status: **FOUNDATION CANDIDATE — NOT CANONICAL**

## 1. Scope

Biontology studies systems whose identity is constituted by relations and by transformations of those relations. The term is intentionally broader than conventional biology. Classical living systems are one important realization; they are not the definition of the field.

The formal programme begins with the smallest distinction that can support a relation and builds upward without assuming cells, genes, carbon chemistry, consciousness, or any particular physical substrate.

## 2. Relational zero

Fix an observation algebra `Omega`, meaning the declared family of relational observables used to distinguish states.

For states `x,y`, define the relational displacement vector

\[
\Delta_\Omega(x,y).
\]

The **relational zero class** is

\[
[x]_0^\Omega = \{y:\Delta_\Omega(x,y)=0\}.
\]

Thus zero is not introduced as an isolated physical substance. It is the boundary of no detectable difference relative to the declared relational observables.

Changing `Omega` may refine or coarsen the zero class. Every theorem must therefore state the observation algebra under which equality or zero is claimed.

## 3. Relation

A typed relation is a morphism

\[
r:x\xrightarrow{\lambda,\omega,\varphi}y,
\]

where `lambda` is a semantic/type label, `omega` an optional weight or distance, and `varphi` an optional orientation/phase coordinate.

A finite relational substrate is a labelled directed multigraph

\[
G=(V,E,\ell).
\]

Graph encodability is the **weak representation level** only. It does not establish dynamical equivalence.

## 4. Biontological system

A Biontological system is the tuple

\[
\mathcal B=(X,\mathcal R,\mathcal O,\mathcal H,\mathcal V),
\]

with:

- `X`: admissible states;
- `R`: typed relations present in or between states;
- `O`: admissible partial transformation operators;
- `H`: append-only provenance/history;
- `V`: optional viability/stability predicates or functionals.

Operators may be partial: not every transformation is valid on every state.

## 5. Organization

Organization is relational closure sufficient to distinguish a subsystem from its complement under the declared observation algebra.

For `S subset X`, an organization boundary is not required to be spatial. It may be informational, causal, topological, semantic, chemical, computational, or physical.

## 6. Dynamics

A trajectory is

\[
x_0\xrightarrow{O_1}x_1\xrightarrow{O_2}\cdots\xrightarrow{O_n}x_n.
\]

The operator word is

\[
w=O_n\cdots O_2O_1.
\]

Dynamics are **order-sensitive** whenever

\[
O_j\circ O_i(x)\neq O_i\circ O_j(x)
\]

for some admissible `x`. In that case the operator algebra is noncommutative on that domain.

## 7. Memory

Memory is defined operationally as retained dependence on transformation history.

A system has **path memory** on domain `D` when there exist two words `w_1,w_2` with the same operator multiset but different order such that

\[
w_1(x)\neq w_2(x)
\]

for some `x in D`.

This definition separates memory from storage medium. DNA, an append-only log, a hysteretic material, an orbital configuration, or a distributed state machine may all realize path memory through different substrates.

## 8. Mutation and transformation

A mutation is any admissible operator that changes relational structure while preserving the system's type constraints.

The first explicit mutation alphabet is

\[
\mathcal O_{DITR}=\{D,I,T,R\},
\]

with abstract classes:

- `D` — duplication;
- `I` — inversion;
- `T` — translocation;
- `R` — recombination.

These names are operator classes, not claims that every system literally contains DNA.

An ordered mutation word is

\[
w=o_1o_2\ldots o_k.
\]

If the operators do not commute, the word is information-bearing even when its unordered multiset is fixed.

## 9. Reproduction

A reproduction map from system `B` to `B'` is a structure-preserving map

\[
F:\mathcal B\to\mathcal B'
\]

that preserves a declared subset of relations and invariants.

Reproduction need not mean exact copying. The preservation contract must be stated explicitly: topology, operator algebra, semantic labels, conserved quantities, phase relations, error bounds, or other invariants.

## 10. Selection and stability

Let `V(x)` be a declared viability/stability functional or predicate. Selection is a rule that changes the persistence or reproduction rate of states or transformations as a function of `V` and environment/context.

No universal `V` is assumed in v0.1.

## 11. Levels of equivalence

Biontology distinguishes at least four levels:

1. **Encoding:** a state can be represented as relational data.
2. **Homomorphism:** selected relations/operations are preserved.
3. **Isomorphism:** a bijection preserves the declared relational and operator structure in both directions.
4. **Categorical equivalence:** systems differ in presentation but are equivalent up to structure-preserving transformations/natural isomorphism.

Claims must name the level actually demonstrated.

## 12. Universal research question

The weak statement

\[
\text{finite system}\to\text{labelled graph}
\]

is unsurprising. The substantive Biontology question is whether there exists, for broad classes of systems `S`, a representation

\[
F_S:\mathcal A(S)\to\mathcal A_{\rm Bion}
\]

such that

\[
F_S(O_2\circ O_1(x))
=
\widehat O_2\circ\widehat O_1(F_S(x))
\]

for the operators and invariants that matter to the system's actual dynamics.

That is the central falsifiable programme.

## 13. Foundation chain

The current conceptual chain is

\[
\boxed{
0\to R\to O\to M\to D\to T\to S
}
\]

where:

- `0` — relational null boundary;
- `R` — relation;
- `O` — organization;
- `M` — memory/provenance;
- `D` — dynamics;
- `T` — transformation/reproduction;
- `S` — selection/stability.

The arrows denote dependency in the formal construction, not a chronological claim about the history of the universe or the origin of life.