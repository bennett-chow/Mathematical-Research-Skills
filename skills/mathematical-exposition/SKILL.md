---
name: mathematical-exposition
description: "Write, revise or review a mathematical passage in clear, standard language for a student working alone. Use for GAT Stacks lessons, proofs, exercises, captions and explanations of formal results."
---

# Writing mathematics for a reader working alone

Read [Let the mathematics speak for itself](references/manifesto.md) and [Taking care of the mathematics](references/stewardship.md). Keep the author’s voice, notation and intended level. A request for comments calls for a precise suggestion at the point of difficulty. Edit the text only when asked.

For **The Geometry, Analysis, and Topology Stacks Project** (**GAT Stacks**), use the current name in new work. Preserve earlier citations, links, passage identifiers, dated editions and authorship credits.

## Before the first sentence

Identify the question, the intended reader and the prerequisites the author can assume. State the mathematical object, its defining equation and the hypotheses beside the result. Preserve the scope of the claim, including dependence on constants, exceptional sets and endpoint conventions. If a revision would change the mathematics, point out the issue and justify any proposed change.

When a result holds almost everywhere, say which variables the exceptional set can depend on. If the next line sets $t=x$, [can we choose the time after the point?](references/learning-from-readers.md#can-we-choose-the-time-after-the-point)

When a lesson includes a proposed proof, say up front what is under review. Can a student skip that section and still justify every result used later? Link each established theorem to its proof. If a later conclusion needs an unproved step, state that dependence beside the conclusion. See [a theorem and a proposed shortcut](references/learning-from-readers.md#what-is-under-review).

## At the difficult step

Read the passage with all links closed. When you see “the estimate,” write down which quantity it bounds, in which direction and on which set. Name a quantity when you introduce its symbol. Introduce unfamiliar language by describing the construction first.

Write the substitution, contraction or inequality the reader would have to reconstruct. Say what is fixed and which terms cancel. If a cited result does the work, give its relevant assertion and check the hypothesis that is easy to miss. Prefer a precise reference to an accessible proof. See [a maximum principle, before and after revision](references/maximum-principle.md).

When replacing one factor in a product by an upper bound, check the sign of the other factor where the estimate is used. In [a maximum principle with a variable coefficient](references/maximum-principle.md#which-bound-on-the-coefficient-do-we-use), the rescaled function may change sign. Explain why it is positive at the maximum used in the contradiction.

When a proof claims monotonicity, name the quantity and compare its values at two arbitrary times. If the estimate starts at time zero, [check whether it still applies from a later time](references/maximum-principle.md#which-maximum-is-nonincreasing).

When a proof differentiates in time at a spatial maximum, say whether it differentiates the function at a fixed point or the maximum value as a function of time. [Two examples on the circle](references/maximum-principle.md#why-hold-the-point-fixed) show when the distinction matters.

After an important display, say what it establishes. Check whether the proof uses an identity or a one-sided bound. If the coefficients vary, identify the unknown and what is held fixed when describing a linear equation. See [what the estimate proves](references/reading-an-estimate.md).

When linking a Lean proof, name the exact inference at the link. Which hypotheses does the surrounding argument supply? Try changing the example so that the lemma still applies but the larger claim fails. See [what survives when we remove a fixed point](references/reading-an-estimate.md#which-step-did-lean-check).

## Learning from feedback

When asked to learn a writing preference from a discussion, [distill the reader's question](references/learning-from-readers.md). Try the proposed advice on a fresh example and on a case where it would mislead. Keep the preference within the scope the author intended. Preserve the privacy of the discussion.

## On the last reading

- Can the reader see the main idea and the decisive computation without opening another page? Place longer calculations beside their first use. In a linked text, give frequently used statements and their proofs stable destinations. Preserve existing links.
- Read the proof from its own heading. Recall enough notation there for a reader arriving directly. If a figure moves, say which quantities change and which stay fixed.
- If readers can copy a formula or read an alternative version, compare it with the displayed mathematics. Check the scope of fractions, exponents and sums. Try [a value that distinguishes two readings](references/reading-an-estimate.md#where-does-the-exponent-end).
- Distinguish a missing explanation, a gap and a false assertion. Give credit for the argument and for any correction. Say exactly what a formal verification covers.
- Read once more with a pencil. At the first unsupported inference, supply the smallest explanation that lets the reader continue.
