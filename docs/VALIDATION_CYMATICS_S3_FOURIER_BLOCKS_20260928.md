# Validation — S3 × Fourier × Refinement Block Decomposition

Date: 2026-09-28  
Repository: `AdrianLipa90/BIONTOLOGY`  
Branch: `feat/relational-phase-core-v0.2`

## Status

The synthetic three-state carrier on the canonical ARPL-30 clock now admits an explicit block decomposition of the full finite cymatic operator.

This is a finite mathematical representation theorem. It is not a physical-carrier or new-law claim.

## 1. State-space decomposition

For the declared three-state permutation carrier,

[
X={0,1,2},
]

with

[
A=(01),qquad B=(12),qquad I=mathrm{id},
]

the frozen word (ABI) acts as a three-cycle.

Its transport Laplacian is exactly

[
L_X
=
egin{pmatrix}
2&-1&-1\
-1&2&-1\
-1&-1&2
end{pmatrix}
=
3I_3-J_3.
]

The three-dimensional permutation representation decomposes as

[
mathbb R^3
=
V_{m triv}oplus V_{m std},
]

with

[
V_{m triv}
=
operatorname{span}{(1,1,1)},
]

and the two-dimensional standard sector

[
V_{m std}
=
{xinmathbb R^3: x_1+x_2+x_3=0}.
]

Exactly,

[
L_X|_{V_{m triv}}=0,
qquad
L_X|_{V_{m std}}=3I_2.
]

The sign representation is not present in this three-point permutation representation.

For the ARPL-30 synthetic fixture the coupling energy already derived in the previous receipt is

[
K^TK
=
L_XotimesPi_{m odd}.
]

Therefore coupling annihilates the entire trivial state irrep and acts with state eigenvalue (3) on the standard irrep.

## 2. Fourier characters of the phase clock

Let

[
phi_k(t)
=
e^{2pi i kt/30},
qquad
kinmathbb Z/30mathbb Z.
]

For the cyclic transport Laplacian

[
Delta_{30}
=
(I-S)^T(I-S),
]

we have

[
Delta_{30}phi_k
=
lambda_kphi_k,
]

where

[
oxed{
lambda_k
=
4sin^2left(rac{pi k}{30}ight)
=
2-2cosleft(rac{pi k}{15}ight).
}
]

In particular,

[
lambda_{k+15}=4-lambda_k.
]

## 3. Odd-tick projector selection rule

The coupling phase projector is

[
Pi_{m odd}(t)
=
rac{1-(-1)^t}{2}.
]

Since

[
(-1)^tphi_k(t)
=
phi_{k+15}(t),
]

we obtain exactly

[
oxed{
Pi_{m odd}phi_k
=
rac12
left(
phi_k-phi_{k+15}
ight).
}
]

Thus the coupling does not mix arbitrary Fourier characters.

The only admitted off-diagonal character transition is

[
oxed{
klongleftrightarrow k+15
pmod{30}.
}
]

The phase space therefore splits into 15 invariant two-character sectors

[
W_k
=
operatorname{span}
{
phi_k,phi_{k+15}
},
qquad
k=0,ldots,14.
]

In the ordered basis
((phi_k,phi_{k+15})),

[
Pi_{m odd}|_{W_k}
=
rac12
egin{pmatrix}
1&-1\
-1&1
end{pmatrix}.
]

## 4. Refinement sector

For the (6	o30) refinement map, the pullback image consists precisely of Fourier characters satisfying

[
kequiv0pmod5.
]

Therefore the refinement-detail Laplacian has eigenvalue

[
d_k
=
egin{cases}
0,&5mid k,\
1,&5
mid k.
end{cases}
]

Because

[
15equiv0pmod5,
]

the selected partner (k+15) has the same refinement label:

[
d_{k+15}=d_k.
]

Equivalently,

[
oxed{
[Pi_{m odd},D_{6	o30}]=0.
}
]

This was also checked entry-by-entry using the exact finite matrices.

Hence coupling cannot move a mode between the coarse-compatible and refinement-detail sectors.

The 15 Fourier pairs split as:

- coarse-compatible pairs: (k=0,5,10);
- detail pairs: the remaining 12 values of (kin{0,ldots,14}).

## 5. Full composite operator

For coefficients

[
alpha,eta,gamma,etage0,
]

the declared synthetic composite operator is

[
mathcal C
=
alpha L_Xotimes I
+
eta I_3otimesDelta_{30}
+
gamma I_3otimes D
+
eta L_XotimesPi_{m odd}.
]

### Trivial state sector

On

[
V_{m triv}otimesphi_k,
]

both the orbital and coupling terms vanish exactly.

Therefore

[
oxed{
E_k^{m triv}
=
etalambda_k+gamma d_k.
}
]

This is the exact protected 30-dimensional baseline sector.

### Standard state sector

On either basis vector of (V_{m std}), (L_X) acts as multiplication by (3).

Each Fourier pair (W_k) therefore carries the (2	imes2) block

[
oxed{
B_k
=
egin{pmatrix}
3alpha+etalambda_k+gamma d_k+rac{3eta}{2}
&
-rac{3eta}{2}
\[4pt]
-rac{3eta}{2}
&
3alpha+eta(4-lambda_k)+gamma d_k+rac{3eta}{2}
end{pmatrix}.
}
]

Every such block occurs twice because

[
dim V_{m std}=2.
]

Thus the original (90	imes90) problem reduces to:

