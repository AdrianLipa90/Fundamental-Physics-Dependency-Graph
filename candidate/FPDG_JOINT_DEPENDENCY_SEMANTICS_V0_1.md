# Joint Dependency / Hyperedge Semantics Candidate v0.1

Status: `NON_FEDERATED_CANDIDATE_ONLY`

The diff-derived audit exposed a structural limitation in the current FPDG representation. The canonical graph and impact traversal are binary-edge based. That is sufficient for ordinary “A is upstream of B” dependencies, but several current source contracts require a stronger statement:

```text
A and B and ... must hold
in the same declared context
under one joint witness
before C is admitted.
```

Multiple independent binary arrows into C do not encode that condition by themselves.

## Existing manual evidence

FPDG already contains an ad-hoc conjunction object: `TIR.SPACETIME.PHYSICAL_REALIZATION_BUNDLE_V02`, whose source interface requires spatial and matching captures to identify the same physical realization and receipt.

The diff sweep found the same dependency shape independently in:

- On-Primes: two separately supported coordinates do not establish synchronized diagonal support;
- Origins-DNA: one declared signal requires all three preregistered contrasts;
- NOEMA memory consolidation: every parent must share context and have an ACCEPTED ACK before one derived semantic envelope is created;
- PNCS: local packet identifiability requires both Jacobian-rank and Fisher-rank conditions against the same cycle rank.

These are not one theorem across domains. They are repeated **dependency semantics**.

## Candidate representation

Prefer an explicit `joint_dependencies` record, compiled if necessary to a synthetic content-addressed AND node:

```text
A ----\
B ----- > AND[A,B,witness,context] -> C
D ----/
```

The AND node must not become satisfied because one member is satisfied. Its witness predicate and context identity are first-class provenance.

## Why this matters

This avoids a subtle false-positive class in cross-repository reasoning: a graph can contain all required pairwise edges while still lacking evidence that the parents coexist in one compatible realization, sample, packet, exponent, generation or preregistered decision state.

No canonical FPDG semantics are changed by this candidate.
