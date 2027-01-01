---
name: prove-theorem-suite
description: "Plan and prove a family of related Lean theorems in any mathematical subject. Use when several public results depend on common lemmas or a shared construction."
---

# Proving related theorems in Lean

List the main results by their usual mathematical names. Give the hypotheses, quantifier order, conclusion and useful special cases of each. Use the [statement checklist](references/statement-audit.md) before starting a long proof and whenever a change alters the statement.

## Find the shared mathematics

- Draw the dependencies between assertions. If two proofs use the same idea, compare the exact types to see whether one lemma serves both. Check the logical dependencies separately from file imports.
- Look for existing declarations by type and by standard names in the actual project. Check their statements, assumptions and axioms. Keep general lemmas near the mathematics they concern. Derive the special cases from them.
- Test the most uncertain implication early. A failed proof attempt may indicate a missing lemma, an unsuitable representation or a false claim. A counterexample settles the last question. Say explicitly when only a special case survives.

## Work from the goal and verify from the lemmas

Write down exactly what each application needs. Check the type of every intermediate lemma before building the next step on it. When a construction supplies a specific map, expose the equation a later reader needs to identify it. Keep proof-specific rearrangements local.

When an induction step stalls, work back from the next case. Can you [prove a missing inequality together with the desired one](references/statement-audit.md#which-inequalities-should-we-prove-together)? Check the stronger base case against the original assumptions.

For a function defined by cases, check [where the formulas agree and which points they cover](references/statement-audit.md#when-do-two-formulas-define-one-function). Separate existence and uniqueness from any claim of smoothness.

When several local identities imply a global formula, [write out the sum](references/statement-audit.md#what-survives-when-we-add-the-equations). Check that the terms you cancel refer to the same quantity. State what remains before imposing any boundary condition.

For a claimed maximum, prove the upper bound and exhibit an admissible point attaining it. An equality criterion may have no solution in the stated domain. Compare [two intervals of integers](references/statement-audit.md#does-the-equality-case-give-a-maximum).

Use the project toolchain. Build the changed modules and affected dependents, run the required checks and inspect each final type and its transitive axioms. A proof over an unfinished lemma remains conditional. Do not introduce placeholders or assume the conclusion to close an obligation.

Give the evidence for each requested theorem, including what remains open. Preserve the scope of the assignment. A request for a plan calls for the mathematical dependencies and risks only.

## Generous attribution

Credit the mathematical argument and its Lean formalization separately. For each substantial reuse, give the contributor, the step and the original declaration and revision where available. If you adapt a port, credit both the original authors and the people who made the port. Keep this credit beside the result and in the project acknowledgments.

Thank library communities and name contributors whose specific work you used. Preserve notices and licenses. A repository owner, copied header or commit alone cannot establish authorship. Check the original sources and flag uncertain roles for confirmation.

---

We thank our teammate **Ziyang Qin** for the early Lean skills from which we adapted this guide. The editors take responsibility for this revision and any errors.
