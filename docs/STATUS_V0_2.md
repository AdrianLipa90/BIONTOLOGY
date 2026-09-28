# BIONTOLOGY v0.2 — Current Status

Date: 2026-09-28
Branch: feat/relational-phase-core-v0.2

This file is the compact state map for the current v0.2 branch.
Detailed proofs, tests, receipts, and boundaries remain in their dedicated files.

## 1. Architecture

Current executable flow:

\[
\boxed{
\text{RelationalState}
\leftrightarrow
\text{Operator word}
}
\]

with the phase/control extension

\[
\boxed{
\text{domain record}
\to
\text{PhaseObservation}
\to
\text{matched operator permutation}
\to
\text{RelationalState}.
}
\]

The current modules are:

- src/biontology/core.py — relational states, operators, ordered histories;
- src/biontology/phase.py — exact modular phases, CRT, common-clock refinement, finite orbit tracing;
- src/biontology/adapters.py — typed one-way domain adapters;
- src/biontology/control.py — matched phase-word ordering and A/B control;
- src/biontology/integrations/arpl.py — versioned On-Primes record ingestion and self-checking case validation;
- src/biontology/word_graph.py — phase-selected word graph, behavioral quotient, behavioral addressing;
- src/biontology/braid.py — Artin, distant-commutation, inverse, invariant-domain, and phase-braid admission gates;
- src/biontology/chromosome_phase.py — finite D/I/T/R reference experiments.

## 2. Validated exact representation layer

Validated:

- exact modular phase states in \(\mathbb Z/q\mathbb Z\);
- generalized CRT compatibility;
- exact finite joint-hit density;
- cumulative LCM phase clocks;
- exact branching factors;
- finite deterministic prefix/cycle decomposition;
- exact rational channel weights;
- typed fail-closed domain adapter boundary.

These results are representation/dynamics infrastructure. They are not claims about physical carriers or universal biology.

## 3. On-Primes / ARPL bridge

Current direction:

\[
\boxed{
\text{On-Primes}
\longrightarrow
\text{versioned plain records}
\longrightarrow
\text{BIONTOLOGY}.
}
\]

No reverse package dependency is introduced.

Shared record schema:

biontology.arpl-channel-record/v1

The shared multi-h corpus is byte-identical across both repositories:

Git blob SHA:

7093262e1a8f737e583e890f9f48c3ff3a4ae068

Coverage:

\[
h\in\{6,12,18,30,42\}
\]

with 26 active channel records.

Validated on that corpus:

- every \((p,e_p,\rho_p,w_p)\) record;
- cumulative LCM moduli;
- refinement branching;
- selected phase-hit probe vectors;
- fail-closed detection of corrupted clock/probe payloads.

Status:

\[
\boxed{
\text{finite multi-}h\text{ commuting record bridge: VALIDATED}
}
\]

Universal all-\(h\), all-active-channel commuting theorem:

\[
\boxed{\text{OPEN}}.
\]

## 4. Matched phase-word control

The controller may only permute a frozen multiset of concrete operator occurrences.

Therefore a phase-selected word and its null control must satisfy:

\[
\boxed{
\operatorname{Multiset}(w_{\phi})
=
\operatorname{Multiset}(w_0).
}
\]

Unmatched controls fail closed.

Validated:

- exact circular phase-to-target ranking;
- duplicate operator occurrence preservation;
- append-only execution history;
- exhaustive matched-permutation controls under the declared factorial cap;
- explicit metric-direction preregistration boundary.

Phase utility itself remains an empirical hypothesis:

\[
\boxed{\text{H5 OPEN}}.
\]

## 5. Three distinct finite periods

The executable stack tracks separately:

\[
\boxed{
P_{\rm phase}
\to
P_{\rm word}
\to
P_{\rm behavior}.
}
\]

They can differ.

Validated examples include:

- one-operator clock: nontrivial phase period but word period \(1\);
- identity three-operator fixture: phase/word period \(30\), behavioral period \(1\);
- path-memory ADD/BRIDGE fixture: phase modulus \(6\), behavioral period \(2\);
- validated phase-braid fixture: all three periods equal \(30\).

This distinction is mandatory in later claims.

## 6. Behavioral quotient

Operator words are grouped only relative to a declared validation state domain.

Validated:

- syntactically distinct words may collapse to one behavioral class;
- noncommuting path-memory words may remain behaviorally distinct;
- behavioral phase addresses can be computed exactly over the finite common clock.

Finite-domain behavioral equivalence is not global operator equality.

## 7. Braid gate

Braid terminology is admitted only after all of the following pass on the same declared finite invariant domain:

