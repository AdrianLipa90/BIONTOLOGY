# BIONTOLOGY Relational Phase Core v0.2

Status: **EXECUTABLE FOUNDATION EXTENSION — NOT YET CANONICAL**

## 1. Purpose

This module adds an exact periodic representation layer to the existing BIONTOLOGY relational core.

The central construction is deliberately narrow:

\[
\boxed{
\text{integer-valued relational displacement}
\longmapsto
\text{residue class}
\longmapsto
\text{phase channel}
}
\]

For an integer displacement \(d\) and period \(q\ge1\),

\[
\boxed{
\phi_q(d)=d\bmod q.
}
\]

The unit-circle character

\[
\chi_q(d)=e^{2\pi i d/q}
\]

is a derived numerical representation of the exact residue state.

This implements the project slogan

\[
\boxed{
\text{phase}=\text{relation modulo periodicity}
}
\]

for discrete integer-valued relations.

It does **not** assert that every relation in nature is integer-valued or periodic.

## 2. Exact phase object

The ModularPhase object stores an exact element of

\[
\mathbb Z/q\mathbb Z.
\]

It exposes canonical residue, exact rational representative in \([0,1)\), angular representative, unit-circle character, and phase advance by integer displacement.

Two modular phases with different moduli may still represent the same element of

\[
\mathbb Q/\mathbb Z.
\]

For example,

\[
1/2=2/4.
\]

## 3. Phase channels

A PhaseChannel declares a channel name, a positive modulus \(q\), a target residue \(a\), and an optional finite weight.

A channel observes

\[
d\mapsto d\bmod q
\]

and registers a hit exactly when

\[
d\equiv a\pmod q.
\]

The weight is metadata at v0.2; no universal physical or probabilistic interpretation is imposed.

## 4. Relational phase law

A finite RelationalPhaseLaw is a tuple of named channels.

For displacement \(d\),

\[
\boxed{
\Phi(d)
=
(\phi_{q_1}(d),\ldots,\phi_{q_n}(d)).
}
\]

This is a finite modular signature.

No injectivity claim is made unless the chosen channel family and domain are separately sufficient to distinguish the displacements under study.

## 5. Generalized CRT

For congruences

\[
x\equiv a\pmod m,
\qquad
x\equiv b\pmod n,
\]

compatibility is exactly

\[
a\equiv b\pmod{\gcd(m,n)}.
\]

When compatible, the joint solution is one residue class modulo

\[
\operatorname{lcm}(m,n).
\]

The executable merge_congruences and merge_many_congruences functions implement this generalized Chinese remainder theorem exactly.

## 6. Joint hit density

Under uniform sampling of the finite common clock, a compatible finite set of target congruences occupies exactly one class modulo the merged modulus \(L\).

Therefore

\[
\boxed{
\delta=\frac1L.
}
\]

For incompatible targets,

\[
\boxed{
\delta=0.
}
\]

joint_hit_density computes this exact rational value.

This is a finite-clock combinatorial density, not a claim of stochastic independence.

## 7. Refinement tower

Given periods

\[
e_1,e_2,\ldots,e_N,
\]

define

\[
L_N=\operatorname{lcm}(e_1,\ldots,e_N).
\]

The executable PhaseRefinementTower stores the sequence

\[
L_1,L_2,\ldots,L_N
\]

and its exact branching factors

\[
\boxed{
b_N=\frac{L_N}{L_{N-1}},
\qquad L_0=1.
}
\]

Thus:

- \(b_N=1\): the new period adds no clock resolution;
- \(b_N>1\): the common clock refines by index \(b_N\).

This is an abstract BIONTOLOGY construction. A domain adapter is responsible for supplying the periods.

## 8. Finite deterministic orbit decomposition

For a deterministic transition

\[
T:X\to X
\]

on a finite or eventually repeating state trajectory, first repetition decomposes the trace into

\[
\boxed{
\text{prefix}+\text{cycle}.
}
\]

trace_finite_orbit returns the preperiodic prefix, periodic cycle, preperiod length, and cycle period.

This is standard finite deterministic dynamics and is included because path memory and phase control both require explicit trajectory order.

## 9. Architecture boundary

The v0.2 phase core knows nothing about prime numbers, twin primes, Hardy--Littlewood singular series, DNA, chemistry, physics, or cognition.

Those belong in domain adapters.

The intended dependency direction is

\[
\boxed{
\text{BIONTOLOGY phase core}
\longleftarrow
\text{domain adapter}.
}
\]

A domain adapter may provide integer relational displacement, periods, target phases, weights, and transition maps.

The foundational code must not import the domain implementation back into the core.

## 10. On-Primes adapter target

The current On-Primes ARPL programme provides a natural future adapter:

\[
e_p=\operatorname{ord}_p(4),
\qquad
\rho_p(h),
\qquad
w_p.
\]

Those objects should be translated into BIONTOLOGY PhaseChannel and PhaseRefinementTower objects without copying prime-specific proofs into this repository.

The adapter should be typed, one-way, and provenance-preserving.

## 11. Tests

The initial v0.2 test suite covers exact modular normalization, equivalent rational phases across different moduli, finite phase signatures, target-hit vectors, compatible and incompatible generalized CRT, exact joint hit density, refinement LCMs and branching, purely periodic orbit detection, and preperiod-plus-cycle detection.

Existing chromosome/core tests remain part of the regression contract.

## 12. Promotion boundary

v0.2 promotes only the executable representation layer.

It does not promote strong relational universality, physical phase carriers, cross-domain isomorphism, biological identity, or arithmetic-to-biological equivalence.

Those remain separate hypotheses requiring domain-specific evidence.


## 13. Executable adapter boundary

The phase foundation now includes src/biontology/adapters.py.

The runtime contract is intentionally one-way:

\[
\boxed{
\text{domain state}
\longrightarrow
\text{PhaseObservation}.
}
\]

PhaseAdapter is a protocol. FunctionalPhaseAdapter is the minimal implementation for a fixed RelationalPhaseLaw plus a domain-specific integer displacement extractor.

The adapter layer does not infer domain semantics, does not perform reverse translation, and does not promote representation to homomorphism or isomorphism.

A future On-Primes bridge should therefore expose arithmetic periods, targets, and displacement data through this adapter surface rather than copying arithmetic proofs into the BIONTOLOGY foundation.
