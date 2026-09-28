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


## Cross-repository ARPL commuting fixture v0.2

**T13 — Shared bridge artifact identity.** The ARPL channel-record JSON Schema and the canonical \(h=6,\ p\in\{5,7,11\}\) fixture are byte-identical in BIONTOLOGY and On-Primes. The matching Git blob SHA values are:
- schema: b748befa82d4d4f9ee0ba363b766b4dea3dd7332;
- fixture: c6d7e4ebf49aeac32d92bbb44d30d5a1dc6401d1.
VALIDATED / CROSS-REPO ARTIFACT IDENTITY.

**T14 — Canonical fixture commuting diagram.** For \(h=6\) and channels \(p=5,7,11\), independent arithmetic evaluation gives
\[
(e_p,\rho_p,w_p)
=
(2,1,2),\ (3,1,4/3),\ (5,2,8/7).
\]
The versioned On-Primes fixture carries exactly these values, and the BIONTOLOGY importer reconstructs the common-clock tower
\[
2\to6\to30
\]
with branching
\[
2,3,5,
\]
and hit vectors
\[
r=1:\ (1,1,0),\qquad
r=2:\ (0,0,1).
\]
VALIDATED FOR THE DECLARED FIXTURE.

**T15 — Canonical import fail-closed rule.** A cross-repository record with an unsupported schema version, missing required fields, non-positive correction denominator, or noncanonical target phase outside \([0,e_p)\) is rejected rather than normalized or silently repaired. EXECUTABLE / PROVENANCE-SAFE.

**Status note for H6 — remains OPEN globally..** T14 validates one canonical commuting fixture, not every active ARPL channel or every \(h\). Promotion of the general bridge requires broader generated cross-repository agreement tests.


## Matched permutation experiment harness v0.2

**D10 — Exhaustive matched permutation null.** For a frozen set of \(n\) concrete operator occurrences, the experiment harness enumerates every occurrence-index permutation when \(n!\) is below the declared safety cap. Every candidate therefore preserves the exact operator multiset.

**T16 — Null-space completeness under the cap.** When exhaustive enumeration is allowed, the control set contains all matched occurrence-order permutations except the phase-selected permutation itself. EXECUTABLE / BY CONSTRUCTION.

**T17 — Metric-direction sensitivity is explicit, not hidden.** In the reference three-operator fixture, the phase-selected word has score \(1\) under relation count. If larger relation count is declared better, three matched controls beat phase and two tie it. If smaller relation count is declared better, no control beats phase but two still tie it. VERIFIED REFERENCE COUNTEREXAMPLE TO AUTOMATIC PHASE SUPERIORITY.

**T18 — Factorial and nonfinite guards.** The harness rejects an exhaustive permutation space above its declared cap and rejects nonfinite metric outputs. EXECUTABLE / FAIL-CLOSED.

**Status note for H5 — remains OPEN..** The experiment harness operationalizes a fair test of phase-order utility; it does not establish utility. Any promotion requires a preregistered metric, direction, domain, and matched control policy before outcomes are inspected.


## Chromosome D/I/T/R exhaustive matched null v0.2

**T19 — Full D/I/T/R permutation coverage.** The reference chromosome phase harness evaluates all \(4!=24\) matched D/I/T/R occurrence-order permutations from the same source chromosome and the same concrete lifted operators. EXECUTABLE / EXHAUSTIVE UNDER THE DECLARED FIXTURE.

**T20 — Structural diversity of the reference D/I/T/R null.** Independent exhaustive enumeration of the declared fixture yields 18 distinct chromosome structures across the 24 matched permutations. VERIFIED REFERENCE RESULT.

**T21 — No unique phase optimum under segment-count metric.** For the current phase observation, the selected word is \(R,T,D,I\) and produces 6 segments. Under segment-count maximize, no control is better but 11 controls tie and 12 are worse. Under segment-count minimize, 12 controls are better and 11 tie. Therefore the phase word is not uniquely optimal under either direction. VERIFIED REFERENCE COUNTEREXAMPLE.

**Status note for H5 — remains OPEN..** The D/I/T/R toy domain demonstrates order sensitivity and matched-null evaluation, not biological advantage or universal phase utility.


## Explicit braid validation gate v0.2

**D11 — State-domain Artin relation check.** For declared operators \(A,B\) and a declared relational state \(x\), the executable gate compares the structural outcomes of
\[
ABA(x)
\quad\text{and}\quad
BAB(x).
\]
Equality is evaluated on structural signature, not transformation history.

**T22 — Reference adjacent transpositions satisfy the Artin relation.** On the declared four-segment chromosome state, adjacent transposition operators \(\sigma_1,\sigma_2,\sigma_3\) satisfy
\[
\sigma_i\sigma_{i+1}\sigma_i
=
\sigma_{i+1}\sigma_i\sigma_{i+1}
\]
for adjacent pairs, and \(\sigma_1,\sigma_3\) commute. VERIFIED ON THE DECLARED TEST DOMAIN.

**T23 — Bad-generator rejection.** A deliberately incompatible rotation generator fails the adjacent Artin relation against \(\sigma_1\), and the validation report records the failure. VERIFIED NEGATIVE CONTROL.

**T24 — Finite-domain braid report.** The validator records all adjacent braid failures and distant commutation failures over the supplied finite state set and returns PASS only when both failure sets are empty. EXECUTABLE / FAIL-CLOSED.

### Braid promotion boundary

A finite-domain PASS verifies the Artin relations only on the supplied validation states. It does not by itself prove generator invertibility, faithfulness, or a global braid-group representation on an unrestricted state space.


## Finite-domain braid representation gate v0.2

**D12 — Supplied inverse pair.** A candidate braid generator is paired with a declared inverse operator and tested in both orders on every declared validation state.

**T25 — Two-sided inverse gate.** The executable checker requires
\[
g^{-1}g(x)=x
\quad\text{and}\quad
gg^{-1}(x)=x
\]
at the structural-signature level on every supplied state. EXECUTABLE / FINITE-DOMAIN.

**T26 — Reference adjacent-swap representation PASS.** On the declared four-segment chromosome states, \(\sigma_1,\sigma_2,\sigma_3\) satisfy the Artin relations, distant commutation, and two-sided invertibility with \(\sigma_i^{-1}=\sigma_i\). VERIFIED ON THE DECLARED FINITE DOMAIN.

**T27 — Wrong-inverse negative control.** Supplying the incompatible rotation operator as the inverse of \(\sigma_1\) produces an inverse failure and the representation report returns FAIL. VERIFIED NEGATIVE CONTROL.

### Promotion terminology

When T22--T27 pass on a declared finite invariant test domain, the correct wording is: **validated braid representation on the declared finite domain**. Global or faithful braid-group representation remains a stronger claim requiring proof beyond finite regression.


## Multi-h cross-repository ARPL corpus v0.2

**T28 — Multi-h artifact identity.** The canonical bridge corpus arpl_multih_corpus_v1.json is byte-identical in On-Primes and BIONTOLOGY, with Git blob SHA 7093262e1a8f737e583e890f9f48c3ff3a4ae068. The corpus contains 5 base separations and 26 active channel records. VALIDATED / CROSS-REPO ARTIFACT IDENTITY.

**T29 — Multi-h finite commuting validation.** For
\[
h\in\{6,12,18,30,42\},
\]
the declared active-channel records were independently recomputed from the ARPL definitions. All 26 tuples
\[
(p,e_p,\rho_p,w_p)
\]
match the corpus exactly, as do every declared cumulative LCM modulus, branching factor, and probe hit vector. VALIDATED ON THE DECLARED 5-CASE / 26-CHANNEL CORPUS.

**T30 — Self-checking case validation.** BIONTOLOGY now reconstructs each imported case from its channel records and verifies declared prime labels, refinement moduli, branching factors, and boolean probe hit vectors. Corrupted clock and probe negative controls return explicit validation failures. EXECUTABLE / FAIL-CLOSED.

**Status note for H6 — status update..** The cross-repository bridge is now validated on a multi-h, multi-channel finite corpus rather than a single fixture. A universal all-h, all-active-channel commuting theorem remains OPEN.


## Phase-selected operator word graph v0.2

**D13 — Phase word graph.** For a finite phase law with common modulus \(L\) and a matched phase-word controller, the exact word orbit is the length-\(L\) sequence of operator-occurrence permutations selected at integer phase ticks \(r=0,\ldots,L-1\).

**T31 — Finite exact word dynamics.** The phase-selected operator-order sequence is periodic with period dividing the common phase modulus \(L\). The executable graph computes its minimal period, distinct permutation nodes, cyclic one-step transition edges, and exact rational node/edge masses. EXECUTABLE / FINITE EXACT.

**T32 — Word-graph mass normalization.** Over one common phase clock, node occurrence masses and cyclic transition masses each sum exactly to \(1\). EXECUTABLE / BY COUNTING.

**T33 — Canonical ARPL three-channel graph.** For the validated \(h=6\) channels \(p=5,7,11\), periods \(2,3,5\), targets \(1,1,2\), and one operator occurrence bound to each channel, the reference phase-ranking policy produces common modulus \(30\), minimal word period \(30\), and exactly four operator permutations with counts \(9,6,9,6\), hence masses \(3/10,1/5,3/10,1/5\). VERIFIED REFERENCE RESULT.

**T34 — Phase-clock compression is observable-dependent.** A nontrivial phase clock need not generate equally complex operator-word dynamics: with one bound operator and modulus \(5\), the phase clock has \(L=5\) while the operator-word orbit has minimal period \(1\). VERIFIED REFERENCE RESULT.

### Graph interpretation boundary

The phase word graph is a finite deterministic quotient of the declared modular phase clock under a declared controller policy. It is not automatically a physical state graph, a biological mechanism, or a faithful representation of the underlying phase space.


## Finite-domain behavioral quotient of the phase word graph v0.2

