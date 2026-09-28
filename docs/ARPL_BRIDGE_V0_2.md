# BIONTOLOGY ↔ On-Primes ARPL Bridge v0.2

Status: **ONE-WAY RECORD INTEGRATION — EXECUTABLE**

## 1. Dependency rule

The bridge is intentionally asymmetric:

\[
\boxed{
\text{On-Primes verified outputs}
\longrightarrow
\text{BIONTOLOGY phase records}
}
\]

BIONTOLOGY does not import or reimplement the On-Primes theorem machinery.

On-Primes remains responsible for deriving and validating arithmetic quantities such as

\[
e_p=\operatorname{ord}_p(4),
\qquad
\rho_p(h),
\qquad
\frac{p-3}{p-4}.
\]

BIONTOLOGY consumes only verified values.

## 2. Record schema

Each ARPLChannelRecord contains:

- prime label \(p\);
- observable period \(e_p\);
- target phase \(\rho_p(h)\);
- exact positive correction ratio;
- provenance string.

The prime label is metadata identifying the source channel. The BIONTOLOGY phase core itself does not use primality.

## 3. Exact translation

A record

\[
(p,e,\rho,w)
\]

is translated to

\[
\boxed{
\text{PhaseChannel}
(
\text{name}=p,
\text{modulus}=e,
\text{target}=\rho,
\text{weight}=w
).
}
\]

The exact rational weight is preserved when supplied as a Fraction.

## 4. Clock preservation

For imported periods

\[
e_1,\ldots,e_N,
\]

the bridge constructs

\[
L_N=\operatorname{lcm}(e_1,\ldots,e_N)
\]

through the generic PhaseRefinementTower.

Therefore the arithmetic common-clock structure is transferred without copying any prime-specific proof.

## 5. Dyadic time observation

In the ARPL realization, the BIONTOLOGY integer displacement is the dyadic time index

\[
r.
\]

The bridge therefore exposes

\[
\boxed{
r
\longmapsto
\Phi(r)
}
\]

through observe_dyadic_time.

For a channel \(p\), the hit bit is true exactly when

\[
r\equiv\rho_p(h)\pmod{e_p}.
\]

## 6. Verified fixture

For \(h=6\), the bridge fixture uses the externally verified first channels

\[
p=5:\quad(e,\rho)=(2,1),
\]

\[
p=7:\quad(e,\rho)=(3,1),
\]

\[
p=11:\quad(e,\rho)=(5,2).
\]

The cumulative clock is

\[
\boxed{
2\to6\to30
}
\]

with branching

\[
\boxed{
2,\ 3,\ 5.
}
\]

At dyadic time \(r=1\), channels \(5\) and \(7\) hit while \(11\) does not.

At \(r=2\), only channel \(11\) hits.

The isolated integration test slice passes

\[
\boxed{
6/6.
}
\]

## 7. Provenance

The bridge preserves source repository/ref metadata and a per-record provenance string.

This is intended to make cross-repository evidence auditable rather than silently copying constants.

## 8. Multi-h commuting corpus

The single canonical fixture has been extended to the byte-identical cross-repository corpus

arpl_multih_corpus_v1.json

covering

\[
h\in\{6,12,18,30,42\}
\]

with 26 active channel records.

For every declared case, On-Primes generates:

- exact channel records;
- cumulative LCM moduli;
- refinement branching;
- selected phase-hit probe vectors.

BIONTOLOGY reconstructs those quantities from the imported records and verifies them independently.

The shared corpus Git blob is

7093262e1a8f737e583e890f9f48c3ff3a4ae068.

Corrupted-clock and corrupted-probe negative controls are required to fail.

Therefore the current bridge status is:

\[
\boxed{
\text{finite multi-}h\text{ commuting corpus: VALIDATED}
}
\]

while

\[
\boxed{
\text{universal all-}h\text{ / all-channel theorem: OPEN}.
}
\]

## 9. Promotion boundary

The bridge establishes a tested exact transport of declared ARPL phase data into the BIONTOLOGY phase representation layer.

It does not establish:

- an arithmetic-to-biological isomorphism;
- universal phase utility;
- a physical phase carrier;
- a global equivalence between On-Primes and BIONTOLOGY.

Those require separate commuting diagrams at the operator and behavior layers.