- 30 scalar protected modes;
- 15 symmetric (2	imes2) blocks;
- each (2	imes2) block repeated twice.

No dense (90	imes90) eigensolve is required for the declared fixture.

## 6. Closed-form standard-sector spectrum

The two eigenvalues of (B_k) are

[
oxed{
E_{k,pm}
=
3alpha
+
gamma d_k
+
2eta
+
rac{3eta}{2}
pm
sqrt{
4eta^2
cos^2left(rac{pi k}{15}ight)
+
rac{9eta^2}{4}
}.
}
]

Each (E_{k,pm}) has at least multiplicity two from the standard state irrep.

Additional equality follows from

[
cos^2left(rac{pi k}{15}ight)
=
cos^2left(rac{pi(15-k)}{15}ight)
]

and the matching refinement label.

For unit coefficients,

[
alpha=eta=gamma=eta=1,
]

the formula reduces to

[
E_{k,pm}
=
6.5+d_k
pm
sqrt{
4cos^2left(rac{pi k}{15}ight)+2.25
}.
]

For the coarse-compatible block (k=0),

[
oxed{
E_{0,-}=4,
qquad
E_{0,+}=9.
}
]

For (k=5) and (k=10),

[
oxed{
E_{pm}
=
rac{13pmsqrt{13}}{2}.
}
]

## 7. Why the blocks are genuinely coupled

The phase Laplacian is diagonal in the Fourier-character basis, while the odd projector mixes (k) with (k+15).

For integer (k=0,ldots,14),

[
lambda_k
elambda_{k+15},
]

because equality would require

[
lambda_k=2
]

and therefore (k=7.5), which is not an integer character of (mathbb Z/30mathbb Z).

Hence when

[
etaeta
e0,
]

the standard-sector (2	imes2) blocks do not further split into individual Fourier characters.

The correct coupled quantum number is the unordered pair

[
oxed{
{k,k+15}.
}
]

## 8. Dimension accounting

The exact decomposition is

[
90
=
30_{m trivial}
+
60_{m standard}.
]

The standard part is

[
60
=
15
	imes
2_{m Fourier pair}
	imes
2_{m standard multiplicity}.
]

By refinement sector:

[
30_{m trivial}
=
6_{m coarse}
+
24_{m detail},
]

and

[
60_{m standard}
=
12_{m coarse}
+
48_{m detail}.
]

Total:

[
oxed{
90
=
18_{m coarse-compatible}
+
72_{m refinement-detail}.
}
]

The coupling respects this split exactly.

## 9. Direct matrix validation

The spectrum generated from the closed-form block decomposition was compared against a direct numerical eigensolve of the full (90	imes90) composite matrix.

Maximum absolute spectral discrepancy:

[
oxed{
8.9	imes10^{-15}
}
]

which is at floating-point roundoff scale.

The full direct matrix had:

- nullity: (1);
- trace: (522);
- maximum eigenvalue: approximately (9.9651756358).

The block formula reproduces the same spectrum.

## 10. Executable tests

Seven block-decomposition tests are now present.

Four directly validate the full-matrix decomposition:

1. exact S3 trivial/standard state decomposition;
2. exact commutation of the odd projector with the 6→30 refinement-detail projector;
3. Fourier selection rule k↔k+15 against the full composite matrix;
4. closed-form 2×2 standard-sector eigenvectors/eigenvalues against the full composite matrix.

Three additional helper-level tests validate:

5. exact trivial/standard projectors for the natural three-state permutation representation;
6. refinement-origin preservation under parity Fourier pairing;
7. analytic block metadata, off-diagonal coupling, and block-trace accounting.

A local compatible reconstruction of the current cymatics suite gives

[
oxed{25/25	ext{ PASS}}
]

in approximately 0.95 s.

The four direct full-matrix block tests separately give

[
oxed{4/4	ext{ PASS}}.
]

The three helper-level block tests also pass.

The entire BIONTOLOGY branch-wide regression remains a separate gate.

## 11. GREMLIN audit provenance

The repaired live runtime reported:

- tether: ACTIVE;
- supervisor: ACTIVE;
- prompt admission: ready;
- GREMLIN: ACTIVE;
- imagination: ACTIVE;
- QHTRI validation consumer: ACTIVE;
- Telekom control plane: ACTIVE, with external delivery correctly blocked because no transport driver is installed.

GREMLIN accepted the internal audit event

`gremlin:whisper:sha256:899f8645419bbee9383e42f5898df0b79d97616b8e06d7b2173f8bfedd648bf8`

and Terminal36D returned fused trace

`7f79f6deeedd46016d8b3c509dc81dded56bd8342bc247561706114455cd58b0`.

The selected audit attention was:

`character / projector / odd-tick / operator`

with route species:

`OWL / HOUND / MANTIS`.

This is routing/audit provenance, not proof. The proof is the explicit finite decomposition above.

## 12. Boundary

This result establishes an exact block structure for one declared finite synthetic carrier coupled to the canonical ARPL-30 phase clock.

It does not establish:

- a universal (S_3) carrier for ARPL;
- a physical meaning for the synthetic three-state carrier;
- a quantum-mechanical particle representation;
- a new physical interaction;
- a universal Fourier selection rule for arbitrary phase controllers;
- novelty beyond established finite-group/Fourier representation theory without an additional non-reducible invariant or prediction.

The useful new project-level result is architectural: the cymatic operator can now expose and test state-irrep, phase-character, and refinement selection rules explicitly instead of relying on opaque full-matrix spectra.
