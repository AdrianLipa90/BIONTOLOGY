# BIONTOLOGY — Technical Monograph v1.0

**Repository:** \`AdrianLipa90/BIONTOLOGY\`  
**Baseline main commit:** \`5afbc400212c10b240a7e75810f3587365e29ad3\`  
**Local exact-head validation:** 8/8 tests PASS  
**Date:** 2026-09-27

## Abstract

BIONTOLOGY is a formal framework for systems whose identity is constituted by persistent, transformable relations. Its scope is intentionally broader than conventional biology. Biological systems are one realization of the framework, but the formal object is a relational system equipped with typed relations, admissible transformation operators, provenance, and optional viability or stability structure.

The core construction begins from a relational null boundary and builds the chain

\[
\boxed{0\rightarrow R\rightarrow O\rightarrow M\rightarrow D\rightarrow T\rightarrow S}
\]

where \(0\) is the relational null boundary, \(R\) relation, \(O\) organization, \(M\) memory/provenance, \(D\) dynamics, \(T\) transformation/reproduction, and \(S\) selection/stability.

The repository provides both a mathematical specification and an executable reference implementation. Its most explicit executable domain is an ordered chromosome model with structural transformation operators \(D,I,T,R\): duplication, inversion, translocation, and recombination. The implementation demonstrates exact relational encoding/decoding on the declared fixture domain, commuting-diagram preservation for each of the four structural operators, and order-sensitive path memory across permutations of the operator word.

BIONTOLOGY therefore functions simultaneously as:

1. a foundational relational ontology;
2. an operator-algebraic model of transformation;
3. a formal definition of path memory;
4. an isomorphism-testing programme across domains;
5. an executable reference system for structure-preserving transformation.

## 1. Repository state and validation

The audited repository contains the following authoritative components:

- \`README.md\`
- \`CLAIMS.md\`
- \`docs/FOUNDATIONS_V0_1.md\`
- \`docs/GENOME_DITR_REFERENCE_V0_1.md\`
- \`docs/ISOMORPHISM_PROGRAM_V0_1.md\`
- \`docs/NO_GO_LEDGER_V0_1.md\`
- \`src/biontology/core.py\`
- \`src/biontology/chromosome.py\`
- \`tests/test_core.py\`
- \`tests/test_chromosome.py\`

The only named feature branch, \`feat/biontology-foundation-v0.1\`, is already an ancestor of \`main\`. No unique branch payload remains outside \`main\`.

The exact-head source snapshot reconstructed locally from the GitHub repository passed:

\[
\boxed{8/8\ \text{tests}}
\]

with no failing test.

## 2. Relational zero

Fix an observation algebra \(\Omega\), meaning the declared family of relational observables used to distinguish states.

For states \(x,y\), define the relational displacement vector

\[
\Delta_\Omega(x,y).
\]

The relational zero class is

\[
\boxed{
[x]_0^\Omega=\{y:\Delta_\Omega(x,y)=0\}.
}
\]

Changing \(\Omega\) may refine or coarsen the zero class. Equality and zero are therefore always interpreted relative to the declared observation algebra.

## 3. Typed relation

A typed relation is a morphism

\[
r:x\xrightarrow{\lambda,\omega,\varphi}y,
\]

where \(\lambda\) is a semantic/type label, \(\omega\) an optional weight or distance, and \(\varphi\) an optional orientation/phase coordinate.

A finite relational substrate is a labelled directed multigraph

\[
G=(V,E,\ell).
\]

Graph encoding is the representation layer. Dynamical equivalence is tested through preservation of the declared operator algebra.

## 4. The Biontological system

The basic formal object is

\[
\boxed{
\mathcal B=(X,\mathcal R,\mathcal O,\mathcal H,\mathcal V)
}
\]

with \(X\) admissible states, \(\mathcal R\) typed relations, \(\mathcal O\) admissible partial transformation operators, \(\mathcal H\) append-only provenance/history, and \(\mathcal V\) optional viability/stability predicates or functionals.

The executable \`RelationalState\` stores nodes, relations and append-only operation history. The \`Operator\` wrapper requires a relational-state output and appends the operator identity to the history.

## 5. Organization

Organization is relational closure sufficient to distinguish a subsystem from its complement under the declared observation algebra.

Its boundary may be informational, causal, topological, semantic, chemical, computational or physical.

## 6. Dynamics as operator words

A trajectory is

\[
x_0\xrightarrow{O_1}x_1\xrightarrow{O_2}\cdots\xrightarrow{O_n}x_n,
\]

with operator word

\[
\boxed{
w=O_n\cdots O_2O_1.
}
\]

Order is information-bearing whenever

\[
O_j\circ O_i(x)\neq O_i\circ O_j(x).
\]

The executable \`apply_word\` preserves that order explicitly.

## 7. Path memory

A system has path memory on domain \(D\) when two words with the same operator multiset but different order terminate in distinguishable states:

\[
\boxed{
w_1(x)\neq w_2(x).
}
\]

Therefore

\[
\boxed{
A\circ B(x)\neq B\circ A(x)
\Rightarrow
\text{operator order carries information}.
}
\]

The executable \`has_path_memory\` tests exactly this condition using structural terminal-state signatures.

## 8. Mutation and transformation algebra

The first explicit transformation alphabet is

\[
\boxed{
\mathcal O_{DITR}=\{D,I,T,R\},
}
\]

with duplication, inversion, translocation and recombination.

An ordered mutation word is

\[
w=o_1o_2\ldots o_k.
\]

For noncommuting operators the word carries information beyond the unordered multiset.

## 9. Chromosome reference state

The reference chromosome is

\[
C=(s_1^{\epsilon_1},\ldots,s_n^{\epsilon_n}),
\qquad
\epsilon_i\in\{-1,+1\}.
\]

A \`Segment\` has identity and orientation. A \`Chromosome\` is an ordered tuple of uniquely identified segments.

The executable transformations are:

- \(D\): lineage-qualified duplication;
- \(I\): interval reversal with orientation inversion;
- \(T\): positional translocation;
- \(R\): prefix/suffix recombination with donor-lineage qualification.

## 10. Relational chromosome encoding

The encoder maps a chromosome to

\[
\boxed{
\mathrm{START}\rightarrow s_1\rightarrow s_2\rightarrow\cdots\rightarrow s_n\rightarrow\mathrm{END}.
}
\]

Node identity preserves both segment identity and orientation.

The decoder verifies unique next edges, unique predecessors, START/END anchors, acyclicity and absence of disconnected extra nodes.

On the declared fixture domain,

\[
\boxed{
F^{-1}(F(C))=C.
}
\]

The local suite directly verifies this identity.

## 11. Commuting-diagram preservation

For chromosome transform \(O\) and lifted relational operator \(\widehat O\),

\[
\boxed{
F(O(C))=\widehat O(F(C)).
}
\]

The exact-head test suite verifies this relation for each member of

\[
\{D,I,T,R\}.
\]

## 12. Order-sensitive D/I/T/R dynamics

The four operators have

\[
4!=24
\]

possible permutations.

The executable reference suite computes the terminal chromosome for each permutation. The test requires

\[
1<|\mathrm{Outcomes}|\leq24.
\]

The passing result establishes that the same unordered operator multiset can produce multiple terminal structures, giving a direct executable witness of path memory.

## 13. Reproduction

A reproduction map

\[
F:\mathcal B\to\mathcal B'
\]

preserves an explicitly declared set of invariants. The preservation contract may cover topology, operator algebra, semantic labels, conserved quantities, phase relations, error bounds or other domain invariants.

## 14. Selection and stability

Selection uses a declared viability/stability object

\[
V(x)
\]

to modify persistence or reproduction as a function of state and environment/context.

The foundation keeps \(V\) domain-specific.

## 15. Equivalence ladder

BIONTOLOGY distinguishes:

1. encoding;
2. homomorphism;
3. isomorphism;
4. categorical equivalence.

The exact isomorphism criterion is a bijection that preserves the declared relations and admissible operator compositions in both directions.

## 16. Cross-domain isomorphism programme

For systems \(A,B\), a map

\[
F:X_A\to X_B
\]

is tested by commuting diagrams

\[
\boxed{
F(O_A(x))\stackrel{?}{=}O_B(F(x)).
}
\]

The repository's explicit evidence ladder is:

\[
\text{ANALOGY}
\rightarrow
\text{ENCODING}
\rightarrow
\text{HOMOMORPHISM}
\rightarrow
\text{ISOMORPHISM}
\rightarrow
\text{CATEGORY EQUIVALENCE}.
\]

Declared cross-domain families include DNA/chromosomal structure, RNA/regulatory networks, chemical reaction networks, dynamical physical networks, memory/state-transition systems, distributed computational systems, cryptographic evolutionary search and cognitive/semantic relation graphs.

## 17. Prime, twin and dyadic trajectory controller

A separate controller programme uses quantities of the form

\[
\{g_n,h_m,v_2(p+1)\}
\]

over nested shells

\[
\boxed{\{6,30,210,2310\}}.
\]

Its structural role is state-dependent ordering of noncommuting transformations:

\[
\text{relational state}
\rightarrow
\text{operator ordering}
\rightarrow
\text{terminal relational structure}.
\]

This controller layer is kept distinct from the foundational definitions.

## 18. No-go ledger

The repository preserves implementation classes that failed their intended role instead of silently deleting them.

The ledger contains:

- NG-001: raw flavour-coordinate magnitude;
- NG-002: local absolute orbital phase as sufficient controller;
- NG-003: relational phase flow without representation QA;
- NG-004: nuisance balancing can collapse useful signal;
- NG-005: unordered operator sets lose path information for noncommuting systems;
- NG-006: unmatched nulls do not isolate ordering effects.

The surviving architecture is an ordered mutation-word algebra in which state-to-order alignment is the controlled variable while operator multiset, parameters and evaluation budget are matched.

## 19. Executable core

\`Relation\` represents a directed labelled relation with orientation in \(\{-1,0,+1\}\).

\`RelationalState\` stores

\[
(\text{nodes},\text{relations},\text{history}).
\]

\`Operator\` wraps a state transformation and appends operator identity to history.

\`apply_word\` executes an ordered word.

\`commute_on\` evaluates pairwise commutation.

\`has_path_memory\` tests structural dependence on order.

\`preserves_relations\` verifies a declared relation-preserving node map.

## 20. Local exact-head test record

The audited GitHub \`main\` source was reconstructed in an independent local container and executed with pytest.

Result:

\[
\boxed{
8\ \mathrm{passed},\quad0\ \mathrm{failed}.
}
\]

The passing suite covers append-only operator history, path memory, relation-preserving embedding, missing-relation rejection, chromosome encode/decode inversion, D/I/T/R commuting diagrams, the 24-order permutation family and inversion orientation/order behavior.

## 21. Structural synthesis

The architecture can be summarized by

\[
\boxed{
\text{observation}
\rightarrow
\text{relation}
\rightarrow
\text{state}
\rightarrow
\text{operator}
\rightarrow
\text{history}
\rightarrow
\text{memory}
\rightarrow
\text{cross-domain structure}.
}
\]

For a noncommuting relational system, identity can depend on the ordered transformation history:

\[
\mathcal I=\mathcal I(X,\mathcal R,\mathcal O,\mathcal H),
\]

rather than only on the instantaneous component set.

## 22. Relation to GREMLIN / OSCYL8

BIONTOLOGY provides a compact relational ontology compatible with typed relational state, operator composition, phase/orientation, provenance, path-dependent memory and structure-preserving translation.

Its direct interfaces to GREMLIN are semantic/relational graphs, memory lineage, operator words and cross-domain isomorphism scans.

Within the wider OSCYL8 stack, BIONTOLOGY therefore serves naturally as an ontology and transformation-algebra layer.

## 23. Canonical internal references

This monograph is grounded in:

- \`README.md\`
- \`CLAIMS.md\`
- \`docs/FOUNDATIONS_V0_1.md\`
- \`docs/GENOME_DITR_REFERENCE_V0_1.md\`
- \`docs/ISOMORPHISM_PROGRAM_V0_1.md\`
- \`docs/NO_GO_LEDGER_V0_1.md\`
- \`src/biontology/core.py\`
- \`src/biontology/chromosome.py\`
- \`tests/test_core.py\`
- \`tests/test_chromosome.py\`

## 24. Conclusion

BIONTOLOGY establishes a relational-system language built from a relational zero boundary, typed relations, partial operators, append-only history, path memory, invariant-preserving reproduction and selection/stability.

Its executable chromosome reference implementation closes the declared algebraic loop:

\[
\boxed{
\text{encode/decode}
+
\text{D/I/T/R lifting}
+
\text{commuting diagrams}
+
\text{noncommuting path memory}.
}
\]

At the audited \`main\` baseline the independent local suite passes 8/8 tests.
