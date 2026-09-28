# Validation — ARPL-30 Cymatic Spectrum and Refinement

Date: 2026-09-28  
Repository: `AdrianLipa90/BIONTOLOGY`  
Branch: `feat/relational-phase-core-v0.2`

## Scope

This receipt validates the first finite spectral/refinement experiment built on the canonical three-channel ARPL clock

[
(e_5,e_7,e_{11})=(2,3,5),
qquad
(ho_5,ho_7,ho_{11})=(1,1,2),
]

with exact weights

[
(w_5,w_7,w_{11})
=
left(
2,rac43,rac87
ight),
]

and common clock

[
L=operatorname{lcm}(2,3,5)=30.
]

The experiment separates a domain-neutral ARPL phase/refinement baseline from a deliberately synthetic noncommuting finite carrier. The latter is a structural control only and is not an ARPL physical/domain interpretation.

## 1. Exact refinement intertwining

Let (S_L) be the one-step cyclic shift and

[
Delta_L=(I-S_L)^T(I-S_L).
]

For the canonical pullback

[
U_{c	o f}:
mathbb R^{L_c}
	o
mathbb R^{L_f},
qquad
(Upsi)(t)=psi(tmod L_c),
]

the implementation verifies exactly

[
oxed{
Delta_6 U_{2	o6}
=
U_{2	o6}Delta_2
}
]

and

[
oxed{
Delta_{30} U_{6	o30}
=
U_{6	o30}Delta_6.
}
]

The numerical residual in both cases is exactly zero in the finite matrix representation.

This is expected from the fact that cyclic forward and backward shifts commute with the canonical residue pullback.

## 2. Exact refinement-stable parity mode

At (L=2), take

[
psi_2=(1,-1).
]

Then

[
Delta_2psi_2=4psi_2.
]

Under canonical pullback,

[
psi_6
=
U_{2	o6}psi_2
=
(1,-1,1,-1,1,-1),
]

and

[
psi_{30}
=
U_{6	o30}psi_6.
]

The implementation verifies exactly

[
oxed{
Delta_6psi_6=4psi_6
}
]

and

[
oxed{
Delta_{30}psi_{30}=4psi_{30}.
}
]

It also verifies

[
D_{2	o6}psi_6=0,
qquad
D_{6	o30}psi_{30}=0.
]

Therefore the parity mode survives the complete

[
oxed{
2	o6	o30
}
]

refinement tower without eigenvalue drift under the phase Laplacian and without refinement-detail penalty.

This is an exact finite theorem for the declared cyclic/refinement representation. It is not evidence of a new physical law; the mechanism is reducible to the cyclic Fourier/refinement structure.

## 3. ARPL identity-action negative control

Three identity operator occurrences were bound to the three ARPL channels.

Although the matched phase controller still produces nontrivial word-order syntax over the 30-tick clock, the structural action is phase independent.

The exact result is

[
oxed{
K_{m op-phase}=0
}
]

with

[
oxed{
|K|_F^2=0,
qquad
f_{m coupled}=0.
}
]

This is the required negative control showing that word-order diversity by itself does not imply structural phase/operator coupling.

## 4. Synthetic noncommuting carrier on the same ARPL clock

For a structural control only, define a closed three-state domain

[
X={0,1,2},
]

with

[
A=(01),
qquad
B=(12),
qquad
I=mathrm{id},
]

bound respectively to the ARPL periods

[
2, 3, 5.
]

The frozen reference word is

[
(A,B,I).
]

The phase controller selects four order classes over the full 30-tick clock:

- ((A,B,I)): 9 ticks;
- ((A,I,B)): 6 ticks;
- ((B,I,A)): 9 ticks;
- ((I,B,A)): 6 ticks.

The relative order (Bprec A) occurs exactly on

[
oxed{
t=0,2,4,ldots,28,
}
]

that is, on all 15 even source ticks.

Because (A) and (B) do not commute, these 15 ticks differ structurally from the frozen reference.

The exact coupling result is

[
oxed{
|K_{m op-phase}|_F^2=90
}
]

and

[
oxed{
f_{m coupled}=rac12.
}
]

Thus exactly half of the 90 joint state/tick rows differ from the separable reference transition.

## 5. Exact coupling-energy factorization

For this declared synthetic fixture,

[
oxed{
K^T K
=
(3I_3-J_3)
otimes
Pi_{m odd},
}
]

