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

**T94 — Parity/refinement compatibility iff coarse clock is even.** Let \(L\) be an even fine clock and \(c\mid L\) a canonical coarse clock. With \(D=I-UP\) the canonical refinement-detail projector and \(\Pi_{\rm odd}\) the odd-site projector,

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

The odd-\(c\) value follows from an exact \(1/2\) contribution per refinement fiber. VERIFIED WITH RATIONAL ARITHMETIC for every divisor of

\[
L\in\{6,10,12,18,30\}.
\]

### Parity/refinement boundary

T94–T95 are finite algebraic compatibility results for canonical refinement and parity-selective multiplication. They do not establish a physical parity law or require natural systems to use even refinement clocks.


## Periodic coupling energy / Fourier coset theorem

**T96 — Coupling energy is phase-block diagonal.** For the declared joint-clock indexing, \(T_{\rm joint}\) and \(T_{\rm sep}\) advance the same phase tick. Therefore

\[
K^TK
=
\bigoplus_{t=0}^{L-1}E_t
\]

for finite state-space blocks \(E_t\). EXECUTABLE / EXACT.

**T97 — Minimal coupling-energy period determines Fourier cosets.** If the block sequence \(E_t\) has minimal period \(q\mid L\), its Fourier support lies at multiples of \(L/q\). Hence phase characters can mix only inside

\[
C_r
=
\left\{
r+m\frac{L}{q}
\pmod L
:
m=0,\ldots,q-1
\right\},
\]

with \(L/q\) cosets and phase block-size bound \(q\). DERIVED / EXECUTABLE.

**T98 — Combined periodic fields use the LCM period.** For admitted coefficient fields with periods \(q_1,\ldots,q_n\mid L\), the joint Fourier mixing is bounded by the cosets generated by

\[
q_{\rm comb}
=
\operatorname{lcm}(q_1,\ldots,q_n).
\]

DERIVED / EXECUTABLE.

**T99 — Periodic coupling/refinement compatibility.** Let a time mask have minimal period \(q\mid L\), and let \(c\mid L\) be a canonical coarse clock. Multiplication by the mask commutes with the canonical coarse/refinement projector iff

\[
q\mid c.
\]

T94 is the special case \(q=2\). DERIVED / EXECUTABLE.

**T100 — ARPL-30 coupling-period compression.** On the declared synthetic ARPL-30 carrier,

\[
P_{\rm phase}=30,
\qquad
P_{\rm word}=30,
\qquad
P_{\rm behavior}=2,
\qquad
P_{K^TK}=2.
\]

Thus the measured coupling energy yields the 15 Fourier pairs \((k,k+15)\). For the identity-action fixture, \(P_{\rm word}=30\) but \(P_{K^TK}=1\). VERIFIED FINITE FIXTURES.

### Periodic-coupling boundary

T96–T100 are finite Fourier/refinement results. They do not establish a universal physical coupling period or physical selection rule.


## Coupling-period Fourier selection theorem

**T94 — Coupling-energy phase blocks are exact.** For the finite joint/reference construction in which both transitions advance the same phase tick, the coupling energy (K^T K) is block-diagonal in the phase coordinate before Fourier transformation:
[
K^TK=igoplus_{tinmathbb Z/Lmathbb Z} C_t.
]
The implementation extracts these state-space blocks exactly and computes their minimal cyclic period (P_{m coupling}). EXECUTABLE / EXACT.

**T95 — Exact period-divisibility hierarchy.** On one declared finite validation domain with a fixed reference word,
[
oxed{
P_{m coupling}
mid
P_{m behavior}
mid
P_{m word}
mid
P_{m phase}.
}
]
Behavior is a deterministic quotient of selected-word syntax, while coupling energy is a deterministic function of the resulting structural transition relative to the fixed reference. `PhaseOperatorPeriodHierarchy` fails closed if this divisibility chain is violated. DERIVED / EXECUTABLE.

**T96 — Coupling period bounds Fourier block size.** If
[
q=P_{m coupling}mid L,
]
then the Fourier support of the phase-indexed coupling-energy coefficient field is contained in
[
left{
mL/q:m=0,ldots,q-1
ight}.
]
Therefore phase characters can mix only inside the corresponding cosets, giving
[
oxed{
	ext{phase-character block size}le q=P_{m coupling}.
}
]
Actual blocks may split further when harmonics vanish or additional state symmetries are present. DERIVED / EXECUTABLE.

**T97 — Multiple periodic coefficient fields combine by LCM.** Periodic coefficient fields with periods (q_1,ldots,q_m), all dividing the fine clock (L), generate Fourier blocks controlled by
[
oxed{
q_{m joint}=operatorname{lcm}(q_1,ldots,q_m).
}
]
The corresponding Fourier cosets are executable through `combined_periodic_fourier_cosets`. DERIVED / EXECUTABLE.

**T98 — Minimal-period refinement compatibility criterion.** Let a matrix-valued fine-clock coefficient field have minimal period (q), and let (E_c=UP) be the canonical projector onto a coarse clock (cmid L). Then
[
[M,E_c]=0
quadLongleftrightarrowquad
qmid c.
]
This was checked with exact finite commutators for generic periodic masks across multiple clocks and all divisor coarse periods in the declared test corpus. DERIVED / EXECUTABLE.

**T99 — ARPL-30 period compression is strict.** For the canonical ARPL-30 controller:
- distinct identity actions give
  [
  (P_{m phase},P_{m word},P_{m behavior},P_{m coupling})
  =(30,30,1,1);
  ]
- the declared noncommuting three-state control gives
  [
  (30,30,2,2).
  ]
Thus a full 30-tick selected-word period can reduce to singleton or two-character spectral coupling blocks. VERIFIED FINITE FIXTURES.

**T100 — Parity selection is the (P_{m coupling}=2) specialization.** The earlier (kleftrightarrow k+15) ARPL-30 selection rule is exactly the period-two case of T96. Its compatibility with the (6	o30) refinement split follows from
[
2mid6.
]
DERIVED FROM T96/T98.

### Coupling-period boundary

T94--T100 are finite harmonic-analysis and representation results. They do not establish a physical coupling field, quantum dynamics, physical cymatics, or a new interaction. Their project-level consequence is an exact spectral-compression rule for finite phase-controlled operator systems.
