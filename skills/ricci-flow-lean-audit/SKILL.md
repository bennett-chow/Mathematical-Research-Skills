---
name: ricci-flow-lean-audit
description: "Compare geometric research claims with Lean declarations, proofs and dependencies. Use to audit correspondence, mathematical assumptions and build evidence in a Ricci flow project."
---

# Checking a geometric theorem in Lean

Identify the exact source passage, the intended theorem and the Lean revision under review. If asked to review, leave the files unchanged. State whether you wrote the proof or are conducting an independent review.

## Does the type say what the author claims?

Use the [comparison table](references/research-lean-correspondence.md). Place implicit assumptions beside explicit ones. Compare dimension, boundary conditions, sign conventions, metrics, normalization, time range and quantifiers. Expand a definition where it hides a geometric condition. Test whether constant, empty or arbitrary objects would satisfy the formal conclusion while missing an intended condition.

Check whether a witness can depend on the points already chosen. Does the Lean hypothesis require [one center for every pair](references/research-lean-correspondence.md#can-the-intermediate-point-depend-on-the-endpoints)?

For a stationarity claim, identify which curves the declaration allows. If the proof tests only a few velocities, what justifies passing to all admissible variations? See [the two axes and the diagonal](references/research-lean-correspondence.md#which-variations-did-the-proof-test).

For a tensor estimate, expand both contractions in the same frame. If an index pair is reversed, does symmetry justify the change, or does the proof need a separate estimate? Check [the direction of the bound](references/research-lean-correspondence.md#which-contraction-did-lean-bound) on a matrix with unequal mixed entries.

When a proof shrinks a ball, check which estimates persist by inclusion. For a lower bound on mass, look for [the comparison between the two radii](references/public-api-review.md#does-a-lower-bound-proportional-to-the-radius-persist) and check whether Lean proves it or takes it as a hypothesis.

If later arguments need a particular map, check the equation identifying it in the conclusion. Use [checking public declarations](references/public-api-review.md) for related maps, compositions, natural hypotheses and naming questions. Record the first place where a difference matters.

## What was checked?

Use the [verification checklist](references/acceptance-gate.md) for a full audit. Inspect proof dependencies, including imported assumptions, separately from the module imports. Check the requested builds, declaration types, axiom lists and applicable linters on the same revision. A proof with a delegated analytic estimate establishes the conclusion under that estimate.

Report the mathematical correspondence, remaining assumptions, scope of verification and any project requirements that failed. Distinguish a false assertion, a missing proof and an unavailable check. After an authorized repair, rerun the affected checks on the changed source.

## Generous attribution

For a geometric claim, compare the credits in the source text, the Lean statement and the earlier code. Identify which proof, port or geometric construction each person supplied. Trace adaptations to the original revision. Report omissions separately from statement fidelity and mechanical verification. In review mode, report without editing.

Thank library communities and name contributors whose specific work you used. Preserve notices and licenses. A repository owner, copied header or commit alone cannot establish authorship. Check the original sources and flag uncertain roles for confirmation.
