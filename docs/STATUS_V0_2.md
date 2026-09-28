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

Implemented in:

- \`src/biontology/cymatics.py\`;
- \`tests/test_cymatics.py\`;
- \`docs/FRACTAL_ORBITAL_CYMATICS_V0_2.md\`.

Core executable objects include:

- \(T_{\rm joint}\);
- \(T_{\rm sep}=T_{\rm orb}\otimes S_L\);
- \(K_{\rm op-phase}=T_{\rm joint}-T_{\rm sep}\);
- exact coupled-transition fraction;
- PSD transport Laplacian \((I-T)^T(I-T)\);
- exact refinement maps with \(PU=I\);
- detail projector \(D=I-UP\);
- phase coherence and residual scalars;
- Hermitian response tensor \(Q=C+i\Omega\);
- operator-response and refinement-strain tensors;
- composite PSD cymatic operator;
- Fourier/refinement block-decomposition helpers.

Terminology remains mathematical/representation-level only. No physical cymatics, Berry curvature, physical braiding, biological mechanism, or new-law claim follows automatically.

### ARPL-30 spectral/refinement closure

On the canonical \(2\to6\to30\) clock:

\[
\Delta_6U_{2\to6}
=
U_{2\to6}\Delta_2,
\]

\[
\Delta_{30}U_{6\to30}
=
U_{6\to30}\Delta_6.
\]

The nonconstant parity mode lifts through the entire tower with eigenvalue \(4\) unchanged and zero refinement-detail penalty.

Identity-action control gives

\[
K_{\rm op-phase}=0.
\]

A declared synthetic three-state noncommuting carrier on the same ARPL clock gives

\[
\|K\|_F^2=90,
\qquad
f_{\rm coupled}=\frac12,
\]

with exact factorization

\[
K^TK
=
(3I_3-J_3)\otimes\Pi_{\rm odd}.
\]

Therefore coupling-energy rank is \(30\), nullity is \(60\), and every nonzero coupling-energy eigenvalue equals \(3\).

The 30-dimensional state-symmetric sector is protected.

Recorded compatible cymatics reconstruction at this stage:

\[
\boxed{18/18\text{ PASS}}.
\]

Receipt:

\`docs/VALIDATION_CYMATICS_ARPL30_SPECTRUM_20260928.md\`.

### \(S_3\) × Fourier × refinement block decomposition

The 90-dimensional synthetic carrier decomposes exactly as

\[
\mathbb R^3
=
V_{\rm triv}\oplus V_{\rm std},
\]

with

\[
L_X
=
3I_3-J_3,
\]

and

\[
\mathbb C^{30}
=
\bigoplus_{k=0}^{14}
\operatorname{span}\{\phi_k,\phi_{k+15}\}.
\]

The odd-tick coupling projector obeys

\[
\Pi_{\rm odd}\phi_k
=
\frac12
\left(
\phi_k-\phi_{k+15}
\right),
\]

so the only off-diagonal Fourier selection rule is

\[
k\longleftrightarrow k+15.
\]

The \(6\to30\) refinement label is preserved exactly. The 15 Fourier pairs split by nested refinement origin as

\[
15
=
1_{L=2}
+
2_{L=6\setminus L=2}
+
12_{L=30\setminus L=6}.
\]

On the trivial state sector,

\[
E_k^{\rm triv}
=
\beta\lambda_k+\gamma d_k.
\]

On the standard state sector, each Fourier pair carries a \(2\times2\) block repeated twice, with eigenvalues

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

The closed-form block spectrum and the direct \(90\times90\) eigensolve agree to approximately

\[
8.9\times10^{-15}.
\]

The branch currently contains 25 cymatics tests. The last recorded compatible complete cymatics reconstruction before the newest helper additions was

\[
\boxed{22/22\text{ PASS}}.
\]

The newly added helper algebra has been independently checked, but an exact current-blob \(26/26\) run is not claimed because repository checkout/download remains infrastructure-blocked in the current container.

Receipt:

\`docs/VALIDATION_CYMATICS_S3_FOURIER_BLOCKS_20260928.md\`.

### Current cymatics merge boundary

The mathematical decomposition is closed for the declared finite synthetic fixture.

Still open before branch merge-readiness is claimed:

1. exact execution of the current 25-test cymatics blob;
2. full BIONTOLOGY branch-wide local regression;
3. confirmation that ARPL, braid, morphism, chromosome, word-graph, and phase-origin suites remain green.

No merge to \`main\` is implied.

### Parity / refinement compatibility gate

For an even fine clock \(L\) and a canonical coarse divisor \(c\mid L\),

\[
[D,\Pi_{\rm odd}]=0
\iff
2\mid c.
\]

For odd \(c\),

\[
\|[D,\Pi_{\rm odd}]\|_F^2
=
\frac c2.
\]

The theorem was verified with exact finite matrices and rational arithmetic across every divisor of

\[
L\in\{6,10,12,18,30\}.
\]

The ARPL tower

\[
2\to6\to30
\]

satisfies the compatibility condition at both refinement boundaries.

Receipt:

\`docs/VALIDATION_CYMATICS_PARITY_REFINEMENT_GATE_20260928.md\`.

A compatible local cymatics reconstruction including this gate recorded

\[
\boxed{26/26\text{ PASS}}.
\]

The full BIONTOLOGY branch-wide regression remains open as a separate infrastructure gate.


### Coupling-period spectral compression

The finite phase/control stack now tracks a fourth period:

[
oxed{
P_{m coupling}
}
]

defined as the minimal period of the exact state-space phase blocks of (K^TK).

On one declared finite validation domain with a fixed reference word:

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

This matters spectrally because a coupling-energy field with period

[
q=P_{m coupling}
]

can mix Fourier characters only inside cosets generated by shifts of (L/q). Therefore

[
oxed{
	ext{phase-character block size}
le
P_{m coupling}.
}
]

For the canonical ARPL-30 controls:

[
(30,30,1,1)
]

for three distinct identity actions, and

[
(30,30,2,2)
]

for the declared noncommuting three-state carrier.

Thus the full selected-word period can remain (30) while the coupling spectrum reduces to singleton or two-character Fourier blocks.

The generic refinement criterion is now:

[
oxed{
P_{m coupling}mid L_{m coarse}
iff
	ext{coupling energy preserves the canonical coarse/detail split}.
}
]

The earlier ARPL-30 parity rule is the specialization

[
P_{m coupling}=2.
]

Current `tests/test_cymatics.py` contains

[
oxed{32	ext{ tests}}.
]

Current theorem receipt:

`docs/VALIDATION_COUPLING_PERIOD_FOURIER_SELECTION_20260928.md`.

Exact full-branch pytest remains infrastructure-open because the current execution container cannot establish GitHub network transport. GitHub Actions are not used.


### Directed residual versus coupling energy

The coupling layer now distinguishes the phase-aligned directed residual

[
R_t=A_t-A_{m ref}
]

from its PSD Gram energy

[
C_t=R_t^TR_t.
]

On the declared closed validation domain:

[
oxed{
P_R=P_{m behavior}.
}
]

Because the Gram map is many-to-one,

[
oxed{
P_Emid P_R
}
]

with strict compression possible.

The refined hierarchy is

[
oxed{
P_E
mid
P_R
=
P_{m behavior}
mid
P_{m word}
mid
P_{m phase}.
}
]

The current `coupling_period` field denotes (P_E), because (P_E) controls the Fourier block size of the PSD coupling-energy term.

A finite orientation-loss control gives

[
P_R=2,
qquad
P_E=1,
]

while retaining distinct directed residual blocks. Therefore equal (K^TK) does not imply equal directed phase/operator dynamics.

Current cymatics test-file size:

\[
\boxed{36\text{ tests}}
\]

The phase-origin conjugacy layer is also executable:

\[
T_{\rm joint}^{(s)}=G_sT_{\rm joint}G_s^T,
\qquad
\mathcal C^{(s)}=G_s\mathcal CG_s^T.
\]

For the ARPL-30 synthetic carrier, shifts \(s\in\{1,2,7,13\}\) are checked entry-by-entry. Directed-residual and coupling-energy phase profiles rotate cyclically by the same shift, while \(P_R\), \(P_E\), and the full period hierarchy remain invariant.

Receipt:

`docs/VALIDATION_COUPLING_PERIOD_FOURIER_SELECTION_20260928.md`.
