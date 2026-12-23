# Revision history

## Changes since 1.0.0

- The [exposition guide](skills/mathematical-exposition/references/reading-an-estimate.md#where-does-the-exponent-end) compares a displayed formula with the one a reader copies. Two tests for the heat equation catch different mistakes in the exponent.
- The [geometry audit](skills/ricci-flow-lean-audit/references/research-lean-correspondence.md#which-contraction-did-lean-bound) compares the trace of a matrix square with the squared norm of a bilinear form. A Lean example shows how symmetry lets us transfer an upper bound and what fails when one entry changes sign.
- The [Ricci flow research guide](skills/ricci-flow-research/references/mathematical-proof-review.md#which-function-inherits-the-maximum) uses distance on a circle to show how a decreasing weight and the sign of a multiplier determine which smooth functions inherit a local maximum.
- The [guide to proving related theorems](skills/prove-theorem-suite/references/statement-audit.md#does-the-equality-case-give-a-maximum) separates an upper bound, an equality criterion and the construction of a maximizer. Three Lean proofs treat the distance to the nearer endpoint of an integer interval.
- A [proof review exercise](skills/mathematical-proof-review/references/rounded-difference.md) gives two pairs of numbers that round to the same hundredths. Their differences fall on opposite sides of the proposed lower bound. The exercise shows which later estimate still follows.
- The [Lean repair guide](skills/ricci-flow-lean-repair/references/lean-error-diagnosis.md#which-results-need-the-new-hypotheses) follows a corrected lemma through a later proof. Lowering a cutoff preserves equality without the new bounds. Raising it can reveal a difference.
- The [Lean search guide](skills/ricci-flow-lean-recon/references/lean-api-search.md#which-list-must-we-recover) shows how asking for just one coordinate weakens a length hypothesis. A library lemma gives one direction of the equivalence. Counting pairs gives the converse.
- The [exposition guide](skills/mathematical-exposition/references/learning-from-readers.md#what-is-under-review) separates a theorem about matrix products from an optional exercise on a proposed shortcut. The exercise shows why the shortcut fails for square matrices and why the theorem itself can fail for rectangular matrices.
- The [geometry guide](skills/ricci-flow-geometry/references/ricci-flow-and-limits.md#can-one-radius-work-for-the-whole-sequence) tests a weighted estimate at a point moving out along a ray. One extra power of decay lets a single radius control the error for the whole sequence.
- The [formalization guide](skills/ricci-flow-blueprint/references/proof-status-and-dependencies.md#what-can-an-empty-axiom-list-leave-to-prove) separates hypotheses supplied by the caller from the axioms Lean reports. Three short proofs show why the first projection is onto and why its right inverse misses a point.
- A [proof review exercise](skills/mathematical-proof-review/references/newton-iteration.md) separates the existence of a unique zero from convergence of Newton’s method. Compare a cubic and a line with the same endpoint values and the same zero.
- The [Ricci flow research guide](skills/ricci-flow-research/references/mathematical-proof-review.md#does-a-unique-subsequential-limit-imply-convergence) gives a sequence of flat tori with just one subsequential limit among Riemannian metrics. The full sequence fails to converge. Keeping the varying circle’s length between two positive constants supplies the missing compactness.
- The [Lean audit guide](skills/audit-lean-theorem-suite/references/witnesses.md#does-the-proof-still-cover-the-revised-statement) follows a theorem as its conclusion changes from injectivity to bijectivity. The [collaborator’s guide](WRITING.md#what-can-the-reader-see-beside-a-result) explains how to show what the linked proof covers and which version of the result an archive date supports.
- The [guide to proving geometric results in Lean](skills/ricci-flow-lean-proving/references/theorem-statement-review.md#which-matrix-are-we-tracing) tests a formula for the Laplacian by doubling one basis vector. A saddle point exposes a sign error that a test at a maximum can miss.
- The [geometry audit](skills/ricci-flow-lean-audit/references/research-lean-correspondence.md#which-variations-did-the-proof-test) shows when two coordinate derivatives suffice to prove stationarity. A continuous function varies along the diagonal despite vanishing on both axes. The same example explains why a zero value of Mathlib’s `fderiv` needs a differentiability check.
- The [exposition guide](skills/mathematical-exposition/references/reading-an-estimate.md#which-step-did-lean-check) shows where to link a Lean proof of uniqueness. Removing one endpoint preserves the distance estimate and eliminates the fixed point. The example separates the implication checked in Lean from the existence argument in the text.
- The [Lean repair guide](skills/ricci-flow-lean-repair/references/proof-state-methods.md#does-the-formula-depend-on-the-representative) tests a rewrite on two Lean versions. Translating two points on a line preserves their signed displacement and changes their individual coordinates. The example shows when expanding a goal helps and when the formula itself fails.
- A [proof review example](skills/mathematical-proof-review/references/changing-weights.md) compares two ways to change the weights in an average. It shows how to use a mean square bound and why agreement in the limit on every event can still leave an error of one.
- The [guide to proving related theorems](skills/prove-theorem-suite/references/statement-audit.md#what-survives-when-we-add-the-equations) follows the number of people in two rooms. Two short Lean proofs separate the formula for the total change from the condition for conservation.
- The [geometry guide](skills/ricci-flow-geometry/references/geometric-conventions.md#which-curves-may-join-the-points) computes the distance across a slit in the plane. Shrinking the slit to a single missing point shows why equality of distances alone does not give a minimizing curve.
- The [Lean search guide](skills/ricci-flow-lean-recon/references/lean-api-search.md#when-does-the-application-supply-the-hypothesis) compares two cancellation lemmas. A short proof shows how choosing the threshold supplies the missing hypothesis. A varying parameter shows why the same choice can fail.
- The [maximum principle example](skills/mathematical-exposition/references/maximum-principle.md#why-hold-the-point-fixed) explains why the proof holds one point fixed. Two smooth functions on the circle satisfy the same strict heat inequality. Only one has a differentiable spatial maximum throughout the time interval.
- The [Ricci flow research guide](skills/ricci-flow-research/references/mathematical-proof-review.md#does-the-equation-force-radial-symmetry) uses $u(x,y)=x^2$ to test a claim of radial symmetry. The calculation distinguishes the data needed for symmetry from those sufficient for a uniform bound.
- The [formalization guide](skills/ricci-flow-blueprint/references/theorem-card-schema.md#the-derivative-at-the-initial-time) tests whether a proposed derivative depends on values outside the given time interval. Two extensions have the same right derivative at the initial time. Only one has a two-sided derivative there. At an interior point every extension gives the same derivative.
- The [proof review example](skills/mathematical-proof-review/references/holder-seminorm.md) tests a limit at pairs of points that move with the index. Two sequences have matching maxima, but only one tends to zero in the Hölder seminorm of exponent $1/2$. The calculation shows which weaker conclusion still follows.
- The [geometry skill](skills/ricci-flow-geometry/SKILL.md) now derives the scaling of the Ricci tensor and its norm. A worked time change shows when a rescaled flow is missing the initial time required by an estimate.
- The [Lean audit](skills/audit-lean-theorem-suite/references/witnesses.md) compares separate zeros with a common zero and gives a Lean proof of the implication used to recover a common witness. The [geometry audit](skills/ricci-flow-lean-audit/references/public-api-review.md) tests whether two estimates still hold at the smaller of two radii.
- The [writing guide](WRITING.md) now specifies an interior spatial maximum. A boundary maximum on an interval shows why the qualification matters.

## 1.0.0 · First public release

The [guide](USAGE.md) covers reading, installing, trying and updating a skill. The release contains eleven skills, the DG Stacks writing kit and a Lean example. Each archive includes the acknowledgments and MIT License.

### Learning from readers

- Added [a way to learn from a reader’s question](skills/mathematical-exposition/references/learning-from-readers.md) and [two worked estimates](skills/mathematical-exposition/references/reading-an-estimate.md). They distinguish exact cancellation from an inequality and explain what is fixed in a linear equation with time-dependent coefficients.
- Extended the review checklist to test claims about equality separately from a sign estimate.
- Added [privacy checks](USAGE.md) for downloads, staged files and Git history. The tests use invented data and report the kind of issue without printing the matched text.

### How the collection began

- Prepared a [writing guide](WRITING.md) for DG Stacks collaborators and two skills for exposition and proof review.
- Adapted the early general Lean skills and seven Ricci flow workflows for use outside the original projects. Each skill includes the references it needs.
- Added a worked maximum principle, a counterexample illustrating dependence of a bound on an index, and a short Lean example.
- Added checks and a way to build the writing kit, individual skills and the full collection from the same sources.

The [acknowledgments](CREDITS.md) describe the origins of this edition. Future entries should identify the affected passage or skill, the reason for a change, and the example or check used to verify it.
