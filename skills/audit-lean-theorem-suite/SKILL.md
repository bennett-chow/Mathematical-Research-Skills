---
name: audit-lean-theorem-suite
description: "Review a family of Lean results in any subject against the intended mathematical statements. Check for missing conditions, unconstrained witnesses, proof dependencies and unsupported completion claims."
---

# Auditing a family of Lean theorems

Establish the exact intended results and the source revision. Read the final Lean types, including implicit parameters and typeclass assumptions. For a review alone, make no changes to the project.

## Is this the intended theorem?

1. Translate each type into ordinary mathematics before reading the proof. Which hypotheses are supplied? Which quantities must be produced? Which equations and regularity properties are in the conclusion?
2. Compare the translation with the requested result. Use the [tests for witnesses and hypotheses](references/witnesses.md) to try a constant, identity or unrelated witness. If two properties must hold together, does the statement give a single witness for both? Does a structure field already supply the conclusion?
3. Read the proof. If the construction uses the right object, make sure the final statement lets the next theorem recover the relevant property. Check that each advertised specialization actually follows.

If a proposed witness fails, [check what choices remain](references/witnesses.md#does-the-failure-of-one-map-rule-out-every-map). To disprove existence, the argument must rule out every allowed choice.

For a restricted existence claim, try a witness outside the required set. Does the proof have to establish membership, or can it [assume the witness satisfies the restriction](references/witnesses.md#must-the-witness-be-positive)?

When a hypothesis compares two inputs, try setting them equal. Can you [satisfy the hypotheses together](references/witnesses.md#can-any-function-meet-the-hypothesis), or do they already imply `False`?

When a statement has changed, check which parts the linked declaration still proves. See [from injectivity to bijectivity](references/witnesses.md#does-the-proof-still-cover-the-revised-statement).

## What supports the proof?

Inspect the full dependency chain for unfinished steps. In the pinned toolchain use `#check` or `#print` to recover the declaration and `#print axioms` to inspect transitive axioms. Flag `sorryAx` and explain any assumptions outside the project's trust policy. Check changed modules, affected dependents, required builds and linters. Report missing evidence and diagnostic output accurately. A failure of a style check says nothing by itself about the truth of a theorem.

For each issue give the declaration, precise mismatch, consequence and smallest repair you can justify. Recheck old findings against the final revision. State separately whether each intended result is expressed, whether its proof has the stated dependencies and whether the repository checks passed. Describe a self-review as such.

## Generous attribution

Check the credits against the proof, its dependencies and their original sources. Distinguish the mathematical author, the Lean formalizer, the person who ported the proof and the library community. Identify the contribution and source revision for a missing credit. Report an attribution issue separately from the mathematical and kernel verdicts. In review mode, report without editing.

Thank library communities and name contributors whose specific work you used. Preserve notices and licenses. A repository owner, copied header or commit alone cannot establish authorship. Check the original sources and flag uncertain roles for confirmation.

---

We thank our teammate **Ziyang Qin** for the early Lean skills from which we adapted this guide. The editors take responsibility for this revision and any errors.
