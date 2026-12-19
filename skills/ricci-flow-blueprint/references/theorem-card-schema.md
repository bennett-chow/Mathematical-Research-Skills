# Recording the statement of a theorem

A theorem card lets a mathematician and a formalizer check that they are working on the same claim. Match the conventions of an existing project. For a single result the following questions may be enough.

| Question | What to record |
| --- | --- |
| Where is the claim stated? | A stable name, edition, theorem number and passage. |
| What is given? | Objects, domains, parameters, hypotheses and conventions. Include implicit assumptions. |
| What must be shown? | The full conclusion in words and symbols. Specify the equations each witness satisfies and the order of the quantifiers. |
| What is the Lean statement? | The proposed or checked type, its name, imports and instances. Mark which parts Lean has read. |
| What does the proof use? | Lemmas, external assumptions and the first step that remains open. List module imports separately. |
| What can change the answer? | Boundary or endpoint cases, dimension, signs, normalization and the dependence of constants. |
| What relies on this theorem? | Later results that use it and the particular facts they need. |
| What have we checked? | Source revision and evidence for the [relevant checks](proof-status-and-dependencies.md). |

## Example of an incomplete card

**Claim.** Given a nonempty compact Riemannian manifold without boundary, a smooth real function attains a maximum.

**Proposed conclusion.** There is a point of the manifold at which the function is at least as large as at every other point. A real upper bound alone would omit the maximizing point.

**Proof plan.** Smoothness implies continuity. The continuous image of a compact nonempty space in the real line is compact and nonempty, so it has a greatest element. By membership in the image, that value is attained.

**Generality.** The proof only needs a continuous function on a nonempty compact topological space. Look for that statement before introducing the special case.

**Open check.** The exact library declaration and Lean type still need to be identified in the selected checkout. This card gives an ordinary mathematical proof.
