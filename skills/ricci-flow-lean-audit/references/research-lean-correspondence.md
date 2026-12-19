# Research, blueprint, and Lean correspondence

Compare the exact research statement, blueprint when one exists, and elaborated Lean declaration. A paper, note, or approved mathematical statement can supply the research column; do not require a book or a separate blueprint for every task.

## Matrix fields

Compare the main theorem and each essential supporting result in turn.

| Field | Research statement | Blueprint card, if any | Lean declaration |
| --- | --- | --- | --- |
| Carrier/category | | | |
| Dimension/boundary | | | |
| Connected/nonempty | | | |
| Compact/proper/complete | | | |
| Regularity | | | |
| Parameters/domains | | | |
| Quantifier order | | | |
| Conventions/normalization | | | |
| Hypotheses | | | |
| Witnesses/canonical maps | | | |
| Conclusion/laws | | | |
| Edge cases | | | |
| Delegated inputs | | | |

Expand typeclass assumptions and implicit arguments in the Lean column. Record a mismatch even if the
current proof compiles.

## Geometric conventions

When relevant, compare:

- curvature operator and tensor signs, Ricci contraction, Laplacian, Hessian, and mean curvature;
- sectional versus Ricci hypotheses and normalization by dimension;
- metric, distance, connection, norm, and measure at the correct time;
- open/closed balls, real versus extended-valued measures, and radius domains;
- geodesic, unit speed, minimizing, cut-time, and angle conventions;
- metric/geodesic completeness and the actual Hopf--Rinow bridge;
- local, global, pointwise, uniform, support, barrier, weak, and almost-everywhere meanings;
- parabolic scaling and soliton normalization;
- topological, PL, smooth, and Riemannian categories;
- homeomorphism, diffeomorphism, isotopy, covering, quotient, and normal-bundle maps.

## Status integrity

Verify that the ledger's source, proof, statement, build, trust, and correspondence axes match fresh
evidence, and separately verify dependency closure and declared-scope coverage. In particular,
`proof_wanted` and proposed code are not declarations, a source link is not a build, and an elaborated
statement is not a proof.

Correspondence passes only when every material row agrees or an explicit, mathematically justified
translation is recorded.