**D14 — Behavioral equivalence on a declared validation domain.** Two phase-selected operator-occurrence permutations are behaviorally equivalent on a finite validation state set when they produce identical structural signatures on every supplied state.

**T35 — Behavioral quotient construction.** The executable quotient groups phase-word nodes by this finite-domain behavioral equivalence relation and aggregates exact node and transition masses between the resulting classes. EXECUTABLE / FINITE-DOMAIN EXACT.

**T36 — Syntactic diversity can collapse completely.** In the three-channel reference word graph with four distinct phase-selected permutations, replacing the bound operators by structural identity operators yields one behavioral class with total mass \(1\). VERIFIED REFERENCE RESULT.

**T37 — Noncommuting path memory survives behavioral quotienting.** For a two-operator ADD/BRIDGE fixture on a declared relational state, the phase clock produces the two permutations \(AB\) and \(BA\) with equal mass \(1/2\), and the two words remain in distinct behavioral classes because their structural outcomes differ. VERIFIED REFERENCE RESULT.

**T38 — Behavioral compression is domain-dependent.** The ratio
\[
\frac{\#\text{behavior classes}}{\#\text{distinct phase-selected words}}
\]
is computed only relative to the supplied validation states. A finite-domain collapse does not prove global operator equivalence, while finite-domain separation is sufficient to witness path-sensitive behavior on that domain.

### Quotient boundary

Behavioral equivalence is an observational equivalence on the declared validation domain. It must not be promoted to equality of operators, algebraic identities on unrestricted states, or biological/physical equivalence without a separate proof.


## Phase-driven braid-word graph gate v0.2

**D15 — Phase-braid word gate.** A phase-selected operator word is admitted to braid terminology on a declared validation domain only when every bound operator occurrence is identity-equal to a member of a generator family that passes the finite-domain Artin, distant-commutation, and supplied-inverse representation gate.

**T39 — Combined representation/word/behavior report.** The executable phase-braid validator returns the finite-domain braid representation report, the exact phase-selected word graph, the behavioral quotient on the same validation states, and explicit generator-binding failures. PASS requires the braid representation gate and zero binding failures. EXECUTABLE / FAIL-CLOSED.

**T40 — Reference phase-driven braid orbit.** Binding the validated adjacent swaps \(\sigma_1,\sigma_2,\sigma_3\) to the canonical \(2,3,5\) phase channels produces a common clock \(L=30\), four distinct phase-selected braid words, and four distinct behavioral classes on the declared four-segment chromosome validation states. VERIFIED FINITE-DOMAIN RESULT.

**T41 — Unvalidated binding rejection.** If a phase controller binds an operator occurrence that is not identity-equal to any generator in the validated braid family, the phase-braid report returns FAIL even when the supplied generator representation itself passes. VERIFIED NEGATIVE CONTROL.

### Braid-word boundary

This gate licenses the wording phase-selected braid words only relative to the declared finite-domain representation. It does not establish faithfulness, global representation on arbitrary states, physical braiding, quasiparticles, or a biological braid mechanism.


## Phase-to-behavior addressing v0.2

**D16 — Behavioral phase address.** On a declared finite validation domain, every phase tick in the common clock is assigned to the behavioral equivalence class of its phase-selected operator word.

**T42 — Exact tick-to-behavior map.** The behavioral quotient now records the class identifier at every phase tick and computes the minimal period of this class sequence. The behavioral period divides the full common phase modulus. EXECUTABLE / FINITE EXACT.

**T43 — Complete behavioral clock collapse.** In the canonical three-channel reference controller with structural identity operators, the phase clock has modulus \(30\), the syntactic word period is \(30\), but every tick belongs to one behavioral class and the behavioral period is \(1\). VERIFIED REFERENCE RESULT.

**T44 — Partial behavioral clock compression under path memory.** In the two-channel ADD/BRIDGE reference fixture, the common phase clock has modulus \(6\), two word/behavior classes alternate, and the behavioral period is \(2\). Thus the finite-domain behavior clock compresses by \(2/6=1/3\) while still witnessing path-sensitive dynamics. VERIFIED REFERENCE RESULT.

**T45 — No behavioral period compression in the reference phase-braid fixture.** For the validated \(\sigma_1,\sigma_2,\sigma_3\) adjacent-swap representation bound to the canonical \(2,3,5\) channels, the common phase modulus, syntactic word period, and finite-domain behavioral period are all \(30\). VERIFIED REFERENCE RESULT.

### Addressing boundary

A behavioral phase address is defined relative to a declared controller and validation state set. It is not a universal memory address, a physical phase register, or a biological code without a separate domain theorem.


## Invariant-domain braid representation correction v0.2

**T46 — Finite-domain invariance gate.** A BIONTOLOGY braid representation report now requires the supplied finite domain to be closed under every declared generator and supplied inverse at the structural-signature level. Closure failures are reported explicitly as \((\text{state index},\text{generator index},\text{direction})\). EXECUTABLE / FAIL-CLOSED.

**T47 — Exhaustive 24-state adjacent-swap representation PASS.** For the complete permutation domain of four distinct chromosome segments, containing all \(4!=24\) ordered states, the adjacent transpositions \(\sigma_1,\sigma_2,\sigma_3\) satisfy the Artin relations, distant commutation, two-sided self-inverse identities, and finite-domain closure. VERIFIED EXHAUSTIVELY ON THE DECLARED INVARIANT DOMAIN.

**T48 — Wrong-inverse isolation on the invariant domain.** On the same 24-state domain, using the rotation operator as the supplied inverse of \(\sigma_1\) preserves domain closure but fails the inverse relation on all 24 states. This isolates inverse failure from closure failure. VERIFIED NEGATIVE CONTROL.

**T49 — Sampled relation checks do not imply a representation on the sample set.** A singleton chromosome state passes the vacuous one-generator Artin relation and the structural two-sided self-inverse check for \(\sigma_1\), but fails the invariant-domain closure gate because \(\sigma_1(x)\) leaves the singleton set. VERIFIED NEGATIVE CONTROL.

### Terminology correction

The phrase validated braid representation on a declared finite domain is reserved for domains that pass T46 in addition to Artin, distant-commutation, and inverse checks. Earlier finite-state relation checks remain valid relation tests but are not by themselves representation-on-domain proofs.


## Finite operator morphism gate v0.2

**D17 — Finite operator commuting diagram.** For declared finite source and target state domains, a forward map \(F\), and matched named operator families \(\{O_i^A\},\{O_i^B\}\), the executable gate checks
\[
F(O_i^A(x))
=
O_i^B(F(x))
\]
for every declared source state and shared operator name.

**T50 — Domain/signature fail-closed rule.** Duplicate canonical state keys, mismatched operator signatures, a forward map leaving the declared target domain, or source/target operators leaving their declared finite domains block the homomorphism verdict. EXECUTABLE / FAIL-CLOSED.

**T51 — Finite-domain homomorphism gate.** A finite operator homomorphism PASS requires exact operator-signature agreement, declared-domain closure and commuting-diagram equality on every supplied source state. EXECUTABLE.

**T52 — Embedding and bijection are separate gates.** Injectivity and surjectivity are reported independently from commuting. A commuting but noninjective map is not promoted to an embedding; a bijection whose operator diagram fails to commute is not promoted to a homomorphism. EXECUTABLE / NEGATIVE-CONTROLLED.

**T53 — Finite-domain operator isomorphism promotion rule.** The isomorphism verdict requires a bijective finite-domain homomorphism plus an explicitly supplied inverse map satisfying both round trips on the declared source and target domains. A bijective homomorphism without an explicit inverse remains below the isomorphism rung. EXECUTABLE / CONSERVATIVE PROMOTION.

**H7 — Cross-domain operator morphisms.** Candidate translations between arithmetic, chromosome, memory, chemistry or other relational domains may be promoted above ENCODING only when the declared operator diagrams pass the finite morphism gate on a stated domain. OPEN / DOMAIN-SPECIFIC.

### Morphism terminology firewall

This gate validates operator dynamics only on the declared finite domains and canonical state keys. It does not by itself prove preservation of every domain relation, a global unrestricted isomorphism, category equivalence, physical identity, or biological identity.


## Finite relational-system morphism gate v0.2

**D18 — Finite relational-system morphism.** A candidate finite relational-system map consists of a forward state map, a declared node map, matched named operator families and finite source/target RelationalState domains.

**T54 — Forward relation-preservation gate.** A relational homomorphism PASS requires every declared source node to be mapped into the target node universe and every declared source relation to appear after applying the node map inside the forward-mapped target state. EXECUTABLE / FAIL-CLOSED.

**T55 — Relational embedding gate.** A finite relational embedding requires the combined operator+relation homomorphism PASS, injectivity of the forward state map and injectivity of the declared node map. The target may contain additional nodes/relations, so surjectivity is not required for the embedding rung. EXECUTABLE.

**T56 — Reverse relation-preservation gate.** Finite relational-system isomorphism additionally requires a declared inverse node map and inverse state map that preserve target relations back into the source domain and satisfy two-sided node round trips. EXECUTABLE / CONSERVATIVE PROMOTION.

**T57 — Operator isomorphism does not imply relational isomorphism.** A deliberately constructed reference case has a bijective operator-isomorphism PASS while relation labels are incompatible under the declared node map. The combined relational-system gate correctly returns FAIL. VERIFIED NEGATIVE CONTROL.

**T58 — Forward embedding does not imply relational isomorphism.** A reference target with an extra isolated node admits an injective relation-preserving operator embedding from the source but fails node-map surjectivity and is therefore not promoted to isomorphism. VERIFIED NEGATIVE CONTROL.

**T59 — Extra target relations are detected only by the reverse gate.** A reference map preserves every source relation and passes the operator isomorphism gate, but target states contain extra relations not preserved by the inverse node map. Forward homomorphism passes while relational isomorphism fails. VERIFIED NEGATIVE CONTROL.

### Relational isomorphism firewall

A finite relational-system PASS applies only to the declared finite state domains, node maps, relation labels/orientations and operator families. It does not establish an unrestricted global isomorphism or category equivalence.


## Chromosome encoding operator isomorphism v0.2

**T60 — Exact chromosome encode/decode bijection on the declared 24-state domain.** For all \(4!=24\) permutations of four distinct positively oriented reference segments, encode_chromosome maps each Chromosome to a unique RelationalState structural signature and decode_chromosome returns the original Chromosome. VERIFIED EXHAUSTIVELY ON THE DECLARED DOMAIN.

**T61 — Adjacent-swap commuting diagrams close exhaustively.** For the three adjacent chromosome transpositions \(\sigma_1,\sigma_2,\sigma_3\) and their lifted RelationalState operators, every one of the \(24\times3=72\) commuting-diagram checks satisfies
\[
\operatorname{encode}(\sigma_i(c))
=
\widehat{\sigma_i}(\operatorname{encode}(c))
\]
at structural-signature level. VERIFIED EXHAUSTIVELY.

**T62 — Finite-domain operator isomorphism of the reference chromosome encoding.** On the declared 24-state permutation domain, encode_chromosome together with decode_chromosome passes the finite operator isomorphism gate for the three adjacent transpositions. VALIDATED FINITE-DOMAIN OPERATOR ISOMORPHISM.

**T63 — Wrong-lift negative control.** Replacing the lifted \(\sigma_1\) target operator by the lifted \(\sigma_2\) operator leaves the state map bijective and inverse-valid but breaks the commuting diagram on all 24 declared source states. VERIFIED NEGATIVE CONTROL.

### Encoding-isomorphism boundary

T60--T63 validate the executable reference encoding of one abstract chromosome permutation domain. They do not establish a biological chromosome isomorphism, genomic mechanism, fitness claim or cross-domain biological equivalence.


## Phase-origin translation equivariance v0.2

**D19 — Common target translation.** For an integer \(k\), shift_targets(k) replaces every channel target \(a_i\) by \(a_i+k\bmod q_i\) while preserving channel names, moduli and weights.

**T64 — Target translations form an integer action.** For every finite phase law,
\[
\operatorname{shift}_{a}\circ\operatorname{shift}_{b}
=
\operatorname{shift}_{a+b},
\qquad
\operatorname{shift}_{0}=\mathrm{id}.
\]
The common LCM clock and refinement tower are unchanged. EXECUTABLE / EXACT.

**T65 — Hit-vector time-translation equivariance.** For every integer \(k\), phase tick \(r\), and finite phase law \(L\),
\[
\operatorname{hits}_{L.\operatorname{shift\_targets}(-k)}(r)
=
\operatorname{hits}_{L}(r+k).
\]
PROVED BY MODULAR CONGRUENCE / EXECUTABLE.

**T66 — Reference phase-order equivariance.** For the matched controller whose ranking uses exact shortest circular phase-to-target distance, shifting all targets by \(-k\) produces exactly the same operator-occurrence order at tick \(r\) as the original controller at tick \(r+k\). This was exhaustively checked over the full 30-tick canonical clock. PROVED FROM \(\mathbb Q/\mathbb Z\) TRANSLATION INVARIANCE / EXECUTABLE.

**T67 — Phase-origin shift preserves word-graph statistics.** Under the same frozen operator bindings, a common target translation changes only the phase origin of the selected-word sequence. Common modulus, minimal word period, distinct-word counts, cyclic node masses and cyclic edge masses are invariant up to cyclic relabelling of ticks. DERIVED FROM T66.

**T68 — ARPL \(h=6\to12\) one-tick bridge.** In the shared multi-h corpus, the common active channels \(p=5,7,11,13,19\) have identical periods and weights at \(h=6\) and \(h=12\), while every target phase shifts by \(-1\) modulo its local period. Therefore the imported \(h=12\) BIONTOLOGY phase law equals shift_targets(-1) applied to the imported \(h=6\) law. VERIFIED FROM THE SHARED CORPUS.

### Equivariance boundary

These claims concern phase-origin translation of the declared modular controller. They do not assert that arbitrary changes of \(h\), arbitrary domain parameters, or arbitrary controller policies are conjugate.

## Fractal-orbital cymatics v0.2

**D20 — Finite joint phase/operator state space.** For a declared finite invariant state domain \(X\) and phase clock \(\mathbb Z/L\mathbb Z\), the matched controller induces

\[
F(x,t)
=
\left(
W_t(x),
t+1\bmod L
\right).
\]

EXECUTABLE.

**T69 — Exact separability residual.** Let \(T_{\rm joint}\) be the one-hot transition induced by \(F\), \(T_{\rm orb}\) the transition of a declared fixed reference word, and \(S_L\) the one-step cyclic phase shift. Then

\[
K_{\rm op-phase}
=
T_{\rm joint}
-
T_{\rm orb}\otimes S_L.
\]

If structural state evolution is phase-independent relative to the reference word, \(K_{\rm op-phase}=0\). VERIFIED BY EXACT NEGATIVE CONTROL.

**T70 — Exact coupled-transition fraction.** Because both transitions are deterministic one-hot row maps, each mismatched row contributes exactly \(2\) to \(\|K_{\rm op-phase}\|_F^2\). Therefore

\[
f_{\rm coupled}
=
\frac{\|K_{\rm op-phase}\|_F^2}
{2|X|L}
\]

is exactly the fraction of joint state/tick rows whose transition differs from the separable reference. EXECUTABLE / EXACT.

**T71 — Transport Laplacian is PSD.** For every real finite transition matrix \(T\),

\[
\Delta_T
=
(I-T)^T(I-T)
\]

is symmetric positive semidefinite because

\[
v^T\Delta_Tv
=
\|(I-T)v\|^2
\ge0.
\]

EXECUTABLE / ALGEBRAIC.

**T72 — Exact refinement retraction.** For \(L_c\mid L_f\), the canonical residue pullback \(U\) and fiber-average projection \(P\) satisfy

\[
PU=I.
\]

For exact rational inputs this identity is evaluated exactly. EXECUTABLE / EXACT.

**T73 — Refinement detail is a projector.** With

\[
D=I-UP,
\]

T72 implies

\[
D^2=D,
\qquad
DU=0.
\]

The scale Laplacian

\[
\Delta_{\rm scale}=D^TD
\]

is symmetric positive semidefinite. EXECUTABLE / EXACT.

**T74 — Normalized phase coherence is bounded.** The implemented weighted phase coherence

\[
\chi
=
\frac{
\left|
\sum_a
w_a e^{2\pi i(\phi_a-\rho_a)}
\right|^2
}{
\left(\sum_a|w_a|\right)^2
}
\]

satisfies

\[
0\le\chi\le1
\]

by the triangle inequality. A zero total absolute weight fails closed. EXECUTABLE.

**T75 — Hermitian cymatic response tensor.** For explicit directional derivative vectors and finite non-negative component weights,

\[
Q_{ij}
=
\sum_a
w_a
(D_i\Psi_a)^*
(D_j\Psi_a)
\]

is Hermitian. Hence

\[
C_{ij}=\Re Q_{ij}
\]

is symmetric positive semidefinite, while

\[
\Omega_{ij}=\Im Q_{ij}
\]

is antisymmetric. EXECUTABLE / ALGEBRAIC.

**T76 — Composite finite cymatic operator is PSD under admitted coefficients.** The implementation constructs the finite operator from lifted orbital, phase, scale, and coupling Gram/Laplacian components using non-negative coefficients. Therefore the assembled matrix is symmetric positive semidefinite on the declared finite representation. EXECUTABLE / ALGEBRAIC.

**T77 — Noncommuting finite control produces nonzero phase/order coupling on the reference \(S_3\) fixture.** Two transposition operators on a declared three-state invariant domain, when phase ordering alternates their order over a six-tick clock, give a nonzero exact coupling residual against the frozen-word separable reference. The coupled-transition fraction is \(1/2\). VERIFIED FINITE FIXTURE.

**T78 — Phase-independent control produces zero coupling residual.** Identity operator occurrences under the same phase-order machinery give

\[
K_{\rm op-phase}=0,
\qquad
f_{\rm coupled}=0.
\]

VERIFIED NEGATIVE CONTROL.

### Cymatics boundary

T69–T78 establish finite mathematical operators and diagnostics only. They do not establish physical cymatics, Berry curvature, physical braiding, biological mechanism, a physical Hamiltonian, or a new law of nature.

## ARPL-30 finite spectral/refinement closure

**T79 — Phase-Laplacian refinement intertwining.** For the canonical residue pullback \(U_{c\to f}\) between cyclic clocks with \(L_c\mid L_f\),

\[
\Delta_fU_{c\to f}
=
U_{c\to f}\Delta_c.
\]

This was verified exactly for the ARPL refinement chain \(2\to6\to30\). EXECUTABLE / EXACT.

**T80 — Coarse cyclic eigenmodes lift without phase-eigenvalue drift.** If

\[
\Delta_c\psi
=
\lambda\psi,
\]

then T79 implies

\[
\Delta_f(U\psi)
=
\lambda(U\psi).
\]

For the declared canonical refinement map, lifted coarse modes also lie in the kernel of the corresponding refinement-detail operator. DERIVED / EXECUTABLE.

**T81 — ARPL parity mode survives \(2\to6\to30\).** The nonconstant mode

\[
\psi_2=(1,-1)
\]

has eigenvalue \(4\) at \(L=2\), and its canonical pullbacks to \(L=6\) and \(L=30\) retain eigenvalue \(4\) exactly while carrying zero refinement-detail penalty. VERIFIED EXACTLY.

**T82 — ARPL-30 identity-action control has zero structural coupling.** Binding identity actions to the canonical \(2,3,5\) ARPL channels leaves syntactically nontrivial phase-selected word order but gives

\[
K_{\rm op-phase}=0,
\qquad
\|K\|_F^2=0,
\qquad
f_{\rm coupled}=0.
\]

VERIFIED NEGATIVE CONTROL.

**T83 — Synthetic \(S_3\) carrier on the ARPL-30 clock gives exact half coupling.** On the declared three-state control domain with \(A=(01)\), \(B=(12)\), and \(I\), bound to periods \(2,3,5\), the controller places \(B\) before \(A\) exactly on the 15 even source ticks. Relative to the frozen \((A,B,I)\) reference,

\[
\|K\|_F^2=90,
\qquad
f_{\rm coupled}=\frac12.
\]

VERIFIED FINITE FIXTURE.

**T84 — Exact coupling-energy tensor factorization.** For T83,

\[
K^TK
=
(3I_3-J_3)\otimes\Pi_{\rm odd},
\]

where \(\Pi_{\rm odd}\) projects onto the 15 odd target-phase coordinates. Therefore

\[
\operatorname{rank}(K^TK)=30,
\qquad
\dim\ker(K^TK)=60,
\]

and every nonzero eigenvalue of \(K^TK\) equals \(3\). VERIFIED EXACTLY.

**T85 — Protected state-symmetric sector.** Since

\[
(3I_3-J_3)\mathbf1_3=0
\]

and permutation-orbital transport also annihilates the state-symmetric vector,

\[
\operatorname{span}\{\mathbf1_3\}
\otimes
\mathbb R^{30}
\]

is invariant under the declared synthetic composite operator and reduces exactly to the one-state ARPL phase/refinement baseline. DERIVED / EXECUTABLE.

### ARPL-30 spectral boundary

T79–T85 establish an exact finite multiscale spectral sector and an exact synthetic noncommuting coupling control. They do not establish a physical carrier, a universal operator-coupling theorem, or a new law of nature. The refinement-stable cyclic modes remain compatible with standard Fourier/cyclic-refinement mathematics.

## \(S_3\) × Fourier × refinement block decomposition

**T86 — Exact \(S_3\) state-irrep decomposition.** For the declared three-state permutation carrier with frozen word \((A,B,I)\),

\[
L_X
=
3I_3-J_3.
\]

Hence the natural three-dimensional permutation representation splits into one trivial state direction with eigenvalue \(0\) and a two-dimensional standard sector with eigenvalue \(3\). The sign irrep is absent. VERIFIED EXACTLY.

**T87 — Odd-projector Fourier selection rule.** On the 30-clock Fourier characters

\[
\phi_k(t)
=
e^{2\pi i kt/30},
\]

the odd-tick projector satisfies

\[
\Pi_{\rm odd}\phi_k
=
\frac12
\left(
\phi_k-\phi_{k+15}
\right).
\]

Therefore coupling can mix only

\[
k\longleftrightarrow k+15
\pmod{30}.
\]

DERIVED / EXECUTABLE.

**T88 — Refinement sector is preserved by the coupling projector.** For the \(6\to30\) refinement map, a Fourier character is coarse-compatible exactly when \(5\mid k\). Since \(15\equiv0\pmod5\), \(k\) and \(k+15\) have the same refinement label, and

\[
[\Pi_{\rm odd},D_{6\to30}]=0.
\]

VERIFIED ENTRY-BY-ENTRY.

**T89 — Protected trivial-state spectrum.** On the state-trivial sector,

\[
E_k^{\rm triv}
=
\beta\lambda_k+\gamma d_k,
\]

with

\[
\lambda_k
=
4\sin^2\left(\frac{\pi k}{30}\right),
\qquad
d_k\in\{0,1\}.
\]

Orbital and coupling terms vanish identically. DERIVED / EXECUTABLE.

**T90 — Standard-sector \(2\times2\) block theorem.** Each state-standard direction and Fourier pair \(\{\phi_k,\phi_{k+15}\}\) carries

\[
B_k
=
\begin{pmatrix}
3\alpha+\beta\lambda_k+\gamma d_k+\frac{3\eta}{2}
&
-\frac{3\eta}{2}
\\
-\frac{3\eta}{2}
&
3\alpha+\beta(4-\lambda_k)+\gamma d_k+\frac{3\eta}{2}
\end{pmatrix}.
\]

Every block occurs twice because the standard state irrep is two-dimensional. DERIVED / EXECUTABLE.

**T91 — Closed-form standard-sector spectrum.** The two eigenvalues of T90 are

\[
E_{k,\pm}
=
3\alpha
+
\gamma d_k
+
2\beta
+
\frac{3\eta}{2}
\pm
\sqrt{
4\beta^2
\cos^2\left(\frac{\pi k}{15}\right)
+
\frac{9\eta^2}{4}
}.
\]

For unit coefficients, the \(k=0\) block has eigenvalues \(4\) and \(9\), while the coarse-compatible \(k=5,10\) blocks have

\[
\frac{13\pm\sqrt{13}}{2}.
\]

DERIVED / NUMERICALLY CROSS-CHECKED.

**T92 — Exact dimension and refinement-origin decomposition.** The 90-dimensional synthetic joint space decomposes as

\[
90
=
30_{\rm trivial}
+
60_{\rm standard}
=
18_{\rm coarse-compatible}
+
72_{\rm refinement-detail}.
\]

The 15 standard Fourier-pair blocks split by nested refinement origin as

\[
15
=
1_{L=2}
+
2_{L=6\setminus L=2}
+
12_{L=30\setminus L=6}.
\]

The coupling respects both the state-irrep and refinement-origin splits. DERIVED / EXECUTABLE.

**T93 — Full-matrix spectral cross-check.** A direct eigensolve of the full \(90\times90\) unit-coefficient composite operator and the spectrum assembled from T89–T91 agree to maximum absolute discrepancy approximately

\[
8.9\times10^{-15}.
\]

NUMERICAL CROSS-CHECK AT FLOATING-POINT ROUNDOFF.

### Block-decomposition boundary

T86–T93 concern one declared finite synthetic \(S_3\) carrier on the canonical ARPL-30 clock. They do not establish a physical carrier, a universal \(S_3\) interpretation of ARPL, or novelty beyond standard finite-group/Fourier representation theory without an additional non-reducible invariant or prediction.

## Parity / refinement compatibility gate

**T94 — Parity/refinement compatibility iff coarse clock is even.** Let \(L\) be an even fine clock and \(c\mid L\) a canonical coarse clock. With \(D=I-UP\) the refinement-detail projector and \(\Pi_{\rm odd}\) the odd-site projector,

\[
[D,\Pi_{\rm odd}]=0
\iff
2\mid c.
\]

PROVED BY FIBER PARITY / FOURIER SUBGROUP CRITERION / EXECUTABLE.

**T95 — Exact parity/refinement commutator energy.** Under the hypotheses of T94,

\[
\|[D,\Pi_{\rm odd}]\|_F^2
=
\begin{cases}
0,&2\mid c,\\[4pt]
c/2,&2\nmid c.
\end{cases}
\]

VERIFIED WITH RATIONAL ARITHMETIC on the declared divisor corpus.

### Parity/refinement boundary

T94–T95 are finite algebraic compatibility results for canonical refinement and parity-selective multiplication. They do not establish a physical parity law.

## Coupling-period Fourier selection theorem

**T96 — Coupling energy is phase-block diagonal.** Because \(T_{\rm joint}\) and \(T_{\rm sep}\) advance the same phase tick,

\[
K^TK
=
\bigoplus_{t\in\mathbb Z/L\mathbb Z}C_t.
\]

The state-space blocks \(C_t\) and their minimal cyclic period \(P_{\rm coupling}\) are executable exactly. EXECUTABLE / EXACT.

**T97 — Exact period-divisibility hierarchy.** On one declared finite validation domain with a fixed reference word,

\[
\boxed{
P_{\rm coupling}
\mid
P_{\rm behavior}
\mid
P_{\rm word}
\mid
P_{\rm phase}.
}
\]

Behavior is a deterministic quotient of selected-word syntax, while coupling energy is a deterministic function of the resulting structural transition relative to the fixed reference. \`PhaseOperatorPeriodHierarchy\` fails closed on a non-dividing hierarchy. DERIVED / EXECUTABLE.

**T98 — Coupling period bounds Fourier block size.** If

\[
q=P_{\rm coupling}\mid L,
\]

the Fourier support of the phase-indexed coupling-energy field is contained in shifts by multiples of \(L/q\). Therefore phase characters mix only within

\[
C_r
=
\left\{
r+m\frac Lq
\pmod L
:
m=0,\ldots,q-1
\right\},
\]

and

\[
\boxed{
\text{phase-character block size}
\le
P_{\rm coupling}.
}
\]

For several periodic coefficient fields, the joint bound is controlled by \(\operatorname{lcm}(q_1,\ldots,q_m)\). DERIVED / EXECUTABLE.

**T99 — Minimal-period refinement compatibility criterion.** Let a matrix-valued fine-clock coefficient field have minimal period \(q\mid L\), and let \(E_c=UP\) be the canonical projector onto a coarse clock \(c\mid L\). Then

\[
[M,E_c]=0
\iff
q\mid c.
\]

T94 is the \(q=2\) special case. DERIVED / EXECUTABLE.

**T100 — ARPL-30 period compression is strict.** For the canonical ARPL-30 controls:

\[
(P_{\rm phase},P_{\rm word},P_{\rm behavior},P_{\rm coupling})
=
(30,30,1,1)
\]

for distinct identity actions, while the declared noncommuting three-state control gives

\[
(30,30,2,2).
\]

Thus a full 30-tick selected-word period can reduce to singleton or two-character spectral coupling blocks; the \(k\leftrightarrow k+15\) rule is exactly the \(P_{\rm coupling}=2\) specialization. VERIFIED FINITE FIXTURES.

### Coupling-period boundary

T96–T100 are finite harmonic-analysis and representation results. They do not establish a physical coupling field, quantum dynamics, physical cymatics, or a new interaction.

## Directed residual versus coupling-energy period

**T101 — Directed residual period equals behavioral period on the declared closed domain.** Let \(A_t\) be the exact structural transition induced by the selected word at phase tick \(t\), and let \(A_0\) be a fixed reference transition. Define

\[
R_t=A_t-A_0.
\]

Because subtraction by a fixed matrix is injective,

\[
R_t=R_s
\iff
A_t=A_s.
\]

Therefore, on the same declared closed validation domain,

\[
\boxed{
P_R=P_{\rm behavior}.
}
\]

The hierarchy builder verifies this equality and fails closed if it is violated. DERIVED / EXECUTABLE.

**T102 — Gram coupling energy can have a strictly shorter period than the directed residual.** With

\[
C_t=R_t^TR_t,
\]

the map \(R_t\mapsto C_t\) is not injective. Hence

\[
\boxed{
P_E\mid P_R
}
\]

with strict compression possible. A finite three-state control relative to the identity reference gives

\[
P_R=2,
\qquad
P_E=1,
\]

while the two directed residual blocks remain distinct. VERIFIED FINITE CONTROL.

**T103 — Refined period hierarchy.** Combining the finite quotient and Gram-compression results gives

\[
\boxed{
P_E
\mid
P_R
=
P_{\rm behavior}
\mid
P_{\rm word}
\mid
P_{\rm phase}.
}
\]

The spectral phase-block bound is governed by \(P_E\), while directed/order-sensitive analysis must retain \(R_t\) or another orientation-preserving object. DERIVED / EXECUTABLE.

### Residual/energy boundary

\(K^TK\) is a Gram/energy object and may erase orientation or sign information present in \(K\). Equality of coupling energies must not be promoted to equality of directed phase/operator dynamics.

## Cymatic phase-origin conjugacy

**T104 — Joint transition is phase-origin conjugate.** For a common target translation

\[
L_s=L.\operatorname{shift\_targets}(-s),
\]

let \(G_s(x,t)=(x,t+s)\). Then the shifted phase-controlled joint transition obeys

\[
\boxed{
T_{\rm joint}^{(s)}
=
G_sT_{\rm joint}G_s^T.
}
\]

DERIVED FROM T66 / EXECUTABLE CONTRACT.

**T105 — Directed residual and coupling energy are phase-origin conjugate.** The frozen separable reference commutes with \(G_s\), so

\[
K^{(s)}
=
G_sKG_s^T,
\]

and therefore

\[
\boxed{
(K^{(s)})^TK^{(s)}
=
G_sK^TKG_s^T.
}
\]

Consequently directed-residual period, coupling-energy period, rank, nullity, trace, Frobenius norm, Fourier-coset block structure, and coupling-energy eigenvalue multiplicities are invariant under common phase-origin translation. DERIVED / EXECUTABLE CONTRACT.

**T106 — Full finite cymatic operator is phase-origin isospectral.** Orbital, cyclic-phase, and canonical-refinement components commute with phase translation, while the coupling component transforms by T105. Thus

\[
\boxed{
\mathcal C^{(s)}
=
G_s\mathcal C G_s^T,
}
\]

and hence

\[
\boxed{
\operatorname{spec}\mathcal C^{(s)}
=
\operatorname{spec}\mathcal C
}
\]

including multiplicities and characteristic polynomial. The ARPL-30 branch test covers shifts \(s\in\{1,2,7,13\}\). DERIVED / EXECUTABLE CONTRACT.

### Phase-origin conjugacy boundary

T104–T106 establish a gauge-like coordinate equivariance of the declared finite modular representation only. They do not establish a physical gauge field or a physical time-translation law.

## Cymatic characteristic factorization and gap

**T107 — Exact characteristic-polynomial factorization.** For the declared \(S_3\) × ARPL-30 synthetic carrier,

\[
\chi_{\mathcal C}(z)
=
\chi_{\rm triv}(z)\chi_{\rm std}(z),
\]

with

\[
\chi_{\rm triv}(z)
=
(z-E_0^{\rm triv})
(z-E_{15}^{\rm triv})
\prod_{k=1}^{14}
(z-E_k^{\rm triv})^2
\]

and

\[
\chi_{\rm std}(z)
=
q_0(z)^2
\prod_{k=1}^{7}
q_k(z)^4,
\]

where \(q_k(z)=\det(zI_2-B_k)\). DERIVED EXACTLY FROM T89–T92.

**T108 — Standard-sector multiplicities are symmetry forced.** The \(k=0\) quadratic block occurs with state-irrep multiplicity \(2\). For \(k=1,\ldots,7\),

\[
q_{15-k}(z)=q_k(z),
\]

so each corresponding quadratic factor occurs with multiplicity \(4\). DERIVED EXACTLY.

**T109 — Unit-coefficient kernel and spectral gap.** For

\[
\alpha=\beta=\gamma=\eta=1,
\]

the declared finite composite operator has

\[
\boxed{
\dim\ker\mathcal C=1
}
\]

and exact smallest positive eigenvalue

\[
\boxed{
\operatorname{gap}(\mathcal C)=1,
}
\]

with gap multiplicity \(2\), carried by the trivial-sector characters \(k=5,25\). The standard sector is bounded below by \(4\). DERIVED EXACTLY.

**T110 — Unit finite multiplicity cross-check.** The same block spectrum has eigenvalue \(4\) with total multiplicity \(3\): one trivial \(k=15\) mode plus the two-dimensional standard \(k=0\) lower mode. The finite closed-form spectrum gives 31 distinct eigenvalue values; this distinctness count is a finite symbolic/numerical cross-check, while T107–T109 are independent exact derivations. VERIFIED FINITE CROSS-CHECK.

### Characteristic-factorization boundary

T107–T110 describe a finite PSD representation spectrum. “Spectral gap” here is not a physical mass gap, particle gap, or Hamiltonian energy gap.

## Periodic selector refinement activation

**T111 — Periodic selector has an exact refinement activation level.** Let

\[
L_1\mid L_2\mid\cdots\mid L_n
\]

be a declared refinement tower and let a periodic coefficient field have minimal period \(q\mid L_n\). Define

\[
\boxed{
L_*(q)
=
\min\{L_j:q\mid L_j\}.
}
\]

Then \(L_*(q)\) is the earliest tower level whose canonical coarse/detail projector commutes with that periodic field. DERIVED FROM T99 / EXECUTABLE.

**T112 — Full refinement-origin partition is preserved iff the selector period divides the first tower level.** The periodic field preserves every nested refinement-origin class exactly when

\[
\boxed{
q\mid L_1.
}
\]

Equivalently, \(L_*(q)=L_1\). If \(q\nmid L_1\), the field fails to commute with the first coarse projector and mixes at least one earlier-origin sector with a later refinement sector. DERIVED / EXECUTABLE.

**T113 — Multiple periodic selectors activate at the LCM period.** For selector periods \(q_1,\ldots,q_m\), define

\[
Q=\operatorname{lcm}(q_1,\ldots,q_m).
\]

The jointly generated harmonic algebra has activation level

\[
\boxed{
L_*(Q)
=
\min\{L_j:Q\mid L_j\}.
}
\]

Thus a selector family preserves a coarse level exactly when every generator period divides that level. DERIVED / EXECUTABLE.

**T114 — ARPL \(2\to6\to30\) activation classification.** On the canonical refinement tower:

- \(q=1,2\) activate at \(L=2\) and preserve all origin classes;
- \(q=3,6\) activate at \(L=6\);
- \(q=5,10,15,30\) activate only at \(L=30\).

For generator sets,

\[
\operatorname{lcm}(2,3)=6,
\qquad
\operatorname{lcm}(2,5)=10,
\qquad
\operatorname{lcm}(2,3,5)=30,
\]

so their activation levels are respectively \(6,30,30\). VERIFIED EXACTLY.

### Activation-level boundary

“Activation” means only the earliest compatible level of the declared finite refinement representation. It does not denote a physical onset scale, energy threshold, causal emergence, or natural hierarchy without independent physical binding.


## Exact harmonic support and state-sector compression

**T115 — Exact rational harmonic support is cyclotomic.** Let
[
C_tinoperatorname{Mat}_d(mathbb Q),
qquad
tinmathbb Z/qmathbb Z,
]
be a matrix-valued field. For each matrix entry define
[
p_{ij}(x)=sum_{t=0}^{q-1}(C_t)_{ij}x^t.
]
The Fourier harmonic (m) has root order
[
n=rac{q}{gcd(q,m)}.
]
That harmonic vanishes for the full matrix field iff every (p_{ij}) is divisible by the cyclotomic polynomial (Phi_n). The implementation performs this divisibility test exactly over (mathbb Q), with no floating tolerance. EXECUTABLE / EXACT.

**T116 — Rational harmonic support is a union of Galois order classes.** Because (Phi_n) is the minimal polynomial of every primitive (n)-th root over (mathbb Q), all Fourier indices with the same order
[
q/gcd(q,m)
]
are simultaneously active or simultaneously absent for a rational matrix-valued field. The executable support therefore admits an exact representation by active harmonic indices and active root orders. DERIVED / EXECUTABLE.

**T117 — Minimal period equals generated harmonic mixing size.** Let (Ssubseteqmathbb Z/qmathbb Z) be the exact nonzero Fourier support of a nonzero matrix-valued field whose minimal period is (q). Then
[
oxed{
langle Sangle=mathbb Z/qmathbb Z.
}
]
Equivalently,
[
gcd(q,S)=1
]
and the Fourier mixing component generated by the support has exactly (q) characters. Missing individual harmonics may reduce edge density but cannot reduce the global component below the true minimal period. DERIVED / EXECUTABLE.

A period-four control with exact support
[
S={1,3}
]
still generates the full four-character component. VERIFIED EXACTLY.

**T118 — Further Fourier compression requires state-sector reduction or a non-minimal period description.** Let (P) be a symmetric idempotent state projector commuting with every phase block (C_t). The invariant-sector field
[
C_t^{(P)}=PC_tP
]
may have a smaller minimal period (q_Pmid q). Its exact harmonic support then generates components of size (q_P). The implementation refuses a projector that is non-symmetric, non-idempotent, dimensionally incompatible, or noncommuting with any phase block. DERIVED / EXECUTABLE / FAIL-CLOSED.

**T119 — ARPL-30 state-irrep harmonic resolution.** For the declared synthetic ARPL-30 coupling-energy field,
[
q_{m global}=2,
qquad
S_{m global}^{(30)}={0,15}.
]
Under the exact three-state permutation projectors:
[
q_{m triv}=1,
qquad
S_{m triv}=arnothing,
]
while
[
q_{m std}=2,
qquad
S_{m std}^{(30)}={0,15}.
]
Thus the trivial state irrep has singleton phase-character blocks, whereas the standard irrep retains the (kleftrightarrow k+15) two-character selection rule. VERIFIED BY EXACT PROJECTED MATRIX ALGEBRA.

### Harmonic-support correction and boundary

The earlier statement that a minimal-period (q) field might globally split into Fourier components smaller than (q) merely because some harmonics vanish is too weak and can be misleading. For the true minimal period, the exact support necessarily generates the full (q)-component. Additional compression is sector-dependent.

T115–T119 are finite harmonic-analysis statements. They do not establish a physical carrier, physical frequency spectrum, quantum transition rule, or physical selection law.


## Gram harmonic-transfer theorem

**T120 — Gram-energy support lies in the quadratic residual closure.** Let the exact directed residual field on a finite clock be
[
R_t
=
sum_{kin S_R}
widehat R_k,e^{2pi i kt/L},
]
and let
[
C_t=R_t^TR_t.
]
Because time-domain multiplication becomes cyclic convolution in the dual group,
[
oxed{
S_E
subseteq
S_R+S_R
pmod L,
}
]
where (S_E) is the exact support of (C_t). For real rational fields, (S_R=-S_R), so the same closure may be written (S_R-S_R). The implementation verifies this support gate exactly. DERIVED / EXECUTABLE.

**T121 — Gram compression can erase directed harmonics.** Equality of Gram energies does not imply equality of directed residuals. In the finite orientation-loss control,
[
S_R={0,3}subsetmathbb Z/6mathbb Z,
]
while
[
S_E={0}.
]
Thus the directed harmonic (3) disappears under (R_tmapsto R_t^TR_t). VERIFIED EXACTLY.

**T122 — Gram energy can contain harmonics absent from the directed residual.** For the exact scalar residual field
[
R=(1,0,-1,0)
]
on (mathbb Z/4mathbb Z),
[
S_R={1,3},
]
but
[
R_t^2=(1,0,1,0)
]
has
[
oxed{
S_E={0,2}.
}
]
Hence Gram formation may generate DC and sum-frequency harmonics not present in (S_R), while still satisfying T120 because
[
{0,2}
=
{1,3}+{1,3}
pmod4.
]
VERIFIED EXACTLY.

**T123 — Matched ARPL-30 control retains its complete period-two support through Gram formation.** For the declared matched synthetic ARPL-30 carrier,
[
S_R=S_E={0,15},
]
so no residual-only or energy-only harmonic remains. The exact quadratic closure is also ({0,15}). VERIFIED EXACTLY.

### Gram harmonic-transfer boundary

The Gram field (R_t^TR_t) is a quadratic energy representation. It may erase orientation-sensitive harmonics and generate quadratic harmonics. Therefore its Fourier support is not a lossless encoding of directed phase/operator dynamics. T120–T123 are finite harmonic-analysis statements only.


## Invariant-sector harmonic direct sum

**T124 — Complete invariant-sector families reconstruct global harmonic support.** Let
[
P_a=P_a^T=P_a^2
]
be non-zero state projectors satisfying
[
P_aP_b=0
quad(a
e b),
qquad
sum_a P_a=I,
]
and assume
[
[P_a,C_t]=0
]
for every phase block (C_t). Then
[
C_t
=
igoplus_a
P_aC_tP_a
]
and the exact global Fourier support is the union of the sector supports:
[
oxed{
S_{m global}
=
igcup_a S_a.
}
]
The implementation validates completeness, orthogonality, invariance and exact support reconstruction fail-closed. DERIVED / EXECUTABLE.

**T125 — Global minimal period is the LCM of invariant-sector periods.** Under T124, if the sector fields have minimal periods (q_a), then
[
oxed{
q_{m global}
=
operatorname{lcm}_a(q_a).
}
]
A generic two-sector control with sector periods (2) and (3) reconstructs global period (6) exactly. DERIVED / VERIFIED FINITE CONTROL.

**T126 — ARPL-30 state-irrep direct sum reconstructs the global period and support.** For the exact trivial/standard projector pair of the declared three-state carrier:
[
(q_{m triv},q_{m std})
=
(1,2),
]
so
[
operatorname{lcm}(1,2)=2=q_{m global}.
]
The sector support union is
[
arnothing
cup
{0,15}
=
{0,15}
=
S_{m global}.
]
VERIFIED EXACTLY.

### Direct-sum boundary

T124–T126 require a complete family of invariant orthogonal projectors. An incomplete, overlapping, non-invariant or degenerate projector family is rejected. These statements are finite representation/harmonic-analysis results, not physical superselection rules.


## Lagged directed-orientation tensor

**T127 — Lagged cross-response splits exactly into symmetric and orientation tensors.** For a non-zero cyclic lag (ell), define
[
X_t^{(ell)}
=
R_t^TR_{t+ell}.
]
Then
[
S_t^{(ell)}
=
rac12
left(
X_t^{(ell)}
+
(X_t^{(ell)})^T
ight)
]
is symmetric, while
[
oxed{
Omega_t^{(ell)}
=
rac12
left(
X_t^{(ell)}
-
(X_t^{(ell)})^T
ight)
}
]
is antisymmetric. The implementation evaluates both exactly on rational residual blocks and separately tracks their minimal periods. EXECUTABLE / EXACT.

**T128 — Lagged orientation can remain non-zero when instantaneous Gram energy has lost direction.** In the finite three-state orientation-loss control,
[
P_R=2,
qquad
P_E=1,
]
but for lag (ell=1),
[
Omega_t^{(1)}
e0.
]
The cross-response period is (2), the symmetric lagged period is (1), and the orientation period is (2). Moreover
[
oxed{
|Omega_t^{(1)}|_F^2
=
rac{27}{2}
}
]
for every tick. VERIFIED EXACTLY.

**T129 — The lagged orientation witness recovers the Gram-lost harmonic in the control fixture.** For the same six-clock control, the directed residual has lifted support
[
S_R={0,3},
]
while the Gram energy has
[
S_E={0}.
]
The lag-one orientation tensor field has exact support
[
oxed{
S_{Omega}={3},
}
]
which equals the residual-only harmonic
[
S_Rsetminus S_E.
]
VERIFIED EXACTLY ON THE DECLARED CONTROL.

**T130 — Identity-action control has zero lagged orientation.** For the declared identity-action ARPL-30 negative control,
[
R_t=0
]
for every phase tick, and therefore all lagged cross, symmetric, and orientation tensors vanish. The implementation also rejects zero cyclic lag as a meaningless orientation request. VERIFIED NEGATIVE CONTROL / FAIL-CLOSED.

### Lagged-orientation boundary

(Omega_t^{(ell)}) is an antisymmetric finite representation tensor designed to retain order/orientation information that an instantaneous Gram map may erase. It is not Berry curvature, a gauge field, angular momentum, vorticity, or a physical transport tensor without an independently supplied physical binding. T129 is a fixture-specific recovery witness, not a universal reconstruction theorem.


**T131 — Lagged orientation profile is phase-origin equivariant.** Under a common target translation by (-s), the directed residual profile rotates as (R_t^{(s)}=R_{t+s}). Therefore for fixed lag (ell),
[
X_t^{(ell,s)}
=
X_{t+s}^{(ell)},
qquad
S_t^{(ell,s)}
=
S_{t+s}^{(ell)},
qquad
Omega_t^{(ell,s)}
=
Omega_{t+s}^{(ell)}.
]
Hence cross, symmetric and orientation periods, together with the mean orientation Frobenius scalar, are invariant under phase-origin translation. The branch test covers shifts (sin{1,2,5}) on the six-clock orientation control. DERIVED / EXECUTABLE CONTRACT.


## Multi-lag directed-orientation spectrum

**T132 — Multi-lag orientation spectrum is exactly reverse-lag paired.** For every non-zero cyclic lag (ell),
[
oxed{
Omega_t^{(-ell)}
=
-Omega_{t-ell}^{(ell)}.
}
]
Therefore opposite lags have equal mean orientation Frobenius magnitude and carry the same orientation information up to phase translation and sign. The implementation checks this identity exactly for every lag. DERIVED / EXECUTABLE.

**T133 — Lag-orientation observables are periodic in lag with period dividing the directed residual period.** If
[
R_{t+P_R}=R_t,
]
then replacing (ell) by (ell+P_R) leaves (R_{t+ell}) unchanged. Hence the complete lagged orientation family, the active/inactive lag pattern, and the mean orientation-magnitude sequence are all (P_R)-periodic in the lag coordinate. Their minimal lag periods therefore satisfy
[
oxed{
P_{Omega,mathrm{lag}}
mid
P_R,
}
]
with the same divisibility for activity and mean-magnitude lag periods. DERIVED / EXECUTABLE.

**T134 — Orientation-loss control resolves odd/even lag classes exactly.** For the declared six-clock three-state orientation-loss control,
[
P_R=2.
]
The exact active lag set is
[
oxed{
{1,3,5},
}
]
while
[
{2,4}
]
is orientation-inactive. The full lag activity sequence is
[
(0,1,0,1,0,1),
]
its minimal lag period is (2), and
[
overlineomega_ell
=
egin{cases}
27/2,&ell	ext{ odd},\
0,&ell	ext{ even}.
end{cases}
]
The exact lag-domain harmonic support of the mean orientation sequence is
[
oxed{
{0,3}
}
]
on the six-clock. VERIFIED EXACTLY.

**T135 — Multi-lag orientation does not universally reconstruct the directed residual period.** A one-dimensional residual field with exact period
[
P_R=3
]
has
[
Omega_t^{(ell)}equiv0
]
for every lag because every (1	imes1) antisymmetric matrix is zero. Its lag-orientation activity, mean-magnitude and full orientation-family periods all collapse to (1). Thus
[
oxed{
P_{Omega,mathrm{lag}}<P_R
}
]
is possible. VERIFIED NEGATIVE CONTROL.

**T136 — Identity-action control is orientation-inactive at every lag.** The ARPL-30 identity-action control has zero directed residual, hence every non-zero lag is orientation-inactive, all lag-orientation scalar sequences have period (1), and the exact mean-lag harmonic field is zero. VERIFIED NEGATIVE CONTROL.

### Multi-lag orientation boundary

The lag family provides exact orientation-sensitive diagnostics and can expose a directed periodic class when antisymmetric cross-response is present. It is not a universal period-reconstruction algorithm. A vanishing orientation spectrum may reflect commuting, collinear, scalar, or otherwise orientation-degenerate directed dynamics rather than absence of nontrivial behavior.


## Complete residual relational Gram

**T137 — Complete cross-time residual Gram contains every lagged cross-response.** Let
[
W
=
egin{bmatrix}
R_0 & R_1 & cdots & R_{L-1}
end{bmatrix}
]
be the horizontal concatenation of the directed residual matrices. Define
[
oxed{
mathcal G_R
=
W^TW.
}
]
Its ((t,s)) state block is exactly
[
(mathcal G_R)_{ts}
=
R_t^TR_s.
]
Therefore every instantaneous Gram block (R_t^TR_t) and every lagged cross-response (R_t^TR_{t+ell}) is a literal block of one complete symmetric PSD relational Gram object. EXECUTABLE / EXACT.

**T138 — Complete residual relational Gram is invariant under one common left orthogonal frame change.** For any orthogonal state-space transform
[
Q^TQ=I
]
applied uniformly to every residual,
[
R_tmapsto QR_t,
]
the complete block Gram satisfies
[
oxed{
mathcal G_{QR}
=
mathcal G_R.
}
]
The branch control uses an exact signed-permutation orthogonal matrix and verifies every block entry exactly. DERIVED / EXECUTABLE.

**T139 — Complete residual relational Gram determines the residual sequence up to a common left orthogonal transform.** Suppose two real residual families ({R_t}) and ({R'_t}), represented in the same state dimension, satisfy
[
W^TW=(W')^TW'.
]
Then the labelled columns of (W) and (W') have identical pairwise inner products. The correspondence between their column spans is therefore an isometry, which extends to some
[
Qin O(d)
]
such that
[
oxed{
R'_t=QR_t
quad
	ext{for every }t.
}
]
Thus the complete cross-time Gram is a lossless invariant of the finite residual sequence modulo one common left orthogonal frame. DERIVED FROM FINITE GRAM REPRESENTATION THEORY.

**T140 — Instantaneous Gram energy does not determine temporal ordering.** On the declared orientation-loss control, the two residual classes have identical instantaneous energies
[
R_0^TR_0
=
R_1^TR_1.
]
An alternating sequence and a grouped sequence built from the same residual classes therefore have identical instantaneous Gram block at every tick, yet their complete cross-time Gram matrices differ:
[
oxed{
mathcal G_R

e
mathcal G_{R'}.
}
]
Hence the off-diagonal cross-time blocks contain genuine labelled temporal-relation information absent from the instantaneous energy sequence. VERIFIED EXACTLY.

**T141 — Relational Gram rank is the residual configuration rank.** Since
[
mathcal G_R=W^TW,
]
[
oxed{
operatorname{rank}mathcal G_R
=
operatorname{rank}W
le d.
}
]
For the declared three-state orientation-loss control the exact rank is (2), even though (mathcal G_R) is an (18	imes18) block matrix. VERIFIED EXACTLY.

### Relational-Gram boundary

The common left orthogonal ambiguity is a representation-frame ambiguity of this finite real matrix model. It is not automatically a physical gauge symmetry. The complete relational Gram is lossless only modulo that common left orthogonal action; it does not recover an absolute left frame.


**T142 — Instantaneous, symmetric-lag and orientation tensors are projections of one relational Gram.** Writing
[
G_{ts}
=
R_t^TR_s
]
for the state block of (mathcal G_R),
[
oxed{
C_t=G_{tt},
}
]
[
oxed{
S_t^{(ell)}
=
rac12
left(
G_{t,t+ell}
+
G_{t+ell,t}
ight),
}
]
and
[
oxed{
Omega_t^{(ell)}
=
rac12
left(
G_{t,t+ell}
-
G_{t+ell,t}
ight).
}
]
Thus instantaneous coupling energy, lagged symmetric response and lagged orientation are not independent primitives; they are diagonal, block-symmetric and block-antisymmetric projections of the complete residual relational Gram. DERIVED / EXECUTABLE.


**T143 — Residual relational Gram is phase-origin equivariant.** Under a common target translation by (-s),
[
R_t^{(s)}=R_{t+s}.
]
Let (P_s) be the corresponding phase-block permutation on the (dL)-dimensional Gram index space. Then
[
oxed{
mathcal G_R^{(s)}
=
P_smathcal G_RP_s^T.
}
]
Hence rank and the unlabeled spectrum of the complete relational Gram are phase-origin invariant, while the labelled cross-time blocks undergo only simultaneous cyclic relabelling of both phase indices. The branch test checks (sin{1,2,7,13}) on the matched ARPL-30 synthetic carrier. DERIVED / EXECUTABLE CONTRACT.


## Residual phase kernel and exact Wiener–Khinchin scalar

**T144 — Residual phase kernel is a two-sided orthogonal invariant scalar Gram.** Define
[
oxed{
kappa_{ts}
=
operatorname{Tr}(R_t^TR_s)
=
langle R_t,R_sangle_F.
}
]
Then (kappa) is the Gram matrix of the vectorized residuals, hence symmetric positive semidefinite with
[
operatorname{rank}kappale d^2.
]
For common orthogonal left and right frame changes
[
R_tmapsto Q_LR_tQ_R,
qquad
Q_L^TQ_L=Q_R^TQ_R=I,
]
[
oxed{
kappa'_{ts}=kappa_{ts}.
}
]
DERIVED / EXECUTABLE.

**T145 — Exact finite matrix Wiener–Khinchin relation.** Define the cyclic lag autocorrelation
[
a_ell
=
rac1L
sum_{t=0}^{L-1}
langle R_t,R_{t+ell}angle_F.
]
With the unnormalised finite Fourier transform
[
widehat R_k
=
sum_{t=0}^{L-1}
R_t e^{-2pi i kt/L},
]
the Fourier transform of (a_ell) satisfies
[
oxed{
widehat a_k
=
rac1L
|widehat R_k|_F^2.
}
]
Therefore (widehat a_k=0) iff the complete matrix harmonic (widehat R_k) vanishes. DERIVED EXACTLY.

**T146 — Scalar lag autocorrelation preserves the exact residual harmonic support and period.** From T145,
[
oxed{
S_a=S_R.
}
]
Consequently the true minimal cyclic period of the scalar autocorrelation equals the directed residual period:
[
oxed{
P_a=P_R.
}
]
The implementation computes both supports independently through the exact cyclotomic layer and fails closed if either support or period differs. DERIVED / EXECUTABLE.

**T147 — Orientation-loss control is recovered by the scalar phase kernel.** For the declared six-clock three-state control,
[
a_ell
=
(6,3,6,3,6,3),
]
so
[
P_a=2
]
and the exact lag-domain support is
[
oxed{
S_a={0,3}=S_R.
}
]
Thus the scalar kernel retains the directed residual period even though the instantaneous Gram-energy period has collapsed to (P_E=1). VERIFIED EXACTLY.

**T148 — Scalar phase kernel can retain the directed period when antisymmetric orientation vanishes identically.** For the one-dimensional period-three negative orientation control,
[
P_R=3,
qquad
Omega_t^{(ell)}equiv0.
]
Nevertheless
[
a_ell
=
left(
rac53,
rac23,
rac23
ight),
]
which has exact period
[
oxed{
P_a=3.
}
]
Thus the Frobenius phase kernel and the antisymmetric orientation tensor are complementary diagnostics. VERIFIED EXACTLY.

**T149 — Small finite falsification sweep for autocorrelation period equality.** Every scalar sequence over the alphabet
[
{-1,0,1}
]
on clocks
[
1le Lle8
]
was checked independently for
[
P_a=P_R.
]
All
[
oxed{9840/9840}
]
cases passed. This finite sweep is corroborative; T145–T146 provide the general finite proof.

### Residual-phase-kernel boundary

The scalar kernel preserves the harmonic support of the residual sequence but does not preserve its full matrix orientation or state-space geometry. It is invariant under a much larger common left/right orthogonal frame action than the complete matrix-valued relational Gram. It is therefore a compact spectral/period invariant, not a lossless reconstruction of (R_t).


## Reference-free residual phase geometry

**T150 — Residual phase distance is reference-word independent.** Let the structural transition at phase tick \(t\) be \(A_t\), and let a fixed reference transition be \(B\). The residual is
\[
R_t=A_t-B.
\]
For any second fixed reference \(B'\),
\[
R'_t=A_t-B'.
\]
Therefore
\[
R_t-R_s=A_t-A_s=R'_t-R'_s,
\]
and hence
\[
\boxed{
\|R_t-R_s\|_F^2
=
\|R'_t-R'_s\|_F^2.
}
\]
The branch test compares the default frozen reference, the identity reference, and a reversed fixed word and obtains identical distance geometry. DERIVED / EXECUTABLE.

**T151 — Zero residual distance reconstructs the finite behavior quotient.** On a declared closed state domain,
\[
\|R_t-R_s\|_F^2=0
\iff
R_t=R_s
\iff
A_t=A_s.
\]
Thus the zero-distance equivalence classes are exactly the structural behavior classes. The minimal cyclic shift preserving every class equals
\[
\boxed{
P_{\rm distance}=P_R=P_{\rm behavior}.
}
\]
DERIVED / EXECUTABLE.

**T152 — Mean lag distance is determined by the residual phase kernel.** Define
\[
d_\ell^2
=
\frac1L
\sum_t
\|R_t-R_{t+\ell}\|_F^2
\]
and
\[
a_\ell
=
\frac1L
\sum_t
\langle R_t,R_{t+\ell}\rangle_F.
\]
Then
\[
\boxed{
d_\ell^2
=
2(a_0-a_\ell).
}
\]
Consequently
\[
\boxed{
P_d=P_a=P_R.
}
\]
The implementation checks this identity exactly. DERIVED / EXECUTABLE.

**T153 — Centering removes exactly the reference/DC harmonic.** Let
\[
\bar R
=
\frac1L\sum_tR_t,
\qquad
\widetilde R_t=R_t-\bar R.
\]
A change of fixed reference adds one constant matrix to every \(R_t\), so \(\widetilde R_t\) is reference independent. In Fourier space,
\[
\widehat{\widetilde R}_0=0,
\qquad
\widehat{\widetilde R}_k=\widehat R_k
\quad(k\ne0).
\]
Therefore
\[
\boxed{
S_{\widetilde R}
=
S_R\setminus\{0\}.
}
\]
For every nonconstant residual orbit the centered field retains the full directed period \(P_R\). DERIVED / EXECUTABLE.

**T154 — Reference-free lag-distance support retains all dynamic harmonics.** For \(k\ne0\), T145 and T152 give
\[
\widehat{d^2}_k
=
-2\widehat a_k
=
-\frac{2}{L}
\|\widehat R_k\|_F^2.
\]
Hence
\[
k\ne0:
\qquad
\widehat{d^2}_k\ne0
\iff
\widehat R_k\ne0.
\]
For a nonconstant orbit the DC component of \(d_\ell^2\) is strictly positive, so
\[
\boxed{
S_{d^2}
=
\{0\}
\cup
\left(S_R\setminus\{0\}\right).
}
\]
For a constant orbit, \(d_\ell^2\equiv0\). DERIVED / EXECUTABLE.

**T155 — Double-centering gives the exact reference-free residual Gram.** Let
\[
D^2_{ts}
=
\|R_t-R_s\|_F^2
\]
and
\[
H
=
I-\frac1L\mathbf1\mathbf1^T.
\]
Then
\[
\boxed{
B
=
-\frac12HD^2H
}
\]
is the Gram matrix of the centered vectorized residuals
\[
\operatorname{vec}(R_t-\bar R).
\]
Thus \(B\) reconstructs the complete labelled residual point geometry modulo one common translation and one orthogonal transform in the vectorized residual space. DERIVED / EXECUTABLE.

**T156 — Affine residual rank can be strictly smaller than raw residual rank.** In the declared two-class orientation-loss control, the complete raw residual relational Gram has rank
\[
2,
\]
while the centered reference-free Gram has
\[
\boxed{
\operatorname{rank}B=1.
}
\]
Every phase point lies at squared radius
\[
\frac32
\]
from the residual centroid. This distinguishes raw reference-dependent span dimension from reference-free affine behavior dimension. VERIFIED EXACTLY.

### Reference-free geometry boundary

The centered residual geometry is complete only modulo Euclidean isometries of the vectorized residual point cloud: a common translation plus an orthogonal transformation. That orthogonal group is generally larger than the physically or operator-theoretically meaningful left/right matrix-frame group. The result is therefore a finite relational geometry invariant, not a physical spacetime metric or gauge law.


## Information hierarchy and phase-retrieval no-go

**T157 — The full Frobenius phase kernel is a complete vectorized Gram invariant.** Let
\[
r_t=\operatorname{vec}(R_t)\in\mathbb R^{d^2},
\]
and define
\[
\kappa_{ts}
=
\langle r_t,r_s\rangle.
\]
If two labelled residual families have the same full matrix \(\kappa\), then their vectorized point configurations have the same Gram matrix and therefore differ by one common orthogonal transformation in \(\mathbb R^{d^2}\):
\[
\boxed{
r'_t=Qr_t,
\qquad
Q\in O(d^2).
}
\]
Thus the full phase kernel is complete modulo a vectorized orthogonal frame, but generally forgets the matrix-product structure preserved by the stronger block relational Gram \(\mathcal G_R\). DERIVED FROM FINITE GRAM THEORY.

**T158 — Lag autocorrelation is not a complete orbit invariant.** The scalar
\[
a_\ell
=
\frac1L\sum_t\kappa_{t,t+\ell}
\]
is only a cyclic-diagonal average of the full phase kernel. Distinct residual orbits can therefore share the same \(a_\ell\), period and harmonic support.

A concrete exact six-clock scalar pair is
\[
x=(-1,-1,0,0,0,1),
\]
\[
y=(-1,0,-1,0,1,0).
\]
Both have
\[
\boxed{
a_\ell
=
\left(
\frac12,
0,
-\frac16,
0,
-\frac16,
0
\right),
}
\]
the same minimal period \(6\), and the same exact harmonic support. Yet \(y\) is not obtainable from \(x\) by cyclic shift, reversal, or global sign. Their full phase kernels differ. VERIFIED EXACTLY.

**T159 — Reference-free distance geometry distinguishes the homometric control.** For the pair in T158,
\[
D_x^2\ne D_y^2
\]
even though
\[
a^{(x)}_\ell=a^{(y)}_\ell.
\]
Thus the full reference-free pairwise distance geometry retains labelled relational information lost by lag averaging. VERIFIED EXACTLY.

**T160 — Current information flow is strictly lossy under projection/averaging.** The implemented finite objects obey the deterministic flow
\[
\boxed{
\{R_t\}
\longrightarrow
\mathcal G_R
\longrightarrow
\kappa
\longrightarrow
\begin{cases}
D^2\\
a_\ell
\end{cases}
}
\]
with
\[
D^2
\longrightarrow
\begin{cases}
B_{\rm centered}\\
d_\ell^2
\end{cases}
\]
and
\[
a_\ell
\longrightarrow
\text{power/support invariants}.
\]
Each arrow may discard structure unless the corresponding quotient ambiguity is explicitly accepted. In particular, lag averaging is not invertible in general. DERIVED / EXECUTABLE RELATIONS.

### Information-hierarchy boundary

“Complete” always means complete only modulo the explicitly stated representation symmetry. The block relational Gram is complete modulo a common left orthogonal frame; the full Frobenius phase kernel is complete modulo a larger orthogonal action on vectorized residual space; distance geometry additionally removes common translation; lag autocorrelation and lag distance are lossy spectral summaries.


**T161 — Residual information hierarchy cross-validates all implemented projections.** The executable \`ResidualInformationHierarchyReport\` rebuilds the matrix relational Gram, Frobenius phase kernel, reference-free distance geometry, centered geometry, and multi-lag orientation family from one directed residual profile. It fails closed unless the exact identities
\[
\kappa_{ts}
=
\operatorname{Tr}\big((\mathcal G_R)_{ts}\big),
\]
\[
D^2_{ts}
=
\kappa_{tt}+\kappa_{ss}-2\kappa_{ts},
\]
and
\[
B_{\rm centered}
=
H\kappa H
=
-\frac12HD^2H
\]
all agree, while the period and rank bounds remain mutually consistent. VERIFIED BY EXECUTABLE CROSS-CONTRACTS.


## Reference-free behavior quotient

**T162 — Reference-free distance quotient reconstructs the finite behavior partition.** Let
\[
D^2_{ts}
=
\|R_t-R_s\|_F^2.
\]
Because
\[
D^2_{ts}=0
\iff
A_t=A_s
\]
on the declared closed validation domain, the equivalence classes induced by zero distance are exactly the structural behavior classes used by \`BehaviorQuotientGraph\`. The branch test verifies equality of the two partitions up to class relabelling. DERIVED / EXECUTABLE.

**T163 — Cyclic tick order reconstructs behavior-edge counts and masses.** Once the distance classes \(c_t\) are known, the quotient transition multigraph is determined by
\[
c_t\longrightarrow c_{t+1}
\]
over the finite phase clock. Therefore class counts, masses, edge counts and edge masses are reconstructible from
\[
(D^2,\ t\mapsto t+1)
\]
without operator-word labels. The reconstructed edge statistics agree exactly with \`BehaviorQuotientGraph\` after the unique tick-induced relabelling of classes. VERIFIED EXACTLY.

**T164 — Reference-free behavior quotient is invariant under fixed reference-word replacement.** Replacing the fixed transition \(B\) by any other fixed transition \(B'\) translates every residual by one common matrix but leaves all pairwise distances unchanged. Hence the complete distance-derived behavior quotient — classes, masses, tick assignments, behavioral period and edge counts — is unchanged. VERIFIED WITH THREE DISTINCT FIXED REFERENCES.

**T165 — Reference-free behavior quotient is richer than lag autocorrelation but poorer than the word graph.** The homometric six-clock pair from T158 has identical lag autocorrelation, period and harmonic support, but different distance-derived tick-class sequences and edge sets. Thus the distance quotient retains labelled behavior geometry lost by lag averaging. Conversely it does not recover the concrete operator permutations or word labels stored by \`PhaseWordGraph\`. VERIFIED FINITE NO-GO / REPRESENTATION BOUNDARY.

### Reference-free quotient boundary

The distance quotient is a quotient of finite structural action on a declared validation domain. It is not global operator equality and does not identify which syntactic operator words generated a behavior class. Its gain is reference independence; its deliberate loss is operator-word identity.
