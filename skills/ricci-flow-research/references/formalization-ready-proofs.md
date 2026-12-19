# Lean-ready mathematical prose

Lean-ready prose makes logical data recoverable without making the book read like a tactic trace.

## Statements

- Introduce every ambient type or space before its dependent objects.
- State all hypotheses in the order their dependent types require.
- Give each map its source and target and each function its domain.
- State time intervals and endpoint behavior explicitly.
- Replace overloaded adjectives with predicates: compact, complete, proper, minimizing, unit speed,
  orientation preserving, jointly smooth, or locally finite.
- Distinguish pointwise, uniform, almost-everywhere, integrated, and distributional conclusions.
- For an existential conclusion, state the equations that tie the witness to the input.
- Separate the classical theorem from a stronger construction theorem that returns proof data.

## Proof structure

1. Fix the objects and repeat the active hypotheses needed in the step.
2. Construct witnesses explicitly before proving their properties.
3. State intermediate lemmas at the weakest natural level and say where they are used.
4. When invoking a lemma, match each hypothesis rather than saying only “apply the theorem.”
5. Give equations with typed compositions in a fixed direction.
6. Treat branches and degeneracies explicitly; do not bury them in “without loss of generality.”
7. For contradiction, state the assumed negation and the exact incompatible conclusions.
8. Close each lemma with the conclusion it promised, not a stronger informal summary.

Avoid ambiguous pronouns, reused symbols with different types, implicit changes of metric, and phrases
that conceal a new choice. If a construction depends on a point, time, scale, chart, subsequence, or
orientation, show that dependence in the notation or sentence.

## Dependency handoff

For a substantial result, list natural proof units in dependency order. For each unit state:

- its mathematical input and output;
- whether it is proved here or delegated;
- the canonical witness or map available to later proofs;
- edge cases and convention choices;
- the highest-risk formalization step.

Use stable semantic identifiers when the project already has them. Do not guess Lean declaration names
or assign build status in this prose stage.

## Geometric proof pitfalls

- Treating compactness as connectedness or nonemptiness.
- Treating a `proof_wanted` specification as a theorem.
- Replacing a same-carrier smoothability statement by an unrelated existential manifold.
- Losing one-sided time derivatives at an included endpoint.
- Using a distance function smoothly across its cut locus.
- Replacing an almost-everywhere Jacobian statement with a pointwise one.
- Identifying a soul normal-bundle diffeomorphism with the exponential map.
- Omitting positive-curvature perimeter restrictions in spherical comparison.
- Moving between topological, PL, and smooth categories without a named bridge.
