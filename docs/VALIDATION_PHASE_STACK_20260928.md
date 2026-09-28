# BIONTOLOGY Phase Stack Validation Receipt — 2026-09-28

Repository: AdrianLipa90/BIONTOLOGY
Branch: feat/relational-phase-core-v0.2

## Scope

This receipt validates the current incremental phase/control stack:

- relational phase primitives used by the current branch;
- matched-multiset phase word control;
- versioned On-Primes ARPL record ingestion;
- canonical cross-repository ARPL fixture;
- ARPL observation to matched operator-order pipeline;
- exhaustive matched-permutation experiment harness;
- chromosome D/I/T/R phase controller;
- exhaustive 24-permutation chromosome matched null.

It is an incremental validation receipt, not a claim that every historical repository test was rerun in this pass.

## Independent local reconstruction

A writable validation tree was reconstructed from the current branch modules and the preserved earlier v0.2 validation snapshot.

Executed with the current Python runtime:

python -m pytest -q ...

Result:

\[
\boxed{
18\text{ passed},\quad0\text{ failed}
}
\]

Elapsed pytest time reported by the runner:

0.12 s

## Compile smoke

Command:

python -m compileall -q src tests

Result:

\[
\boxed{\text{PASS}}
\]

The Python startup emitted an unrelated artifact-tool spreadsheet warmup warning. The compile process returned exit code 0 and no BIONTOLOGY compile error.

## Cross-repository bridge checks covered

The local validation includes:

- canonical schema version acceptance;
- exact rational weights \(2,4/3,8/7\);
- common clock tower \(2\to6\to30\);
- branching \(2,3,5\);
- hit vectors
  \[
  r=1:(1,1,0),\qquad r=2:(0,0,1);
  \]
- noncanonical exported phase rejection;
- end-to-end ARPL observation \(r=2\) selecting
  \[
  P11\to P7\to P5
  \]
  against the matched identity-order control.

## Falsification checks covered

For the three-operator reference experiment:

- all \(3!=6\) matched permutations are evaluated;
- phase order is not automatically optimal;
- metric-direction sensitivity is exposed.

For the chromosome D/I/T/R reference experiment:

- all \(4!=24\) matched permutations are evaluated;
- 18 distinct structural outcomes occur;
- phase-selected word is
  \[
  R,T,D,I;
  \]
- segment-count maximize:
  0 controls better, 11 equal, 12 worse;
- segment-count minimize:
  12 controls better, 11 equal, 0 worse;
- phase is not a unique optimum.

## GitHub Actions boundary

GitHub creates the 3.11/3.12/3.13 matrix jobs for the branch, but current jobs terminate before any workflow step executes.

Observed job state:

- workflow conclusion: failure;
- steps array: empty;
- checkout/install/test: NOT EXECUTED.

Therefore:

LOCAL_INCREMENTAL_TESTS = PASS
LOCAL_COMPILE_SMOKE = PASS
GITHUB_ACTIONS_EXECUTION = STARTUP-BLOCKED
GITHUB_CI_PASS = NOT CLAIMED

## Epistemic boundary

This validates software contracts and the declared synthetic fixtures.

It does not establish:

- biological utility of the chromosome toy model;
- universal phase-order utility;
- a physical phase mechanism;
- all-channel On-Primes/BIONTOLOGY equivalence.
