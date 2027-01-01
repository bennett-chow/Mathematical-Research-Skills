---
name: ricci-flow-lean-proving
description: "Implement a Ricci flow theorem in Lean while keeping the geometric hypotheses, conventions, time range and conclusion faithful to the intended statement."
---

# Proving a geometric result in Lean

Compare the source statement with its proposed type, including the metric used for distances and norms, the sign of curvature, boundary assumptions and time endpoints. Read [checking a statement](references/theorem-statement-review.md) before settling the type. If the statement appears false, give the obstruction and explain which part of the argument it affects.

Search the pinned checkout for existing representations, formulas and theorems. Prove reusable facts at the level of generality they need. For instance, separate a pointwise tensor identity from the flow equation that supplies one of its terms. Give each public lemma a standard mathematical name. Keep a helper local when it only rearranges this proof.

If a trace formula is meant to hold in any basis, try doubling one basis vector while keeping the metric fixed. [A Hessian on the plane](references/theorem-statement-review.md#which-matrix-are-we-tracing) shows why checking the sign at a maximum can fail to detect an omitted inverse metric.

When a point moves with time, write out the function passed to the derivative in Lean. [A translation on the line](references/theorem-statement-review.md#is-the-point-fixed-or-the-label) shows how holding a label fixed can change the derivative even when the values agree at the time in question.

When extending an estimate to the final time, check that the function is defined there and that earlier times approach it. [Which direction of semicontinuity suffices](references/theorem-statement-review.md#does-the-upper-bound-hold-at-the-final-time)? Does a strict inequality survive?

Try the crucial geometric implication early. Show that its witnesses have the required relation to the given metric or flow. Verify that the intended lemma actually fits the next step. A missing library lemma is a remaining task. Do not weaken the conclusion or assume it to make the file compile.

To transfer a bound between metrics, start with a point in the ball where you need the bound. Can you [apply the distance comparison at that point](references/lean-verification.md#on-which-ball-is-the-comparison-known)?

Use [the verification guide](references/lean-verification.md) after the last edit. Rebuild affected modules, check the actual type and inspect all axioms used through dependencies. Compare the final theorem with the source again. Report precisely which analytic or geometric inputs remain assumptions and which conclusions Lean has established.

## Generous attribution

When adapting a geometric argument, credit the mathematical source, the original Lean authors and the people who ported the code. Give the declaration and revision. Explain what you reused and what you supplied, for instance a new proof of the endpoint case. Keep a short credit beside the result and fuller details in the project’s acknowledgments.

Thank library communities and name contributors whose specific work you used. Preserve notices and licenses. A repository owner, copied header or commit alone cannot establish authorship. Check the original sources and flag uncertain roles for confirmation.