where (J_3) is the (3	imes3) all-ones matrix and

[
Pi_{m odd}
=
operatorname{diag}(0,1,0,1,ldots,0,1)
]

acts on the 30 target-phase coordinates.

The phase projector is odd rather than even because the joint transition advances

[
tmapsto t+1.
]

The mismatched source ticks are even, so their coupling energy lands on odd target ticks.

Since

[
3I_3-J_3
]

has eigenvalues

[
0,3,3,
]

and (Pi_{m odd}) has rank 15, it follows exactly that

[
oxed{
operatorname{rank}(K^TK)=30,
}
]

[
oxed{
dimker(K^TK)=60,
}
]

and the 30 nonzero eigenvalues of (K^TK) are all

[
oxed{3}.
]

The trace identity is therefore

[
operatorname{tr}(K^TK)=30cdot3=90
=
|K|_F^2.
]

## 6. Protected state-symmetric spectral sector

Let

[
mathbf 1_3=(1,1,1)^T.
]

Then

[
(3I_3-J_3)mathbf 1_3=0.
]

Therefore

[
K^TK
left(
mathbf1_3otimesphi
ight)
=
0
]

for every phase vector (phi).

The frozen orbital action is also a permutation action, so its transport Laplacian annihilates the state-symmetric vector.

Consequently the entire 30-dimensional subspace

[
oxed{
operatorname{span}{mathbf1_3}
otimes
mathbb R^{30}
}
]

is an exact protected sector of the full composite operator.

On this sector the coupled three-state operator reduces exactly to the one-state ARPL phase/refinement baseline.

A numerical eigensolve of the 90-dimensional synthetic composite operator confirmed that all 30 baseline eigenvalues are retained with at least their baseline multiplicities.

This numerical observation is explained by the exact invariant-subspace statement above.

## 7. Baseline spectral observations

For unit phase and scale coefficients on the one-state ARPL baseline:

At (L=2):

- nullity: 1;
- nonzero parity eigenvalue: 4.

At (L=6):

- nullity: 1;
- parity eigenvalue: 4.

At (L=30):

- nullity: 1;
- parity eigenvalue: 4.

The lowest (L=30) eigenvalues observed numerically were approximately

[
0, 
1, 
1, 
1.0437047985, 
1.0437047985, 
1.1729090847,ldots
]

The maximal baseline eigenvalue was approximately

[
4.9562952015.
]

These numerical values are diagnostic only; the exact statements in Sections 1--6 are the primary validated results.

## 8. Coupled spectral observations

For the synthetic three-state carrier with unit orbital, phase, and scale weights:

With coupling coefficient (eta=0):

- matrix dimension: 90;
- nullity: 1;
- trace: 432;
- maximal eigenvalue: approximately 7.9562952015.

With (eta=1):

- nullity: 1;
- trace: 522;
- maximal eigenvalue: approximately 9.9651756358.

The trace increase is exactly

[
522-432=90,
]

matching

[
operatorname{tr}(K^TK)=90.
]

The earliest sorted eigenvalue shift appeared above the protected low sector; this is consistent with the exact state-symmetric invariant subspace.

## 9. Validation status

The original finite cymatics suite passed

[
14/14.
]

Four new exact ARPL-30 tests were then added for:

1. phase-Laplacian refinement intertwining;
2. parity-mode survival across (2	o6	o30);
3. identity-action zero-coupling control;
4. exact half-coupling and coupling-energy factorization of the synthetic noncommuting carrier.

Current local cymatics result:

[
oxed{
18/18	ext{ PASS}
}
]

with runtime approximately 0.22 s.

## 10. Interpretation boundary

The following are established on the declared finite representations:

- exact cyclic refinement intertwining;
- exact refinement-stable parity eigenmode;
- exact negative control (K=0);
- exact synthetic coupling fraction (1/2);
- exact tensor-product factorization of (K^TK);
- exact protected state-symmetric sector.

The following are **not** established:

- a physical cymatic medium;
- a physical ARPL carrier;
- a new law of nature;
- Berry curvature;
- physical braiding;
- a universal coupling theorem for arbitrary operators;
- a universal nontrivial multiscale eigenmode theorem outside the declared protected/separable sector.

The correct current conclusion is that BIONTOLOGY now has an exact finite multiscale spectral theorem and an exact noncommuting coupling control on the canonical ARPL-30 clock.
