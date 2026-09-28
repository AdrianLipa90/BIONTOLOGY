# Biontology claim ledger v0.1

## Definitions / by construction

**D0 — Relational null.** For a declared observation algebra, zero is the equivalence class of no detectable relational displacement. This is a definition inside the formalism, not a claim that physical nothingness has been identified.

**D1 — Relational system.** A system is represented by distinguishable states/entities, labelled relations, admissible transformations, and provenance.

**D2 — Memory.** A system has path memory when two admissible operator words with the same operator multiset can end in distinguishable states.

## Formal consequences inside the model

**T0 — Noncommuting order carries information.** If `A∘B(x) != B∘A(x)` for an admissible state `x`, operator order is part of the state history and cannot be represented losslessly by the unordered operator multiset alone.

**T1 — Exact isomorphism criterion.** A map is called a Biontological isomorphism only when it is bijective on the declared state space and preserves the declared relations and admissible operator compositions in both directions.

## Open research hypotheses

**H0 — Strong relational universality.** Every empirically relevant system can be represented in a common relational-operator language while preserving the invariants required for its dynamics. OPEN.

**H1 — Cross-domain operator equivalence.** Selected physical, chemical, biological, informational, cognitive, and computational systems instantiate equivalent operator algebras after domain-specific relabelling. OPEN.

**H2 — DNA structural-operator embedding.** Duplication, inversion, translocation, and recombination admit a faithful embedding into the Biontology mutation-word algebra on a useful biological domain. CANDIDATE / TESTABLE.

**H3 — Prime-gap / twin-gap relational control.** Prime/twin/dyadic phase trajectories can provide useful state-dependent ordering for noncommutative mutation words. EXPERIMENTAL; no cryptographic or biological advantage established.

## Forbidden promotions

- graph encodability -> dynamical isomorphism;
- numerical similarity -> theorem;
- software phase code -> physical carrier;
- structural analogy -> biological identity;
- improved diagnostic score -> cryptographic security;
- one-domain embedding -> universal law.

## Relational phase core v0.2

**D3 — Modular phase representation.** For an integer-valued relational displacement \(d\) and declared period \(q\ge1\), the phase state is the residue class \(d\bmod q\in\mathbb Z/q\mathbb Z\). The unit-circle character is a derived representation, not an additional physical claim.

**D4 — Phase channel.** A phase channel is a named positive modulus with a declared target residue and optional finite metadata weight. A hit is the exact congruence event \(d\equiv a\pmod q\).

**D5 — Finite relational phase law.** A finite phase law is an ordered tuple of declared channels returning the corresponding modular signature. No injectivity is implied unless separately proved on the declared domain.

**T2 — Generalized CRT compatibility.** Two target phase classes \(a\bmod m\) and \(b\bmod n\) have a common clock state iff \(a\equiv b\pmod{\gcd(m,n)}\). When compatible, the joint class is unique modulo \(\operatorname{lcm}(m,n)\). STANDARD / EXECUTABLE.

**T3 — Exact finite joint-hit density.** Under uniform sampling of the merged finite clock, a compatible finite target family has density \(1/L\), where \(L\) is its merged modulus; an incompatible family has density \(0\). STANDARD / EXECUTABLE.

**T4 — Refinement branching.** For declared periods \(e_1,\ldots,e_N\), cumulative common clocks \(L_N=\operatorname{lcm}(e_1,\ldots,e_N)\) refine by exact integer branching \(b_N=L_N/L_{N-1}\). STANDARD / EXECUTABLE.

**T5 — Deterministic orbit decomposition.** Any traced deterministic trajectory that repeats decomposes uniquely at first repetition into a preperiodic prefix and a periodic cycle. STANDARD / EXECUTABLE.

**H4 — Cross-domain phase adapters.** Domain-specific systems can expose integer relational displacements, periods, target phases, weights, or transition maps through typed adapters into the phase core while preserving the domain invariants required for useful dynamics. OPEN / DOMAIN-SPECIFIC.

### v0.2 firewall

The phase-core implementation does **not** establish that all relations are periodic, that a software phase coordinate is a physical phase carrier, or that an arithmetic phase construction is biologically or physically isomorphic to another domain.


**D6 — Typed one-way phase adapter.** A domain adapter is a typed map from a declared domain state to a BIONTOLOGY PhaseObservation. The foundation constrains the output contract only; it does not import domain semantics into the core or imply cross-domain isomorphism.

**T6 — Adapter observation integrity.** The executable adapter boundary rejects outputs that are not PhaseObservation instances. EXECUTABLE / BY CONSTRUCTION.


## Phase-ordered operator control v0.2

**D7 — Matched phase-word controller.** A phase controller receives a frozen multiset of concrete operator occurrences and may only permute their execution order according to a declared phase observation. It may not add, delete, duplicate, or reparameterize operator occurrences.

**D8 — Exact phase-alignment rank.** The reference controller ranks each bound operator occurrence by exact shortest circular distance in \(\mathbb Q/\mathbb Z\) between the observed channel phase and its declared target phase, followed by deterministic channel/index tie-breaking.

**T7 — Matched-multiset preservation.** The executable controller output is a permutation of the exact same operator objects supplied in its bindings, including duplicate occurrences. EXECUTABLE / BY CONSTRUCTION.

**T8 — Phase-order provenance.** Applying a phase-ordered word preserves the selected execution order in append-only RelationalState history. EXECUTABLE.

**T9 — Matched A/B fail-closed rule.** The executable order-comparison API accepts phase and control words only when they contain the exact same operator-object multiset. An unmatched control raises an error before execution. EXECUTABLE / IMPLEMENTS NG-006.

**H5 — Phase-order utility.** For a declared domain and matched operator multiset, phase-derived ordering can improve a preregistered domain metric relative to matched order controls. OPEN / EXPERIMENTAL.

### Braid terminology firewall

Noncommuting ordered operator words are not automatically braid representations. Promotion to a braid-group or Yang--Baxter structure requires explicit generators, relations, and verified braid identities such as \(\sigma_i\sigma_{i+1}\sigma_i=\sigma_{i+1}\sigma_i\sigma_{i+1}\) on a declared domain.


## ARPL integration bridge v0.2

**D9 — ARPL record bridge.** BIONTOLOGY may consume externally verified arithmetic phase records containing a channel label, period, target phase, exact positive correction ratio, and provenance. The bridge does not recompute prime arithmetic.

**T10 — One-way dependency.** The executable ARPL bridge depends only on BIONTOLOGY phase primitives and plain verified records. It does not import the On-Primes package. EXECUTABLE / ARCHITECTURAL.

**T11 — Exact arithmetic preservation.** ARPL correction ratios may be carried through PhaseChannel weights as exact Fraction values rather than coerced to float. EXECUTABLE.

**T12 — Clock preservation.** For an imported record family, the BIONTOLOGY refinement tower is exactly the LCM tower of the imported ARPL periods. EXECUTABLE / BY CONSTRUCTION.

**H6 — Cross-repository commuting bridge.** A future On-Primes exporter and BIONTOLOGY importer can be validated by commuting-diagram tests showing that On-Primes period/phase outputs and BIONTOLOGY PhaseObservation results agree on the same declared arithmetic inputs. OPEN UNTIL CROSS-REPO TESTED.
