# BIONTOLOGY Phase Word Graph Validation — 2026-09-28

Repository: AdrianLipa90/BIONTOLOGY
Branch: feat/relational-phase-core-v0.2

## Canonical three-channel graph

Phase channels:

- modulus 2, target 1;
- modulus 3, target 1;
- modulus 5, target 2.

Common phase modulus:

\[
L=30.
\]

Independent exact enumeration of all phase ticks \(r=0,\ldots,29\) gives four operator-occurrence permutations.

Counts:

\[
(0,1,2):9,
\]

\[
(0,2,1):6,
\]

\[
(1,2,0):9,
\]

\[
(2,1,0):6.
\]

Exact node masses:

\[
3/10,\quad1/5,\quad3/10,\quad1/5.
\]

The masses sum to exactly \(1\).

## Transition graph

The cyclic tick-to-tick transition counts sum to exactly \(30\), and the corresponding edge masses sum to exactly \(1\).

Selected independently recomputed edge counts include:

\[
(1,2,0)\to(0,1,2):5,
\]

\[
(0,1,2)\to(1,2,0):5,
\]

\[
(0,1,2)\to(2,1,0):4,
\]

\[
(2,1,0)\to(0,2,1):2.
\]

## Minimal period

The operator-word sequence has no proper divisor period of \(30\).

Therefore:

\[
\boxed{
P_{\rm word}=30.
}
\]

For a one-operator control with phase modulus \(5\), the phase clock remains length \(5\) but the operator permutation is constant, so

\[
P_{\rm word}=1.
\]

This validates observable-dependent phase-clock compression.

## CI boundary

The current GitHub Actions jobs for Python 3.11, 3.12 and 3.13 terminate before any workflow step executes and expose empty step arrays.

Therefore:

GITHUB_ACTIONS_EXECUTION = STARTUP_BLOCKED

No GitHub CI PASS is claimed for this module.

The exact graph identities above were independently recomputed in-session.
