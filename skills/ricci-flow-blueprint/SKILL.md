---
name: ricci-flow-blueprint
description: "Prepare a precise statement and dependency plan for formalizing a geometric result in Lean. Use to compare the intended mathematics, the proposed Lean type and the evidence already available."
---

# From a mathematical statement to Lean

A theorem card records the mathematical statement, the proposed Lean declaration and what has been checked. Use a short comparison for a single question. For a family of results, read [planning a formalization](references/research-to-lean-blueprint.md).

1. Locate the authoritative statement. Write the hypotheses and conclusion in full. State the convention for curvature, normalization, metric and time range wherever it first matters.
2. Follow the [theorem card guide](references/theorem-card-schema.md) for an agreed statement. List the quantities that can depend on a point, scale or time. Specify which equations connect a witness to the initial data. Label a proposed type explicitly.
3. List the lemmas the mathematical proof uses, the definitions needed to express it in Lean, and the modules that provide them. Check for circular reasoning independently of module imports. If two claims imply each other, [what proves either one in this application](references/proof-status-and-dependencies.md#does-symmetry-put-a-minimizer-on-the-diagonal)? Work on the most doubtful implication early.
4. Compare the resulting Lean type with the source, including implicit arguments. If a library result has weaker conclusions, specify the remaining obligation. Change the target only for a stated mathematical reason and with the author's agreement.

If a lemma gives a value and the next step needs a point, check which part of the conclusion supplies a preimage. See [the maximizing point in a compactness proof](references/theorem-card-schema.md#where-does-the-maximizing-point-come-from).

When the source specifies a function only on a time interval, try changing its values outside that interval. If the proposed statement changes truth value, check which extension it assumes. See [the derivative at the initial time](references/theorem-card-schema.md#the-derivative-at-the-initial-time).

Use the [evidence guide](references/proof-status-and-dependencies.md) when reporting progress. A proposed declaration, a type accepted by Lean, a checked proof and a match with the intended theorem are distinct claims. Record the evidence available for each. Read the hypotheses in the type even when the [axiom list is empty](references/proof-status-and-dependencies.md#what-can-an-empty-axiom-list-leave-to-prove). If an assumption changes, revisit only those statements and proofs that used it.

When the domain changes in a claim of unique solvability, [check existence and uniqueness separately](references/proof-status-and-dependencies.md#what-survives-a-change-of-interval). Does the condition defining a solution depend on the domain?

## Generous attribution

On the theorem card, distinguish the authors of the mathematical result, the argument you plan to follow and any existing Lean implementation. For a proposed reuse, give the contributor, source revision and the step it might supply. Mark the reuse as provisional until the proof uses it.

Thank library communities and name contributors whose specific work you used. Preserve notices and licenses. A repository owner, copied header or commit alone cannot establish authorship. Check the original sources and flag uncertain roles for confirmation.
