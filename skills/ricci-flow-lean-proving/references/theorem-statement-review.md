# Checking a geometric theorem

Use these questions when proposing a statement and when its hypotheses, domain or conclusion change.

## Binders and dependencies

- If a hypothesis already supplies the conclusion, check whether the theorem still makes the intended assertion.
- Data that mathematics should construct must not become an unconstrained caller input.
- Check quantifier order, especially point-dependent versus uniform witnesses.
- Remove unused assumptions and typeclasses unless they are semantically part of the theorem.
- Check whether the choice of chart, cutoff or subsequence is needed in the statement or only in the proof.
- Classify every binder as primary input, stable public dependency, derived fact, or proof scaffolding.

## Witnesses and non-vacuity

- State the equation that relates each constructed object to the input data.
- Try identity, constant, zero, empty, arbitrary, and projection witnesses.
- For relative or inverse structures, constrain both canonical sides and expose required commuting laws.
- Inspect the final constructor or existential package: facts proved privately vanish if absent from the
  public type.

Audit compatibility conditions jointly: individually satisfiable conjuncts may together require an impossible witness. Distinguish a summed or whole-object cancellation from stronger componentwise assertions.

## Strength and domains

- Do not replace integrated by pointwise, joint by separate, or non-strict by strict claims.
- Check whether constants are pointwise, local-uniform, global-uniform, order-dependent, or dimensional.
- Check signs, units, scaling, zero cases, and low-dimensional cases.
- Keep conclusion domains inside domains controlled by the hypotheses.
- One-sided time intervals do not give two-sided endpoint derivatives.
- Separate continuity is not joint continuity; pointwise estimates are not automatically uniform.
- Finite regularity does not imply all-order regularity without a smoothing theorem.

## Natural API

- Use canonical existing objects unless a wrapper supplies genuine stable structure.
- Bundle continuity, smoothness, embeddings, equivalences, or maps when later proofs need their laws.
- Put a reusable fact at its lowest natural mathematical layer, not merely its first use site.
- Keep one-proof helpers private.
- Ensure words such as `global`, `uniform`, `canonical`, `relative`, `embedding`, and `diffeomorph` are
  witnessed by the type.
- State a useful construction separately and derive the classical theorem as a corollary.

## Geometry-specific checks

- Do not treat raw coordinates in a moving chart as an intrinsic field.
- Make metric, connection, measure, and time dependence explicit.
- Distinguish geodesic, unit-speed, and minimizing hypotheses.
- State cut-locus, exceptional-set, endpoint, boundary, and completeness conditions.
- Do not cross topological, PL, smooth, and Riemannian categories without a named bridge.

## Evidence limits

A theorem name, source hit, numerical example, compiled parent, or clean axiom list cannot by itself
establish the intended statement. Attempt the proof and compare the exact elaborated type to the approved
mathematics.
