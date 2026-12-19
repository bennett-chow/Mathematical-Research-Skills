# Searching the project and its pinned dependencies

Adapt every command to the repository. Do not assume a Mathlib source layout, Lake target, or tactic is
available until the pinned checkout confirms it.

## Search sequence

1. Read the proposed mathematical contract and list its key types and operations.
2. Search project declarations and imports by several standard names.
3. Search by distinctive type fragments, structures, namespaces, notation definitions, and consumer
   patterns.
4. Inspect nearby source, module documentation, and actual definitions.
5. Compile a minimal local probe that imports the narrow candidate module.
6. Test whether a thin adapter elaborates; do not merely compare printed text.
7. Inspect axioms before treating a theorem as a closed dependency.

Useful local tools may include fast text search, editor declaration search, generated docs for the exact
revision, Lean query commands, and small `example` declarations. Tactic search can suggest a route but is
not a stable public API decision.

## Type-shape checks

Compare:

- implicit versus explicit parameters;
- instance arguments and universe levels;
- bundled versus raw maps;
- equality versus equivalence or iff;
- subtypes, sets, and predicates;
- `Real`, extended nonnegative real, and nonnegative real codomains;
- open versus closed intervals and one-sided endpoints;
- pointwise versus uniform or almost-everywhere statements;
- Riemannian distance versus an ambient metric-space distance;
- exact regularity order and model-with-corners data.

Print enough information to expose coercions and synthesized instances when ambiguity matters. Avoid
making the public API depend on diagnostic pretty-printer output.

## Import analysis

Determine the module that defines the candidate and the weakest practical public import supported by
the repository. A syntactically minimal import is not automatically the best stable import. Check:

- current module layering;
- whether the proposed home imports its consumer;
- transitive imports that hide an accidental dependency;
- namespaces or scoped notation consumers must open;
- whether a general lemma belongs in a lower topic module.

## Candidate record

For each accepted or rejected candidate record:

| Field | Content |
| --- | --- |
| Requested role | Exact mathematical need |
| Classification | exact, adapter, partial, near miss, or absent |
| Qualified name | Exact name or none |
| Elaborated type | Compiler output from the pinned checkout |
| Module/import | Defining module and recommended import |
| Source/revision | Path and Git/toolchain revision |
| Axioms | Fresh footprint when proof status matters |
| Difference | Binder-by-binder mismatch or adapter proof |
| Consumer impact | How the theorem card or module plan changes |

## External sources

Use official Lean, Mathlib, or repository documentation only as navigation when local evidence is
insufficient. Documentation for another revision cannot establish availability in the target checkout.
If network search is used, link the exact primary source and label any inference.
