# BIONTOLOGY Phase-Driven Braid Word Graph v0.2

Status: **FINITE-DOMAIN VALIDATED ADAPTER**

## 1. Purpose

BIONTOLOGY now has three separate executable layers:

\[
\text{phase observation}
\to
\text{operator-word selection},
\]

\[
\text{operator family}
\to
\text{braid representation gate},
\]

and

\[
\text{operator words}
\to
\text{behavioral quotient}.
\]

This document defines the condition under which those layers may be composed.

## 2. Admission rule

Let \(G=(g_1,\ldots,g_n)\) be a declared generator family with supplied inverses.

Let \(X\) be a declared finite validation state set.

The family must pass:

\[
g_i g_{i+1} g_i
=
g_{i+1} g_i g_{i+1},
\]

distant commutation, and two-sided inverse checks on every \(x\in X\).

A phase controller is then admissible as a braid-word controller only when each concrete bound operator occurrence is identity-equal to one of the validated \(g_i\).

Thus a same-name operator is insufficient. The executable object must be a member of the validated family.

## 3. Exact phase word graph

For a finite phase law with common modulus \(L\), the controller produces an operator-occurrence permutation at each phase tick

\[
r=0,\ldots,L-1.
\]

The exact graph records:

- the selected permutation at every tick;
- exact node masses;
- cyclic transition masses;
- minimal word period.

## 4. Behavioral quotient

On the same validation states \(X\), phase words are grouped when their structural outcomes agree on every supplied state.

Hence the final report distinguishes:

\[
\text{syntactic braid words}
\]

from

\[
\text{distinct finite-domain braid actions}.
\]

This avoids treating Artin-equivalent or otherwise observationally equivalent words as automatically different dynamics.

## 5. Reference positive control

The validated reference generators are adjacent swaps

\[
\sigma_1,\sigma_2,\sigma_3
\]

on four ordered chromosome segments.

They are self-inverse, satisfy the adjacent Artin relations, and satisfy distant commutation on the declared finite validation states.

Bind them respectively to the canonical phase channels

\[
(2,1),\quad(3,1),\quad(5,2).
\]

The common phase clock is

\[
L=30.
\]

The phase controller generates four distinct operator permutations.

Independent action on four ordered segments gives four distinct resulting permutations:

\[
\sigma_1\sigma_2\sigma_3,
\]

\[
\sigma_1\sigma_3\sigma_2,
\]

\[
\sigma_2\sigma_3\sigma_1,
\]

\[
\sigma_3\sigma_2\sigma_1.
\]

Therefore the behavioral quotient has four classes.

For this fixture:

\[
\boxed{
\frac{\#\text{behavior classes}}
{\#\text{phase-selected words}}
=1.
}
\]

No syntactic word collapses under the declared finite-domain action.

## 6. Negative control

If one bound occurrence is replaced by an operator that is not a member of the validated generator family, the binding failure is recorded explicitly and the phase-braid report fails.

This remains true even when the smaller supplied generator family independently passes its own braid representation gate.

## 7. Terminology boundary

A PASS permits:

**phase-selected braid words in the declared finite-domain representation.**

It does not permit:

- faithful braid representation;
- global representation on unrestricted relational states;
- physical braiding;
- topological-particle claims;
- biological braid-mechanism claims.

Those are separate theorems or experiments.


## 8. Invariant-domain upgrade

The positive reference phase-braid report is now evaluated on the complete 24-state permutation domain of four distinct chromosome segments.

This domain is closed under \(\sigma_1,\sigma_2,\sigma_3\), so the underlying braid representation satisfies the strengthened invariant-domain gate before phase-selected braid words are admitted.

On this full domain the canonical \(2,3,5\) phase controller still yields:

\[
L=30,
\]

four distinct phase-selected words,

\[
4
\]

distinct behavioral classes, and behavioral period

\[
30.
\]

Thus the reference result survives the stronger representation criterion.

## 9. Multi-h ARPL phase grammar

The shared five-case ARPL corpus now has exact neutral word-graph signatures:

| h | common clock | minimal word period | distinct words | collision probability | effective word count |
|---:|---:|---:|---:|---:|---:|
| 6 | 90 | 90 | 34 | 1/27 | 27 |
| 12 | 90 | 90 | 34 | 1/27 | 27 |
| 18 | 180 | 180 | 55 | 427/16200 | 16200/427 |
| 30 | 180 | 180 | 52 | 139/5400 | 5400/139 |
| 42 | 180 | 180 | 26 | 773/16200 | 16200/773 |

The h=6 and h=12 graphs are related by an exact one-tick cyclic time shift. Their node and edge masses therefore coincide.

The remaining cases are not time-shift conjugate to the h=6/12 graph in this corpus. Different signatures here mean different phase-selected ordering grammars under the declared neutral binding, not different physical or biological laws.
