---
name: ricci-flow-lean-repair
description: "Diagnose or repair a localized failing Lean proof, import, coercion or typeclass inference in a geometric development while preserving the intended statement."
---

# Repairing a Lean proof

Start with the existing declaration, intended mathematical assertion, imports, project toolchain and first failing command. Reproduce the error in the smallest relevant target. Preserve unrelated edits. In a diagnosis-only request, explain the repair without editing.

Use [diagnosing the first error](references/lean-error-diagnosis.md) to separate a missing import, a type mismatch, a failing tactic and a mathematical problem. Inspect the actual types and local hypotheses. When the displayed goal conceals a coercion or instance, use the [proof state guide](references/proof-state-methods.md) in a temporary probe.

If a rewrite changes a point, [check which objects have types that depend on that point](references/proof-state-methods.md#why-does-rewriting-the-base-point-fail). Is the proof using equality of points or a map between their tangent spaces?

If a rewrite moves a conversion across subtraction, [check which type Lean subtracts in](references/lean-error-diagnosis.md#when-does-subtraction-happen). Test a decrease as well as an increase.

If an equality proof fails after a structure changes, [compare the fields and the type of its equality lemma](references/proof-state-methods.md#why-did-the-coordinate-proof-stop-working). A new field may require another hypothesis.

If a rewrite fails while defining a function on a quotient, [compare two representatives](references/proof-state-methods.md#does-the-formula-depend-on-the-representative). A function application can hide the term you need. Different values on equivalent inputs disprove the proposed formula.

Prefer a proof that preserves the statement. If a genuinely missing lemma is needed, state it at the natural level and test the application. If a changed sign or domain makes the goal false, show the discrepancy and explain the mathematical choice before changing the target. Never hide the error with an extra axiom or a suppressed diagnostic.

When a corrected lemma needs a new hypothesis, check each use before passing that hypothesis on. Can you prove the later result directly under its original assumptions? See [a proof that survives a change of cutoff](references/lean-error-diagnosis.md#which-results-need-the-new-hypotheses).

After a repair, rerun the original failing command, test the affected uses and check the theorem's type and axioms again. Report the original cause, why the repair works and what you verified in the actual checkout.

## Generous attribution

When replacing an estimate or changing an import, retain the original proof credits. Identify the source revision and author of any replacement argument. Explain what was adapted and who made the repair. In diagnosis mode, report the credit with the proposed repair.

Thank library communities and name contributors whose specific work you used. Preserve notices and licenses. A repository owner, copied header or commit alone cannot establish authorship. Check the original sources and flag uncertain roles for confirmation.