1. adjacent Artin relations;
2. distant-generator commutation;
3. two-sided supplied inverses;
4. generator/inverse closure of the domain;
5. phase-word bindings refer only to validated generators.

Reference invariant domain:

all

\[
4!=24
\]

permutations of four distinct chromosome segments.

Adjacent transpositions

\[
\sigma_1,\sigma_2,\sigma_3
\]

pass exhaustively on this domain.

Negative controls isolate:

- Artin failure;
- inverse failure;
- invariant-domain closure failure;
- unvalidated phase binding.

Correct terminology:

\[
\boxed{
\text{validated braid representation on the declared finite invariant domain}.
}
\]

Not established:

- faithfulness;
- unrestricted global representation;
- physical braiding;
- biological braid mechanism.

## 8. Phase-origin equivariance

The modular controller is now explicitly equivariant under common target translation.

For every integer \(k\),

\[
L' = L.\operatorname{shift\_targets}(-k)
\]

satisfies

\[
\operatorname{hits}_{L'}(r)
=
\operatorname{hits}_{L}(r+k),
\]

and the reference phase-order policy produces the same operator-occurrence permutation after the same time translation.

The canonical 30-tick clock was checked exhaustively:

\[
\boxed{30/30\text{ ticks PASS}}.
\]

The shared ARPL corpus also verifies that \(h=12\) is the one-tick target translation of \(h=6\) on their common active channels.

This identifies phase origin as a gauge-like choice **inside the declared discrete controller representation only**.

## 9. Current no-go boundaries

The active no-go ledger forbids promotion from:

- graph encodability to dynamical isomorphism;
- numerical similarity to theorem;
- software phase code to physical carrier;
- structural toy model to biological evidence;
- unmatched controls to order claims;
- post-hoc metric direction to phase utility;
- syntactic word diversity to behavioral diversity;
- phase-clock size to behavioral complexity;
- finite relation checks without invariant-domain closure to representation language.

## 10. Current open research gates

### O1 — General ARPL bridge theorem

Upgrade the finite multi-h corpus to a generated property theorem or broader systematically generated corpus.

### O2 — Phase-order utility

Identify a preregistered domain metric and test the phase policy against exhaustive or matched stochastic order controls.

### O3 — Operator-layer commuting diagrams

Finite-domain operator commuting diagrams are now executable through the morphism gate.

Validated infrastructure:

- declared source/target finite domains;
- canonical state keys;
- domain closure;
- operator-signature agreement;
- exact commuting diagrams;
- injectivity/surjectivity;
- explicit two-sided inverse round trips.

Combined relation+operator preservation is now executable through the finite relational-system morphism gate.

The first concrete finite-domain operator isomorphism has also been validated for the reference Chromosome encoder:

[
24	ext{ states},
qquad
72/72	ext{ adjacent-swap commuting diagrams PASS}.
]

Current remaining gate:

[
oxed{
	ext{apply the same evidence ladder to genuinely different domain semantics}.
}
]

### O4 — Behavioral-layer commuting diagrams

Test whether corresponding operator words preserve the declared behavioral quotient under cross-domain maps.

### O5 — Global braid algebra

Move beyond finite invariant regression only if generator action, closure, relations, inverses, and representation properties are proved on a mathematically declared unrestricted domain.

## 11. Validation / infrastructure status

Local and independent reconstructed slices recorded in the repository are PASS for the modules they declare.

Observed GitHub Actions jobs on the current feature work repeatedly terminate before checkout/install/test and expose empty step arrays.

Therefore:

GITHUB_ACTIONS_EXECUTION = STARTUP_BLOCKED

and no GitHub CI PASS is claimed from those runs.

## 12. Source-of-truth files

Use these in this order:

1. docs/STATUS_V0_2.md — compact current state;
2. CLAIMS.md — claim ledger;
3. docs/NO_GO_LEDGER_V0_1.md — promotion/firewall rules;
4. docs/ISOMORPHISM_PROGRAM_V0_1.md — cross-domain evidence ladder;
5. docs/ARPL_BRIDGE_V0_2.md — arithmetic bridge;
6. docs/PHASE_ORDER_CONTROL_V0_2.md — matched control;
7. docs/BRAID_VALIDATION_V0_2.md — braid gate;
8. validation receipts — concrete finite checks.

## 13. Merge boundary

This branch remains a feature branch.

No merge to main is implied by this status file.


## 14. Fractal-orbital cymatics

A new finite mathematical layer is implemented in:

- `src/biontology/cymatics.py`;
- `tests/test_cymatics.py`;
- `docs/FRACTAL_ORBITAL_CYMATICS_V0_2.md`.

Current executable primitives include:

- joint phase/operator deterministic transition matrices on a declared invariant finite domain;
- a separable reference transition `T_orb ⊗ S_phase`;
- exact coupling residual `K = T_joint - T_sep`;
- exact coupled-transition fraction;
- PSD transport Laplacian `(I-T)^T(I-T)`;
- exact refinement pullback/projection with `P U = I`;
- refinement detail projector and scale Laplacian;
- normalized phase coherence;
- orbital-closure and commutator residuals on explicit linear representations;
- Hermitian response tensor with symmetric directional and antisymmetric orientation parts;
- operator-response tensor;
- refinement-strain tensor;
- a composite finite fractal-orbital cymatic operator built from non-negative PSD components.

Current isolated local validation:

[
oxed{14/14	ext{ PASS}}
]

This is not yet a branch-wide regression claim.

Terminology boundary:

[
oxed{
	ext{mathematical finite operator layer only}
}
]

No physical cymatics, Berry-curvature, physical braiding, biological mechanism, or new-law claim follows from this implementation.


### ARPL-30 spectral/refinement extension

The finite cymatics layer now includes an exact ARPL-30 spectral/refinement validation on the canonical (2	o6	o30) clock.

New exact results:

- cyclic phase Laplacian intertwines canonical pullback at (2	o6) and (6	o30);
- the nonconstant parity eigenmode lifts through (2	o6	o30) with eigenvalue (4) unchanged and zero refinement-detail penalty;
- identity-action ARPL control gives exactly (K=0);
- a declared synthetic noncommuting three-state carrier on the same ARPL clock gives
  [
  |K|_F^2=90,
  qquad
  f_{m coupled}=rac12;
  ]
- its coupling energy factorizes exactly as
  [
  K^TK=(3I_3-J_3)otimesPi_{m odd};
  ]
- therefore coupling-energy rank is (30), nullity is (60), and every nonzero coupling-energy eigenvalue equals (3);
- the 30-dimensional state-symmetric sector is protected and reduces exactly to the one-state ARPL phase/refinement baseline.

Current isolated local cymatics suite:

[
oxed{18/18	ext{ PASS}}
]

Validation receipt:

`docs/VALIDATION_CYMATICS_ARPL30_SPECTRUM_20260928.md`.

The exact refinement-stable cyclic mode is a theorem of the declared finite representation, but remains compatible with standard cyclic/Fourier refinement and is not promoted as independent physical novelty.


### S3 × Fourier × refinement block decomposition

The ARPL-30 synthetic carrier has now been reduced analytically from one (90	imes90) matrix to protected scalar modes plus repeated (2	imes2) blocks.

Exact state factor:

[
L_X=3I_3-J_3,
]

so the three-state permutation representation splits into:

- one trivial state direction, eigenvalue (0);
- one two-dimensional standard state sector, eigenvalue (3).

For Fourier characters (phi_k) on the 30-clock:

[
lambda_k=4sin^2(pi k/30),
]

and the odd-tick coupling projector obeys

[
Pi_{m odd}phi_k
=
rac12(phi_k-phi_{k+15}).
]

Hence the only off-diagonal phase-character coupling is

[
kleftrightarrow k+15.
]

The (6	o30) refinement label is preserved exactly because (k) is coarse-compatible iff (5mid k), and adding (15) preserves divisibility by (5).

The full 90-dimensional space therefore decomposes into:

[
30_{m trivial}+60_{m standard}
]

and simultaneously into

[
18_{m coarse-compatible}+72_{m refinement-detail}.
]

The standard sector consists of 15 symmetric (2	imes2) Fourier-pair blocks, each repeated twice by the two-dimensional standard state irrep.

Closed-form eigenvalues:

[
E_{k,pm}
=
3alpha+gamma d_k+2eta+rac{3eta}{2}
pm
sqrt{
4eta^2cos^2(pi k/15)+rac{9eta^2}{4}
}.
]

Direct (90	imes90) numerical spectrum versus the block formula agrees to approximately

[
8.9	imes10^{-15}.
]

Seven block-decomposition tests are now present: four direct full-matrix tests plus three analytic-helper tests. A local compatible reconstruction of the current cymatics suite gives

[
oxed{25/25	ext{ PASS}}.
]

Receipt:

`docs/VALIDATION_CYMATICS_S3_FOURIER_BLOCKS_20260928.md`.

The result remains a finite representation theorem. It is not promoted to a physical (S_3) carrier or a new law.
