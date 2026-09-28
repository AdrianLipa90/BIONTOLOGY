# Validation — \(S_3\) × Fourier × Refinement Block Decomposition

Date: 2026-09-28  
Repository: \`AdrianLipa90/BIONTOLOGY\`  
Branch: \`feat/relational-phase-core-v0.2\`

## Status

The synthetic three-state carrier on the canonical ARPL-30 clock admits an explicit block decomposition of the full finite cymatic operator.

This is a finite mathematical representation theorem. It is not a physical-carrier or new-law claim.

## 1. State-space decomposition

For the declared three-state permutation carrier

\[
X=\{0,1,2\},
\]

with

\[
A=(01),
\qquad
B=(12),
\qquad
I=\mathrm{id},
\]

the frozen word \((A,B,I)\) acts as a three-cycle.

Its transport Laplacian is exactly

\[
L_X
=
\begin{pmatrix}
2&-1&-1\\
-1&2&-1\\
-1&-1&2
\end{pmatrix}
=
3I_3-J_3.
\]

The natural three-dimensional permutation representation decomposes as

\[
\mathbb R^3
=
V_{\rm triv}\oplus V_{\rm std},
\]

with

\[
V_{\rm triv}
=
\operatorname{span}\{(1,1,1)\},
\]

and

\[
V_{\rm std}
=
\{x\in\mathbb R^3:x_1+x_2+x_3=0\}.
\]

Exactly,

\[
L_X|_{V_{\rm triv}}=0,
\qquad
L_X|_{V_{\rm std}}=3I_2.
\]

The sign representation is absent from this three-point permutation representation.

For the synthetic ARPL-30 fixture,

\[
K^TK
=
L_X\otimes\Pi_{\rm odd}.
\]

Therefore coupling annihilates the entire trivial state irrep and acts with state eigenvalue \(3\) on the standard irrep.

## 2. Fourier characters of the phase clock

Let

\[
\phi_k(t)
=
e^{2\pi i kt/30},
\qquad
k\in\mathbb Z/30\mathbb Z.
\]

For

\[
\Delta_{30}
=
(I-S)^T(I-S),
\]

we have

\[
\Delta_{30}\phi_k
=
\lambda_k\phi_k,
\]

where

\[
\boxed{
\lambda_k
=
4\sin^2\left(\frac{\pi k}{30}\right)
=
2-2\cos\left(\frac{\pi k}{15}\right).
}
\]

In particular,

\[
\lambda_{k+15}=4-\lambda_k.
\]

## 3. Odd-tick projector selection rule

The coupling phase projector is

\[
\Pi_{\rm odd}(t)
=
\frac{1-(-1)^t}{2}.
\]

Since

\[
(-1)^t\phi_k(t)
=
\phi_{k+15}(t),
\]

we obtain exactly

\[
\boxed{
\Pi_{\rm odd}\phi_k
=
\frac12
\left(
\phi_k-\phi_{k+15}
\right).
}
\]

Thus the only admitted off-diagonal phase-character transition is

\[
\boxed{
k\longleftrightarrow k+15
\pmod{30}.
}
\]

The phase space splits into 15 invariant two-character sectors

\[
W_k
=
\operatorname{span}
\{
\phi_k,\phi_{k+15}
\},
\qquad
k=0,\ldots,14.
\]

In the ordered basis \((\phi_k,\phi_{k+15})\),

\[
\Pi_{\rm odd}|_{W_k}
=
\frac12
\begin{pmatrix}
1&-1\\
-1&1
\end{pmatrix}.
\]

## 4. Refinement sectors

For the \(6\to30\) refinement map, the pullback image consists precisely of Fourier characters satisfying

\[
k\equiv0\pmod5.
\]

Therefore the refinement-detail Laplacian has eigenvalue

\[
d_k
=
\begin{cases}
0,&5\mid k,\\
1,&5\nmid k.
\end{cases}
\]

Because

\[
15\equiv0\pmod5,
\]

the selected partner \(k+15\) has the same refinement label:

\[
d_{k+15}=d_k.
\]

Equivalently,

\[
\boxed{
[\Pi_{\rm odd},D_{6\to30}]=0.
}
\]

The nested \(2\to6\to30\) origin classification is:

\[
\{0,15\}
\quad\text{from }L=2,
\]

\[
\{5,10,20,25\}
\quad\text{new at }L=6,
\]

and the remaining 24 Fourier characters are new at \(L=30\).

Adding \(15\) preserves all three origin classes. Hence the 15 Fourier pairs split as

\[
1_{\text{inherited from }L=2}
+
2_{\text{new at }L=6}
+
12_{\text{new at }L=30}.
\]

## 5. Full composite operator

For coefficients

\[
\alpha,\beta,\gamma,\eta\ge0,
\]

the declared synthetic composite operator is

\[
\mathcal C
=
\alpha L_X\otimes I
+
\beta I_3\otimes\Delta_{30}
+
\gamma I_3\otimes D
+
\eta L_X\otimes\Pi_{\rm odd}.
\]

### Trivial state sector

On \(V_{\rm triv}\otimes\phi_k\), the orbital and coupling terms vanish exactly. Therefore

\[
\boxed{
E_k^{\rm triv}
=
\beta\lambda_k+\gamma d_k.
}
\]

This is the protected 30-dimensional baseline sector.

### Standard state sector

On either basis vector of \(V_{\rm std}\), \(L_X\) acts as multiplication by \(3\). Each Fourier pair \(W_k\) therefore carries the exact \(2\times2\) block

\[
\boxed{
B_k
=
\begin{pmatrix}
3\alpha+\beta\lambda_k+\gamma d_k+\frac{3\eta}{2}
&
-\frac{3\eta}{2}
\\[4pt]
-\frac{3\eta}{2}
&
3\alpha+\beta(4-\lambda_k)+\gamma d_k+\frac{3\eta}{2}
\end{pmatrix}.
}
\]

Every such block occurs twice because

\[
\dim V_{\rm std}=2.
\]

Thus the original \(90\times90\) problem reduces to:

- 30 scalar protected modes;
- 15 symmetric \(2\times2\) blocks;
- each \(2\times2\) block repeated twice.

No dense \(90\times90\) eigensolve is required for the declared fixture.

## 6. Closed-form standard-sector spectrum

The two eigenvalues of \(B_k\) are

\[
\boxed{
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
}
\]

Each \(E_{k,\pm}\) has multiplicity at least two from the standard state irrep.

For unit coefficients,

\[
\alpha=\beta=\gamma=\eta=1,
\]

\[
E_{k,\pm}
=
6.5+d_k
\pm
\sqrt{
4\cos^2\left(\frac{\pi k}{15}\right)+2.25
}.
\]

For \(k=0\),

\[
\boxed{
E_{0,-}=4,
\qquad
E_{0,+}=9.
}
\]

For \(k=5\) and \(k=10\),

\[
\boxed{
E_{\pm}
=
\frac{13\pm\sqrt{13}}{2}.
}
\]

## 7. Selection rules

The exact selection rules are:

1. no trivial-state \(\leftrightarrow\) standard-state mixing;
2. coupling annihilates the entire trivial state sector;
3. in the standard sector, phase coupling is only
   \[
   k\leftrightarrow k+15;
   \]
4. the coupling preserves the \(2\to6\to30\) refinement-origin class;
5. the sign irrep is absent from the natural three-state carrier;
6. each standard Fourier-pair block has state multiplicity two.

The correct coupled phase quantum number for this fixture is the unordered pair

\[
\boxed{
\{k,k+15\}.
}
\]

## 8. Dimension accounting

Exactly,

\[
90
=
30_{\rm trivial}
+
60_{\rm standard}.
\]

The standard part is

\[
60
=
15
\times
2_{\rm Fourier\ pair}
\times
2_{\rm standard\ multiplicity}.
\]

By \(6\to30\) refinement sector,

\[
30_{\rm trivial}
=
6_{\rm coarse}
+
24_{\rm detail},
\]

\[
60_{\rm standard}
=
12_{\rm coarse}
+
48_{\rm detail},
\]

so

\[
\boxed{
90
=
18_{\rm coarse-compatible}
+
72_{\rm refinement-detail}.
}
\]

By nested refinement origin, the 15 standard Fourier pairs split as

\[
\boxed{
15
=
1_{L=2}
+
2_{L=6\setminus L=2}
+
12_{L=30\setminus L=6}.
}
\]

## 9. Numerical spectral cross-check

The spectrum assembled from the closed-form block decomposition was compared with a direct numerical eigensolve of the full \(90\times90\) composite matrix.

Maximum absolute discrepancy:

\[
\boxed{
8.9\times10^{-15},
}
\]

which is floating-point roundoff scale.

For unit coefficients, the full matrix has:

- nullity \(1\);
- trace \(522\);
- maximum eigenvalue approximately \(9.9651756358\).

The state-standard contribution to the trace is exactly \(438\), while the protected trivial-sector contribution is \(84\).

## 10. Executable implementation

The branch now exposes generic Fourier-sector helpers in \`src/biontology/cymatics.py\`:

- \`cyclic_laplacian_eigenvalue\`;
- \`refinement_character_is_inherited\`;
- \`refinement_character_origin\`;
- \`parity_fourier_pair\`;
- \`parity_projector_fourier_block\`;
- \`three_state_permutation_irrep_projectors\`;
- \`build_parity_coupled_fourier_block\`;
- \`ParityCoupledFourierBlock\`.

The current branch contains 25 cymatics tests, including exact projector, refinement-origin, selection-rule, and analytic-block contracts.

The last separately recorded compatible reconstruction before these helper additions was \(22/22\) PASS. The helper algebra was independently rechecked after the additions, but an exact current-blob \(25/25\) execution is not claimed because the container cannot currently fetch the complete branch checkout through GitHub transport.

## 11. GREMLIN provenance

At the time of the decomposition audit:

- tether: ACTIVE;
- supervisor: ACTIVE / NO_REPAIR;
- GREMLIN: ACTIVE;
- H200 E2E auxiliary pipeline: ACTIVE;
- imagination consumer: ACTIVE;
- QHTRI validation consumer: ACTIVE;
- Telekom control plane: ACTIVE with external delivery correctly blocked because no transport driver is installed.

A fresh GREMLIN admission consumed the phase state and produced fused trace

\`96cc2414aa2479bb06fd0050aa9fbbeefa8361a6271357050fa2c4ba36e6a8a5\`.

This is runtime routing provenance only, not mathematical proof.

## 12. Boundary

This result establishes an exact block structure for one declared finite synthetic carrier coupled to the canonical ARPL-30 phase clock.

It does not establish:

- a universal \(S_3\) carrier for ARPL;
- a physical meaning for the synthetic three-state carrier;
- a quantum-particle representation;
- a new physical interaction;
- a universal Fourier selection rule for arbitrary phase controllers;
- novelty beyond established finite-group/Fourier representation theory without an additional non-reducible invariant or prediction.

The project-level result is architectural: the cymatic operator now exposes state-irrep, phase-character, and refinement selection rules explicitly instead of relying on opaque full-matrix spectra.
