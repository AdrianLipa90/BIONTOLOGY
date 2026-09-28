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

The finite mathematical cymatics layer is implemented in:

- \`src/biontology/cymatics.py\`;
- \`tests/test_cymatics.py\`;
- \`docs/FRACTAL_ORBITAL_CYMATICS_V0_2.md\`.

This layer is representation mathematics only. It is not a physical-cymatics, Berry-curvature, biological, Hamiltonian, or new-law claim.

### 14.1 Core operator

The finite joint coupling residual is

\[
K
=
T_{\rm joint}
-
T_{\rm orb}\otimes S_L.
\]

The composite PSD operator is

\[
\mathcal C
=
\alpha(\Delta_{\rm orb}\otimes I)
+
\beta(I\otimes\Delta_{\rm phase})
+
\gamma(I\otimes\Delta_{\rm scale})
+
\eta K^TK,
\]

with non-negative coefficients.

Canonical refinement provides

\[
PU=I,
\qquad
D=I-UP,
\qquad
D^2=D,
\qquad
DU=0.
\]

### 14.2 ARPL-30 exact finite closure

For the canonical refinement chain

\[
2\to6\to30,
\]

the phase Laplacian intertwines the canonical pullback:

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

The parity mode inherited from \(L=2\) retains eigenvalue \(4\) through \(L=6\) and \(L=30\) with zero refinement-detail penalty.

Identity-action control gives

\[
K=0.
\]

The declared synthetic noncommuting three-state carrier gives

\[
\|K\|_F^2=90,
\qquad
f_{\rm coupled}=\frac12,
\]

and

\[
K^TK
=
(3I_3-J_3)\otimes\Pi_{\rm odd}.
\]

Therefore the coupling-energy rank is \(30\), nullity \(60\), and every nonzero coupling-energy eigenvalue is \(3\).

### 14.3 \(S_3\) × Fourier × refinement decomposition

The state representation splits as

\[
\mathbb R^3
=
V_{\rm triv}\oplus V_{\rm std},
\]

with orbital factor

\[
L_X=3I_3-J_3.
\]

The 30-clock Fourier characters split into the invariant pairs

\[
\operatorname{span}\{\phi_k,\phi_{k+15}\},
\qquad
k=0,\ldots,14.
\]

The odd-site coupling obeys

\[
\Pi_{\rm odd}\phi_k
=
\frac12(\phi_k-\phi_{k+15}),
\]

so the only off-diagonal Fourier selection is

\[
k\longleftrightarrow k+15.
\]

The full \(90\times90\) problem reduces to:

- 30 protected scalar trivial-sector modes;
- 15 standard-sector \(2\times2\) blocks;
- every \(2\times2\) block repeated twice by the standard state-irrep multiplicity.

The closed-form block spectrum agrees with the direct \(90\times90\) numerical spectrum to approximately

\[
8.9\times10^{-15}.
\]

### 14.4 Refinement compatibility

For an even fine clock \(L\), canonical coarse divisor \(c\mid L\), and the odd-site projector,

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

More generally, a coefficient field with minimal period \(q\mid L\) preserves the canonical coarse/detail split iff

\[
q\mid c.
\]

### 14.5 Directed residual versus Gram energy

The layer distinguishes the phase-aligned directed residual blocks \(R_t\) from their Gram energies

\[
C_t=R_t^TR_t.
\]

On the declared closed validation domain,

\[
\boxed{
P_R=P_{\rm behavior}.
}
\]

Gram compression can shorten the period:

\[
\boxed{
P_E\mid P_R.
}
\]

The exact hierarchy is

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

The current \`coupling_period\` field denotes \(P_E\), because \(P_E\) controls the Fourier block-size bound of the PSD coupling-energy term.

For the synthetic ARPL-30 carrier,

\[
(P_{\rm phase},P_{\rm word},P_R,P_E)
=
(30,30,2,2).
\]

For distinct identity actions,

\[
(30,30,1,1).
\]

A separate orientation-loss control demonstrates strict Gram compression:

\[
P_R=2,
\qquad
P_E=1.
\]

Therefore equality of \(K^TK\) must not be promoted to equality of directed dynamics.

### 14.6 Fourier spectral compression

If

\[
q=P_E\mid L,
\]

the coupling-energy Fourier support lies at multiples of \(L/q\), and phase characters can mix only within cosets

\[
C_r
=
\left\{
r+m\frac Lq
\pmod L
:
m=0,\ldots,q-1
\right\}.
\]

Thus

\[
\boxed{
\text{phase-character block size}
\le
P_E.
}
\]

For the synthetic ARPL-30 carrier \(P_E=2\), recovering the 15 pairs \((k,k+15)\). For identity actions \(P_E=1\), all Fourier blocks are singletons.

Canonical receipt:

\`docs/VALIDATION_COUPLING_PERIOD_FOURIER_SELECTION_20260928.md\`.

### 14.7 Phase-origin conjugacy

For a common target translation \(L_s=L.\operatorname{shift\_targets}(-s)\), let \(G_s\) translate the phase coordinate. Then

\[
T_{\rm joint}^{(s)}
=
G_sT_{\rm joint}G_s^T,
\]

\[
K^{(s)}
=
G_sKG_s^T,
\]

and

\[
\boxed{
\mathcal C^{(s)}
=
G_s\mathcal C G_s^T.
}
\]

Therefore the full finite spectrum, multiplicities, characteristic polynomial, \(P_R\), \(P_E\), and Fourier-coset structure are invariant under common phase-origin translation.

The branch test covers shifts

\[
s\in\{1,2,7,13\}.
\]

Receipt:

\`docs/VALIDATION_CYMATICS_PHASE_ORIGIN_CONJUGACY_20260928.md\`.

### 14.8 Characteristic factorization and gap

The characteristic polynomial factorizes exactly as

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
(z-E_k^{\rm triv})^2,
\]

and

\[
\chi_{\rm std}(z)
=
q_0(z)^2
\prod_{k=1}^{7}
q_k(z)^4,
\qquad
q_k(z)=\det(zI_2-B_k).
\]

For unit coefficients,

\[
\boxed{
\dim\ker\mathcal C=1
}
\]

and

\[
\boxed{
\operatorname{gap}(\mathcal C)=1
}
\]

with gap multiplicity \(2\). The standard sector begins at \(4\).

The eigenvalue \(4\) has total multiplicity \(3\): one trivial parity mode and two standard-state modes.

Receipt:

\`docs/VALIDATION_CYMATICS_CHARACTERISTIC_FACTORIZATION_20260928.md\`.

### 14.9 Current validation state

Historical compatible local cymatics slices recorded during this branch include:

\[
14/14,\qquad
18/18,\qquad
22/22,\qquad
26/26
\]

PASS at their respective snapshots.

The current branch test file now contains

\[
\boxed{55\text{ cymatics tests}}.
\]

The newer tests include period hierarchy, generic periodic masks, directed-residual/Gram separation, phase-origin conjugacy, and spectral-gap/multiplicity contracts.

Because the current execution container still cannot obtain an exact full GitHub checkout through repository network transport, the current state is:

\[
\boxed{
\text{THEOREM / ALGEBRAIC DERIVATIONS = PASS}
}
\]

\[
\boxed{
\text{CURRENT CYMATICS STATIC CONTRACT = PASS}
}
\]

\[
\boxed{
\text{EXACT CURRENT-BLOB 55/55 PYTEST = OPEN}_{\rm INFRA}
}
\]

\[
\boxed{
\text{FULL BIONTOLOGY BRANCH REGRESSION = OPEN}_{\rm INFRA}.
}
\]

GitHub Actions are not used or claimed.

### 14.10 Periodic selector refinement activation

For a nested refinement tower

\[
L_1\mid L_2\mid\cdots\mid L_n
\]

and a periodic coefficient field with minimal period \(q\mid L_n\), define

\[
\boxed{
L_*(q)=\min\{L_j:q\mid L_j\}.
}
\]

This is the earliest declared refinement level whose canonical coarse/detail projector commutes with that periodic field.

The selector preserves every nested refinement-origin class iff

\[
\boxed{
q\mid L_1.
}
\]

For several selector periods \(q_i\), their joint harmonic period is

\[
Q=\operatorname{lcm}(q_i),
\]

and the joint activation level is \(L_*(Q)\).

For the canonical tower \(2\to6\to30\):

- periods \(1,2\) activate at \(2\);
- periods \(3,6\) activate at \(6\);
- periods \(5,10,15,30\) activate at \(30\).

The branch tests verify the rule through explicit Fourier-coset/origin enumeration on the towers \((2,6,30)\), \((3,6,12)\), and \((4,12,24)\).

Receipt:

`docs/VALIDATION_PERIODIC_SELECTOR_REFINEMENT_ACTIVATION_20260928.md`.

“Activation” here is representation compatibility only, not a physical onset scale.

### 14.11 Merge boundary

The feature branch remains ahead of \`main\` and is not merge-ready until the exact current test blob and the complete BIONTOLOGY regression suite execute successfully.

No merge to \`main\` is implied.


### 14.12 Exact harmonic support and sector direct sum

The coupling layer now computes exact rational Fourier support through cyclotomic divisibility, without floating zero thresholds.

For a matrix-valued field with true minimal period (q),

[
oxed{
langle Sangle
=
mathbb Z/qmathbb Z
}
]

for its exact nonzero support (S). Thus missing individual harmonics can reduce edge density but do not reduce the global Fourier-component size below the true minimal period.

Further compression is state-sector dependent.

For a complete family of exact invariant orthogonal state projectors ({P_a}),

[
oxed{
S_{m global}
=
igcup_a S_a,
}
]

and

[
oxed{
q_{m global}
=
operatorname{lcm}_a(q_a).
}
]

For the declared ARPL-30 synthetic carrier:

[
q_{m triv}=1,
qquad
q_{m std}=2,
qquad
q_{m global}=2,
]

with

[
S_{m triv}=arnothing,
qquad
S_{m std}=S_{m global}={0,15}.
]

This identifies the exact source of the protected singleton trivial-sector blocks and the surviving standard-sector (kleftrightarrow k+15) coupling.

Receipt:

`docs/VALIDATION_EXACT_HARMONIC_SUPPORT_20260928.md`.

### 14.13 Gram harmonic transfer

The directed residual and its Gram energy now have separate exact dual-support diagnostics.

With

[
C_t=R_t^TR_t,
]

the exact support satisfies

[
oxed{
S_E
subseteq
S_R+S_R
pmod L.
}
]

Gram formation may both erase directed harmonics and generate quadratic harmonics.

Validated controls include:

[
S_R={0,3},
qquad
S_E={0}
]

for directed-harmonic loss, and

[
S_R={1,3},
qquad
S_E={0,2}
]

for quadratic harmonic generation.

The matched ARPL-30 control retains

[
S_R=S_E={0,15}.
]

Receipt:

`docs/VALIDATION_GRAM_HARMONIC_TRANSFER_20260928.md`.

The current cymatics test file contains

[
oxed{51	ext{ cymatics tests}}.
]

The exact full-checkout regression remains infrastructure-open; GitHub Actions are not used.


### 14.14 Lagged directed-orientation tensor

To retain directed information that may be lost in the instantaneous Gram field, the cymatics layer now defines, for non-zero cyclic lag (ell),

[
X_t^{(ell)}
=
R_t^TR_{t+ell},
]

with exact decomposition

[
S_t^{(ell)}
=
rac12
left(
X_t^{(ell)}
+
(X_t^{(ell)})^T
ight),
]

[
oxed{
Omega_t^{(ell)}
=
rac12
left(
X_t^{(ell)}
-
(X_t^{(ell)})^T
ight).
}
]

The symmetric part satisfies

[
(S_t^{(ell)})^T=S_t^{(ell)},
]

while the orientation tensor satisfies

[
(Omega_t^{(ell)})^T=-Omega_t^{(ell)}.
]

For the finite three-state orientation-loss control:

[
P_R=2,
qquad
P_E=1,
]

but at lag (1),

[
P_X=2,
qquad
P_S=1,
qquad
P_{Omega}=2.
]

Moreover,

[
|Omega_t^{(1)}|_F^2
=
rac{27}{2}
]

for every tick, and the exact orientation harmonic support is

[
oxed{
S_{Omega}={3}
}
]

on the six-clock, exactly matching the directed harmonic erased by the Gram map in this control.

Identity-action control gives zero orientation tensor.

Under common phase-origin translation the complete lagged profile rotates cyclically, while all three periods and the mean orientation Frobenius scalar remain invariant.

Receipt:

`docs/VALIDATION_LAGGED_ORIENTATION_TENSOR_20260928.md`.

The current cymatics test file contains

[
oxed{55	ext{ cymatics tests}}.
]

The orientation tensor is a finite antisymmetric representation tensor only; it is not promoted to Berry curvature, vorticity, angular momentum, or physical transport without an independent binding.


### 14.15 Complete residual relational Gram

The directed residual sequence now has one complete matrix-valued cross-time Gram object:

\[
\boxed{
\mathcal G_R=W^TW,
\qquad
W=[R_0\ R_1\ \cdots\ R_{L-1}].
}
\]

Its \((t,s)\) state block is exactly

\[
(\mathcal G_R)_{ts}=R_t^TR_s.
\]

Therefore the previously separate instantaneous energy, lagged symmetric response and lagged orientation tensor are projections of one object:

\[
C_t=(\mathcal G_R)_{tt},
\]

\[
S_t^{(\ell)}
=
\frac12
\left(
(\mathcal G_R)_{t,t+\ell}
+
(\mathcal G_R)_{t+\ell,t}
\right),
\]

\[
\Omega_t^{(\ell)}
=
\frac12
\left(
(\mathcal G_R)_{t,t+\ell}
-
(\mathcal G_R)_{t+\ell,t}
\right).
\]

The complete relational Gram is invariant under one common left orthogonal frame and determines the labelled residual family modulo that frame.

Receipt:

\`docs/VALIDATION_RESIDUAL_RELATIONAL_GRAM_20260928.md\`.

### 14.16 Residual phase kernel and exact Wiener–Khinchin scalar

Taking block traces gives the scalar phase kernel

\[
\boxed{
\kappa_{ts}
=
\operatorname{Tr}(R_t^TR_s)
=
\langle R_t,R_s\rangle_F.
}
\]

Its cyclic lag autocorrelation is

\[
a_\ell
=
\frac1L
\sum_t
\kappa_{t,t+\ell}.
\]

The exact finite Wiener–Khinchin relation is

\[
\boxed{
\widehat a_k
=
\frac1L
\|\widehat R_k\|_F^2.
}
\]

Hence

\[
\boxed{
S_a=S_R,
\qquad
P_a=P_R.
}
\]

A homometric six-clock control proves that \(a_\ell\) is not a complete orbit invariant: two non-dihedrally-equivalent residual sequences have the same lag autocorrelation, period and harmonic support while their full phase kernels and distance geometries differ.

### 14.17 Reference-free residual geometry

Pairwise residual distance is independent of the fixed reference word:

\[
\boxed{
D^2_{ts}
=
\|R_t-R_s\|_F^2
=
\|A_t-A_s\|_F^2.
}
\]

Zero-distance classes are exactly the finite structural behavior classes.

Double-centering yields

\[
\boxed{
B
=
-\frac12HD^2H,
\qquad
H=I-\frac1L\mathbf1\mathbf1^T,
}
\]

the exact Gram matrix of the centered vectorized residual orbit.

For the declared two-class orientation control:

\[
\operatorname{rank}\mathcal G_R=2,
\qquad
\operatorname{rank}B=1.
\]

Thus the reference-free affine behavior geometry is strictly lower-dimensional than the raw residual span.

Centering removes exactly the \(k=0\) residual harmonic:

\[
\boxed{
S_{\widetilde R}
=
S_R\setminus\{0\}.
}
\]

The reference-free lag-distance scalar

\[
d_\ell^2
=
\frac1L\sum_t
\|R_t-R_{t+\ell}\|_F^2
\]

satisfies

\[
\boxed{
d_\ell^2=2(a_0-a_\ell),
\qquad
P_d=P_R.
}
\]

For nonconstant behavior,

\[
\boxed{
S_{d^2}
=
\{0\}
\cup
\left(S_R\setminus\{0\}\right).
}
\]

Receipt:

\`docs/VALIDATION_REFERENCE_FREE_RESIDUAL_GEOMETRY_20260928.md\`.

### 14.18 Residual information hierarchy

The current deterministic information flow is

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
d_\ell^2.
\end{cases}
\]

The executable \`ResidualInformationHierarchyReport\` rebuilds these projections from one residual profile and fails closed unless all cross-relations, period equalities and rank bounds agree.

Receipt:

\`docs/VALIDATION_RESIDUAL_INFORMATION_HIERARCHY_20260928.md\`.

### 14.19 Superseding current validation snapshot

Earlier cymatics test counts in this file are historical snapshots from the same feature branch.

The current \`tests/test_cymatics.py\` contains

\[
\boxed{
78\text{ tests}.
}
\]

Current status:

\[
\boxed{
\text{THEOREM / EXACT ALGEBRAIC DERIVATIONS = PASS}
}
\]

\[
\boxed{
\text{CURRENT CYMATICS STATIC CONTRACT = PASS}
}
\]

\[
\boxed{
\text{EXACT CURRENT-BLOB 78/78 PYTEST = OPEN}_{\rm INFRA}
}
\]

\[
\boxed{
\text{FULL BIONTOLOGY BRANCH REGRESSION = OPEN}_{\rm INFRA}.
}
\]

The feature branch remains unmerged. GitHub Actions are not used or claimed.


### 14.20 Reference-free behavior quotient

The exact residual distance geometry now reconstructs the finite behavior quotient without a fixed reference word and without operator-word labels.

For

\[
D^2_{ts}
=
\|R_t-R_s\|_F^2,
\]

the equivalence relation

\[
D^2_{ts}=0
\]

is exactly the finite structural behavior equivalence on the declared validation domain.

Using the cyclic phase order,

\[
c_t\longrightarrow c_{t+1},
\]

the implementation reconstructs:

- class counts and masses;
- class-transition counts and masses;
- tick-class assignments;
- behavioral period.

The result agrees with the existing \`BehaviorQuotientGraph\` up to class relabelling.

It is invariant under replacement of the fixed reference word.

A homometric six-clock control shows that identical lag autocorrelation does not imply identical distance-derived behavior quotient.

Receipt:

\`docs/VALIDATION_REFERENCE_FREE_BEHAVIOR_QUOTIENT_20260928.md\`.

### 14.21 Current superseding validation snapshot

All earlier cymatics test counts in this status file are retained as historical branch snapshots.

The current \`tests/test_cymatics.py\` contains

\[
\boxed{
81\text{ tests}.
}
\]

Current status remains:

\[
\boxed{
\text{THEOREM / EXACT ALGEBRAIC DERIVATIONS = PASS}
}
\]

\[
\boxed{
\text{CURRENT CYMATICS STATIC CONTRACT = PASS}
}
\]

\[
\boxed{
\text{EXACT CURRENT-BLOB 81/81 PYTEST = OPEN}_{\rm INFRA}
}
\]

\[
\boxed{
\text{FULL BIONTOLOGY BRANCH REGRESSION = OPEN}_{\rm INFRA}.
}
\]

The branch remains unmerged. GitHub Actions are not used or claimed.
