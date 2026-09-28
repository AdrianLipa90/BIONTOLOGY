# Validation — Cymatic Phase-Origin Conjugacy

Date: 2026-09-28  
Repository: \`AdrianLipa90/BIONTOLOGY\`  
Branch: \`feat/relational-phase-core-v0.2\`

## Result

A common target translation of the modular phase law changes the phase origin of the finite cymatic representation but does not change its spectrum.

Let the original matched controller select the word \(W_t\) at phase tick \(t\). For an integer shift \(s\), define

\[
L_s
=
L.\operatorname{shift\_targets}(-s).
\]

The established phase-origin equivariance gives

\[
W^{(s)}_t
=
W_{t+s}.
\]

Define the phase translation

\[
G_s:
(x,t)
\longmapsto
(x,t+s\pmod L).
\]

In the finite joint basis, \(G_s\) is a permutation matrix.

## 1. Joint-transition conjugacy

The original joint map is

\[
F(x,t)
=
\left(
W_t(x),
t+1
\right).
\]

The shifted controller gives

\[
F_s(x,t)
=
\left(
W_{t+s}(x),
t+1
\right).
\]

Direct substitution yields

\[
\boxed{
F_s
=
G_s^{-1}FG_s.
}
\]

With the row-transition matrix convention used by BIONTOLOGY, this is

\[
\boxed{
T_{\rm joint}^{(s)}
=
G_sT_{\rm joint}G_s^T.
}
\]

The branch test checks this identity on the ARPL-30 synthetic carrier for shifts

\[
s\in\{1,2,7,13\}.
\]

## 2. Separable reference and residual

The separable reference is

\[
T_{\rm sep}
=
T_{\rm orb}\otimes S_L.
\]

Every cyclic phase translation commutes with the one-step cyclic shift \(S_L\). Therefore

\[
G_sT_{\rm sep}G_s^T
=
T_{\rm sep}.
\]

It follows that

\[
\boxed{
K^{(s)}
=
G_sKG_s^T.
}
\]

Hence the coupling energy obeys

\[
\boxed{
(K^{(s)})^TK^{(s)}
=
G_sK^TKG_s^T.
}
\]

Therefore the rank, nullity, trace, Frobenius norm, eigenvalues, and eigenvalue multiplicities of the coupling energy are invariant under common phase-origin translation.

## 3. Orbital, phase, and refinement components

The orbital component acts trivially on the phase coordinate, so it commutes with \(G_s\).

The cyclic phase Laplacian

\[
\Delta_{\rm phase}
=
(I-S_L)^T(I-S_L)
\]

commutes with every cyclic translation.

For a canonical refinement \(c\mid L\), the projector \(UP\) depends only on equality of residues modulo \(c\). Translation sends each residue fiber to another residue fiber. Therefore

\[
G_s(UP)G_s^T
=
UP
\]

and

\[
G_sD G_s^T
=
D,
\qquad
D=I-UP.
\]

Thus the scale Laplacian also commutes with \(G_s\).

## 4. Full cymatic operator

For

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

the shifted phase law produces

\[
\boxed{
\mathcal C^{(s)}
=
G_s\mathcal C G_s^T.
}
\]

Because \(G_s\) is orthogonal/permutational,

\[
\boxed{
\operatorname{spec}\mathcal C^{(s)}
=
\operatorname{spec}\mathcal C
}
\]

including multiplicities.

Equivalently,

\[
\det(zI-\mathcal C^{(s)})
=
\det(zI-\mathcal C).
\]

The phase origin changes the coordinate representative, not the finite spectral content.

## 5. Coupling-period consequence

Under phase-origin translation, the phase-indexed directed-residual blocks and coupling-energy blocks are cyclically translated.

Therefore their minimal periods are invariant:

\[
P_K^{(s)}=P_K,
\qquad
P_{K^TK}^{(s)}=P_{K^TK}.
\]

The Fourier-coset partition determined by \(P_{K^TK}\) is therefore phase-origin invariant.

Individual Fourier basis vectors acquire the ordinary translation character phase, but the allowed mixing cosets and block eigenvalues do not change.

## 6. ARPL-30 interpretation

For the declared synthetic ARPL-30 carrier, shifting all targets merely rotates which fine-clock ticks carry the nonzero coupling block.

For an odd one-tick origin shift, the time-domain label “odd” swaps to “even”, but

\[
\|K\|_F^2=90,
\qquad
f_{\rm coupled}=\frac12,
\]

the coupling-energy spectrum, the \(15\) Fourier pairs, and the full cymatic spectrum remain unchanged.

Therefore “odd-site coupling” is a coordinate description tied to the chosen phase origin. The invariant content is the period-two coupling class and its Fourier coset structure.

## 7. Validation status

The branch contains the executable helper

\`phase_translation_matrix(modulus, steps)\`

and the test

\`test_phase_origin_translation_conjugates_full_cymatic_operator_exactly\`.

An independent reconstruction verified the joint-transition conjugacy exactly for shifts \(1,2,7,13\). The composite operator identity was independently reproduced to floating-point roundoff (\(<10^{-15}\)).

Because the exact current branch checkout remains unavailable to the execution container, a current-blob pytest PASS is not claimed here.

## 8. Boundary

This is a finite gauge-like coordinate equivariance of the declared modular representation.

It does not establish:

- a physical gauge field;
- physical time-translation symmetry;
- Berry curvature;
- a physical phase carrier;
- a new law of nature.

Its project-level significance is that finite cymatic spectral claims can now be required to be invariant under arbitrary common phase-origin translations.
