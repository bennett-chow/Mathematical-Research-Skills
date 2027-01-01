<a id="writing-for-the-geometry-and-topology-stacks-project-gt-stacks"></a>
<a id="writing-for-the-differential-geometry-stacks-project"></a>

# Writing for The Geometry, Analysis, and Topology Stacks Project (GAT Stacks)

Imagine a graduate student who has the stated prerequisites and a pencil, but no one nearby to ask. Our aim is for that reader to be able to check the proof and use it. Write in your own voice.

Two short readings describe the spirit of the project. [Let the mathematics speak for itself](skills/mathematical-exposition/references/manifesto.md) deals with exposition. [Taking care of the mathematics](skills/mathematical-exposition/references/stewardship.md) deals with evidence, credit and mistakes.

## Generous attribution

Who made this step possible? Name the person and the contribution beside the result. Follow the [house style for subjects](skills/mathematical-subject-organization/references/gat-stacks.md) to keep credits visible when moving a proof. See the [house style for readings](skills/mathematical-exposition/references/gat-stacks.md) for an example of crediting the part of an earlier proof that was adapted.

## When the question concerns a whole subject

Begin with the [organization skill](skills/mathematical-subject-organization/SKILL.md). Read just the major headings and their opening sentences. Can a student tell what the subject studies and choose where to start? Follow one argument down to its prerequisites. Then start in the middle, as a reader arriving from a citation would.

“Definition and examples” once led straight to a calculation for Einstein metrics. Renaming the link would have described the calculation accurately. It would still have left the student looking for an introduction. Compare [the two destinations](skills/mathematical-subject-organization/references/organizing-ricci-flow.md#a-heading-that-exposed-a-missing-reading) and the [GAT Stacks conventions](skills/mathematical-subject-organization/references/gat-stacks.md).

For a discussion, try asking for one choice at a time.

> Use `$mathematical-subject-organization` to help me decide which topics belong at the same level. Begin with the choice that matters most to a first-time reader. Let's discuss it before editing.

## Start with one sentence

> At a maximum, this has the right sign.

At a spatial maximum of which function? Which term has which sign? What convention are we using?

> At an interior spatial maximum of a smooth function $u(\cdot,t)$, the spatial Hessian is negative semidefinite. With $\Delta=\operatorname{div}\nabla$, its trace is $\Delta u\leq 0$.

The word “interior” matters. On $[0,1]$ the function $x\mapsto x^2$ has a maximum at $1$, where its second derivative is $2$. To see why the time derivative needs a separate argument, read [a maximum principle, before and after revision](skills/mathematical-exposition/references/maximum-principle.md).

## What can the reader see beside a result?

Near the start, state the main results with their hypotheses. Give the statement and its proof separate permanent links. Link directly to the proof from the statement. With the details closed, can a reader tell whose result this is, what we prove here and what remains conditional, under review or open? Credit the original theorem and any refinement separately.

For a Lean link, say whether the declaration proves the whole assertion or [one step of the argument](skills/mathematical-exposition/references/reading-an-estimate.md#which-step-did-lean-check). Name that step and any remaining argument. If there is no link, “No Lean proof is linked here” describes the page. Whether someone has formalized the result elsewhere is a separate question.

On GAT Stacks, keep the reading footer. A page may be older than a result it contains. Check that the archived copy includes the exact statement and hypotheses. Beside the result, link the UTC date of that successful site build to the archived passage. Keep the date small, group long lists of dates in an expandable note and date corrections separately. Preserve earlier versions. The date records when readers could see the text. It establishes neither priority nor correctness.

## As you draft

1. **Name the object.** Give the definition and equation the reader needs. For example, if $r$ is the average scalar curvature and $R$ the scalar curvature, introduce $u=R-r$ as the curvature error.
2. **Put the hypotheses beside the result.** What fails if one is dropped? Give a small example. Identify the difficult step early. In a theorem box keep the full statement together and put discussion outside.
3. **Show the decisive line.** Say what varies and what stays fixed. Write the substitution, cancellation or estimate. If the proof bounds an auxiliary quantity, show how this bounds the original one.
4. **Help someone arriving halfway through.** Give the main definition, formula and proof descriptive headings. Preserve permanent links. Leave the main argument visible. Put a longer calculation within reach of the line that uses it. In a caption, tell the reader what to compare.
5. **Give credit where it belongs.** Cite the exact result used. Say who found a correction when known and appropriate. Distinguish a proof, a conjecture and an assumption imported into Lean.

## What did the reader ask?

A question about one line often points to a useful habit. For example, after a displayed inequality, say what has just been bounded. Before saying that two terms cancel, check whether their sum is zero or merely nonpositive. The [worked estimates](skills/mathematical-exposition/references/reading-an-estimate.md) show when that distinction affects the conclusion.

If the student can check a clever choice but cannot see how to find it, cover the choice. What did the preceding argument leave us needing? Try [finding the time weight](skills/mathematical-exposition/references/reading-an-estimate.md#choosing-a-time-weight) before opening the calculation.

When several readers pause at the same step, try [turning the question into a short teaching example](skills/mathematical-exposition/references/learning-from-readers.md). A fresh example can preserve the lesson while keeping the original discussion private.

## Before you send a draft

Read the passage with links closed. Then begin again at the proof heading. Can you identify the function, the domain, the term with a sign, and the hypothesis used at each step? Ask another reader to mark the first line they cannot reproduce. If there is a gap, preserve the question until it is resolved.

Set the prose aside and read the figures and captions alone. Can you tell what to compare and what it teaches? In a proof chart, try explaining each arrow.

## If you use an assistant

Supply your passage, the reader's prerequisites and the [exposition skill](skills/mathematical-exposition/SKILL.md). For a first reading, try this request.

> Read this passage as a graduate student familiar with the stated prerequisites. Quote the first inference you cannot reproduce. Suggest the smallest useful addition in my notation. If a mathematical assumption is missing, say so. Leave the draft unchanged.

When you want a revision, ask for one. For a separate check of the reasoning, use [the proof review skill](skills/mathematical-proof-review/SKILL.md) and compare [a worked review](skills/mathematical-proof-review/references/uniform-bound.md). Verify every mathematical change before accepting it.

[Credits](CREDITS.md) · [Distribution notice](NOTICE.md)
