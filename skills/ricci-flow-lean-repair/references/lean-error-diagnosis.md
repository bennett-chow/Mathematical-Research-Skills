# Lean diagnostic classes

Classify the first causal failure. Later errors often disappear after it is fixed.

## Syntax or command

Symptoms include parser errors, unexpected tokens, malformed attributes, or unsupported command syntax.
Confirm the pinned Lean version and local syntax. Do not import a module to repair a parser error unless
the syntax is genuinely provided by that module.

## Unknown name or import

The declaration may be absent, renamed, unqualified, not exported, or defined under a narrower import.
Search the exact checkout, inspect its signature, and choose the proper stable import. A similarly named
declaration from another revision is not a repair.

## Elaboration and unification

Expose implicit arguments, coercions, expected types, universe levels, and reducible wrappers. Compare
the elaborated goal with the candidate theorem binder by binder. Avoid random type annotations; add only
ones that resolve a demonstrated ambiguity.

## Typeclass synthesis

Use a local synthesis probe and inspect competing or missing instances. Determine whether the required
instance should follow from existing ambient data, be passed explicitly, or signals the wrong
representation. Avoid globally installing a one-proof instance.

## Definitional equality, rewriting, or simplification

Determine whether the sides are definitionally equal, propositionally equal, equal after unfolding a
stable definition, or merely equivalent. Use targeted rewriting or conversion. Do not expand large
implementation details into public proofs or add global simp lemmas that can loop or rewrite in both
directions.

## Tactic or automation failure

Inspect the actual remaining goal. Automation failure can mean missing local facts, an unsuitable normal
form, a timeout, or a false statement. Reduce the search space and supply the mathematical step rather
than escalating resource limits blindly.

## Mathematical or API failure

The desired lemma may be absent, the proposed adapter may need stronger hypotheses, or the statement may
be false. Test standard models and special cases. Return the issue to blueprint review when the public
contract must change.

## Performance failure

Locate the expensive elaboration or tactic. Prefer smaller lemmas, narrower simp sets, explicit key
arguments, and better imports. Scope any necessary resource option to the smallest command and remove it
if the final proof no longer needs it.
