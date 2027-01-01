---
name: mathematical-exposition
description: "Write, revise or review a mathematical passage for a student working alone. Use for proofs, motivation, calculations, notation, theorem statements, figures, GAT Stacks lessons and explanations of formal results."
---

# Writing mathematics for a reader working alone

Read [Let the mathematics speak for itself](references/manifesto.md) and [Taking care of the mathematics](references/stewardship.md). Keep the author’s voice, notation and intended level. For comments, locate the first difficulty and suggest the smallest useful repair. Edit only when asked.

For **The Geometry, Analysis, and Topology Stacks Project** (**GAT Stacks**), read and apply the [GAT Stacks house style for readings and Lean entries](references/gat-stacks.md). Use the current name in new work. Preserve earlier citations, links, passage identifiers, dated editions and authorship credits.

In GAT Stacks, practice **generous attribution**. Name the people whose work a result builds on, explain what they contributed and follow adaptations to the original work.

## Before the first sentence

Identify the question, reader and prerequisites. Give the object and its defining equation promptly. State hypotheses beside the conclusion. Preserve the scope of the claim, including dependence on constants, exceptional sets and endpoint conventions. Flag and justify any change to the mathematics.

Could a student copy the theorem alone into a notebook? In a theorem box, keep the title, hypotheses and full conclusion together. Put commentary, examples and folded explanations outside. Give the statement and the proof separate stable destinations and link them.

Prefer headings that name a result, construction or obstacle. Save questions for places where the reader has a real chance to predict, calculate or investigate.

## Let the reader find the idea

Work back from the desired conclusion. Try the familiar argument far enough to expose the obstruction. Which term has the wrong sign? Which estimate is missing? Leave a choice open until the mathematics suggests it, then prove that it works. A possible discovery is distinct from a historical claim.

Explain why an example is worth studying. What does it make accessible? What part of the method survives a change of setting? In [choosing a time weight](references/reading-an-estimate.md#choosing-a-time-weight), the initial data determine one condition and the unwanted term determines another.

## At the difficult step

Read with the details closed. Keep the decisive idea and calculation visible. Name the quantity, direction of the bound and range of validity. Describe an unfamiliar construction before naming it. When choosing notation, keep expressions like $|\nabla u|^2$ visible if a letter merely saves space. Name a combination that the argument uses as a unit.

Show the substitution, contraction or inequality. Say what stays fixed. In a short summary, trade a promise to explain later for the one line that connects the hypothesis to the goal. For “by continuity,” write down what tends to what. For an estimate, show how the error you control bounds the error you need.

After an important display, explain what follows, why it suffices and what remains. Distinguish alternatives from steps needed together. For a cited result, state the part used, check the relevant hypotheses and link to the exact passage of an accessible proof.

Consult a worked example when the issue arises.

- [Maximum principles](references/maximum-principle.md) — hold the point fixed when differentiating, check the sign before replacing a coefficient and compare two arbitrary times before claiming monotonicity.
- [Reading an estimate](references/reading-an-estimate.md) — distinguish cancellation from a one-sided bound, identify the unknown in a linear equation and check what a copied formula says.
- [Exceptional sets](references/learning-from-readers.md#can-we-choose-the-time-after-the-point) — can the exceptional set depend on the variable chosen next?
- [A proposed proof](references/learning-from-readers.md#what-is-under-review) — identify what is under review and which later conclusions need it. Can readers skip it?
- [A Lean link](references/reading-an-estimate.md#which-step-did-lean-check) — name the exact inference, inputs and remaining work. Can the lemma hold while the larger claim fails?

## On the last reading

- **Text and formulas alone.** Cover the decisive choice. Does the preceding argument suggest it? Read on with a pencil. Supply the first missing explanation. Identify a gap or false assertion explicitly. Credit the argument and any correction.
- **Figures and captions alone.** Can the reader identify the symbols, what to compare, what moves, what stays fixed and what the picture explains? In a proof chart, check each arrow. Distinguish an illustration or numerical observation from a proof.
- **Direct entry.** Begin at the linked proof. Restore enough notation and hypotheses to follow the first inference. Place longer calculations at their point of use. Preserve existing links. When formulas can be copied, compare the copy with the display, especially exponents, fractions and sums.

When asked to learn from feedback, [distill the reader’s question](references/learning-from-readers.md). Try a fresh example and a case where the advice would mislead. Respect the intended scope and keep the discussion private.
