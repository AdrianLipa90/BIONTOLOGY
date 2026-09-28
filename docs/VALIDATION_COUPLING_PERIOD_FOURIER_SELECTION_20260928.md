# Validation — Coupling Period, Fourier Block Bound, and Refinement Compatibility

Date: 2026-09-28  
Repository: \`AdrianLipa90/BIONTOLOGY\`  
Branch: \`feat/relational-phase-core-v0.2\`

## Status

\[
\boxed{
\text{FINITE PERIOD / FOURIER SELECTION THEOREM IMPLEMENTED}
}
\]

This receipt generalizes the ARPL-30 parity fixture. The theorem concerns a finite phase-controlled operator system on a declared invariant state domain. It is representation mathematics, not a physical-law claim.

## 1. Four distinct periods

For one finite common clock \(L\), define

\[
P_{\rm phase}=L,
\]

the minimal selected-word period

\[
P_{\rm word},
\]

the minimal structural-behavior period on the declared validation domain

\[
P_{\rm behavior},
\]

and the minimal period of the phase-indexed state blocks of coupling energy

\[
P_{\rm coupling}.
\]

The coupling energy is

\[
K^TK,
\qquad
K=T_{\rm joint}-T_{\rm sep}.
\]

Because \(T_{\rm joint}\) and \(T_{\rm sep}\) advance the same phase tick, \(K^TK\) is block-diagonal in phase before Fourier transformation:

\[
\boxed{
K^TK
=
\bigoplus_{t\in\mathbb Z/L\mathbb Z}
C_t.
}
\]

The implementation extracts the exact block sequence

\[
(C_0,\ldots,C_{L-1})
\]

and its minimal cyclic period.

## 2. Period-divisibility theorem

The selected word at phase tick \(t\) determines its structural transition on the declared validation domain.

Behavior is therefore a deterministic quotient of word syntax. Coupling energy relative to a fixed reference transition is a deterministic function of that structural transition.

Consequently,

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

This is implemented by \`PhaseOperatorPeriodHierarchy\`, which fails closed when supplied periods violate the divisibility chain.

The important spectral quantity is \(P_{\rm coupling}\), not necessarily the full phase or selected-word period.

## 3. Fourier-coset theorem

Let

\[
q=P_{\rm coupling},
\qquad
q\mid L.
\]

A \(q\)-periodic coefficient sequence on \(\mathbb Z/L\mathbb Z\) has discrete Fourier support only at

\[
H_q
=
\left\{
0,
\frac Lq,
2\frac Lq,
\ldots,
(q-1)\frac Lq
\right\}.
\]

Therefore multiplication by the coupling-energy field can mix a phase character \(\phi_k\) only with

\[
\phi_{k+h},
\qquad
h\in H_q.
\]

The phase-character space splits into

\[
\frac Lq
\]

invariant cosets

\[
\boxed{
C_r
=
\left\{
r+m\frac Lq
\pmod L
:
m=0,\ldots,q-1
\right\}.
}
\]

Hence

\[
\boxed{
\text{phase-character block size}
\le
P_{\rm coupling}.
}
\]

This is an upper bound: individual blocks may split further if some harmonics vanish or additional state symmetries are present.

For several periodic coefficient fields with periods \(q_1,\ldots,q_m\), their joint Fourier block bound is controlled by

\[
\boxed{
q_{\rm joint}
=
\operatorname{lcm}(q_1,\ldots,q_m).
}
\]

## 4. Refinement-compatibility theorem

Let

\[
c\mid L
\]

be a coarse clock and let

\[
E_c=UP
\]

be the canonical projector onto functions pulled back from \(\mathbb Z/c\mathbb Z\).

Let \(M_t\) be a matrix-valued coefficient field on the fine clock with minimal period \(q\). Then

\[
[M,E_c]=0
\]

iff

\[
M_{t+c}=M_t
\quad
\text{for all }t.
\]

By minimality of \(q\), this is equivalent to

\[
\boxed{
q\mid c.
}
\]

Therefore coupling energy preserves the declared coarse/detail split exactly iff

\[
\boxed{
P_{\rm coupling}
\mid
L_{\rm coarse}.
}
\]

The earlier parity theorem is the special case

\[
q=2.
\]

## 5. ARPL-30 controls

For the canonical ARPL clock

\[
L=30
\]

with channel periods \(2,3,5\),

\[
P_{\rm word}=30.
\]

### Identity-action negative control

With three distinct identity operator occurrences,

\[
(P_{\rm phase},P_{\rm word},P_{\rm behavior},P_{\rm coupling})
=
(30,30,1,1).
\]

Thus

\[
\boxed{
30\to30\to1\to1.
}
\]

The coupling Fourier decomposition consists of 30 singleton phase-character blocks.

### Noncommuting three-state control

For

\[
A=(01),
\qquad
B=(12),
\qquad
I,
\]

on the declared three-state invariant domain,

\[
(P_{\rm phase},P_{\rm word},P_{\rm behavior},P_{\rm coupling})
=
(30,30,2,2).
\]

Thus

\[
\boxed{
30\to30\to2\to2.
}
\]

Although the selected-word sequence uses the full 30-clock, the coupling-energy spectrum needs only the 15 character pairs

\[
\boxed{
\{k,k+15\}.
}
\]

This recovers the earlier \(2\times2\) Fourier blocks from period compression rather than treating them as a special numerical coincidence.

## 6. Executable implementation

The implementation exposes:

- \`CouplingEnergyPhaseProfile\`;
- \`coupling_energy_phase_profile\`;
- \`PhaseOperatorPeriodHierarchy\`;
- \`build_phase_operator_period_hierarchy\`;
- \`periodic_fourier_cosets\`;
- \`combined_periodic_fourier_cosets\`;
- \`periodic_mask_refinement_is_compatible\`.

Current tests cover:

- exact extraction of \(P_{\rm coupling}\) from \(K^TK\);
- identity fixture: \(P_{\rm coupling}=1\);
- synthetic noncommuting fixture: \(P_{\rm coupling}=2\);
- exact divisibility hierarchy;
- fail-closed rejection of invalid period hierarchies;
- Fourier-coset partitions for multiple clock sizes and divisor periods;
- combined-period LCM construction;
- generic periodic-mask/refinement commutators;
- the parity/refinement special case.

Independent arithmetic sweeps additionally checked the Fourier-coset partition for every divisor period on clocks through \(L=80\), and the minimal-period refinement criterion across 1466 divisor triples through \(L=60\), with no counterexample in that finite sweep.

## 7. Current test-file state

At the time of this cleanup, \`tests/test_cymatics.py\` contains more tests than the earlier 32-test snapshot because phase-origin conjugacy work has also landed.

The exact current test count must therefore be read from the branch rather than frozen into this receipt.

The execution status remains deliberately split:

\[
\boxed{
\text{THEOREM / ALGEBRAIC DERIVATION = PASS}
}
\]

\[
\boxed{
\text{CURRENT BRANCH STATIC CONTRACT = PASS}
}
\]

\[
\boxed{
\text{FULL EXACT-CHECKOUT PYTEST = OPEN}_{\rm INFRA}
}
\]

No GitHub Actions PASS is claimed.

## 8. Architectural consequence

The previous period picture

\[
P_{\rm phase}
\to
P_{\rm word}
\to
P_{\rm behavior}
\]

is sharpened to the exact divisibility hierarchy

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

For spectral work, \(P_{\rm coupling}\) is the relevant upper bound on phase-character block size.

A large phase clock therefore does not imply a large spectral diagonalization block.

## 9. Boundary

This theorem establishes finite representation structure only.

It does not establish:

- a physical coupling field;
- a universal PhaseNav physical carrier;
- quantum dynamics;
- physical cymatics;
- a new interaction;
- novelty beyond finite harmonic analysis without an additional non-reducible prediction.

Its value is algorithmic and structural: it provides an exact compression rule for finite phase-controlled operator systems.


## 10. Directed residual before Gram compression

The spectral coupling energy

[
C_t=R_t^TR_t
]

is intentionally not treated as a complete description of directed dynamics.

The implementation now also extracts the phase-aligned residual blocks

[
oxed{
R_t=A_t-A_{m ref}
}
]

before Gram compression, through `CouplingResidualPhaseProfile`.

On the same declared closed validation domain, the structural behavior at phase tick (t) is exactly the transition map (A_t). Since subtraction by the fixed reference matrix is injective,

[
R_t=R_s
iff
A_t=A_s.
]

Therefore

[
oxed{
P_R=P_{m behavior}.
}
]

The energy map is not injective:

[
Rmapsto R^TR.
]

Hence only

[
oxed{
P_Emid P_R
}
]

is guaranteed.

The refined hierarchy is therefore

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

The existing `coupling_period` field is the energy period (P_E), because this is the period that controls the Fourier block structure of the PSD coupling term used by the composite cymatic operator.

### Orientation-loss control

A separate finite algebraic control uses the two inverse 3-cycles generated by the noncommuting transpositions (A=(01)) and (B=(12)), relative to the identity reference.

The two directed residual blocks are distinct:

[
R_0
e R_1,
]

so

[
P_R=2.
]

However their Gram energies are identical:

[
R_0^TR_0
=
R_1^TR_1
=
3I_3-J_3.
]

Thus

[
oxed{
P_E=1<P_R=2.
}
]

This is a concrete counterexample to any rule that would infer equality of directed phase/operator dynamics from equality of coupling energies.

The control is algebraic only. Because its identity reference is not the matched frozen operator multiset, it is not used as evidence for phase-order utility.

## 11. Updated validation state

Current `tests/test_cymatics.py` contains

[
oxed{34	ext{ tests}}.
]

The new tests cover:

- extraction of directed residual blocks;
- (P_R=2), (P_E=1) Gram-collapse control;
- (P_R=P_{m behavior}=2) on the matched ARPL-30 synthetic carrier;
- hierarchy aliases for directed residual and energy periods.

Exact full-checkout pytest remains infrastructure-open for the reasons already stated above.


## 12. Phase-origin conjugacy

For a common target translation

[
L_s=L.\operatorname{shift\_targets}(-s),
]

define the phase-coordinate permutation

[
G_s(x,t)=(x,t+s).
]

The shifted controller satisfies

[
oxed{
T_{\rm joint}^{(s)}
=
G_sT_{\rm joint}G_s^T.
}
]

Because the frozen separable reference commutes with phase translation,

[
oxed{
K^{(s)}
=
G_sKG_s^T,
}
]

and therefore

[
oxed{
(K^{(s)})^TK^{(s)}
=
G_sK^TKG_s^T.
}
]

The cyclic phase Laplacian and canonical refinement projectors also commute with phase translation. Hence the full finite cymatic operator obeys

[
oxed{
\mathcal C^{(s)}
=
G_s\mathcal C G_s^T.
}
]

Consequently the following are phase-origin invariants of the declared finite representation:

- directed residual period (P_R);
- coupling-energy period (P_E);
- the complete period hierarchy;
- rank, nullity, trace, Frobenius norm and eigenvalue multiplicities of coupling energy;
- the full spectrum and characteristic polynomial of (\mathcal C);
- the Fourier-coset block structure.

The test suite checks exact matrix equality for shifts (s=1,2,7,13) on the canonical ARPL-30 synthetic carrier and verifies that the residual/energy phase-block sequences are related by the corresponding cyclic rotation.

This is a coordinate-equivariance statement inside the finite modular representation. It is not promoted to a physical gauge field or a physical time-translation law.
