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

## The derivative at the initial time

Suppose the only data are $u(t)=t$ for $0\le t\le 1$. Which derivative can we recover at $t=0$?

Extend $u$ to the real line in any way. For $0<h\le 1$,

$$
\frac{u(h)-u(0)}{h}=\frac{h-0}{h}=1.
$$

Thus every extension has right derivative $1$ at zero.

Now compare the extensions $f(t)=t$ and $g(t)=|t|$. For $h<0$, the quotient for $f$ is still $1$, but the quotient for $g$ is $(-h)/h=-1$. Thus $f$ has derivative $1$ at zero, while $g$ has no two-sided derivative there.

What changes at the interior point $t=1/2$? For $0<|h|<1/2$, both $1/2$ and $1/2+h$ lie in the interval. The difference quotient is $1$ for every extension, even one that fails to be differentiable at zero.

**Proposed Lean statements.** Let `u : ℝ → ℝ` represent any extension of the data and let `I` denote `Set.Icc (0 : ℝ) 1`. The following expressions use [Mathlib’s derivative predicates](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Analysis/Calculus/Deriv/Basic.html#HasDerivWithinAt).

| Proposed conclusion | What the interval data give |
| --- | --- |
| `HasDerivWithinAt u 1 I 0` | Yes. Only increments within the interval enter the limit. |
| `HasDerivAt u 1 0` | No. The extension $g$ is a counterexample. |
| `HasDerivAt u 1 (1 / 2)` | Yes. The data determine the function on a neighborhood of this point. |

If a later lemma needs a two-sided derivative at the initial time, record the missing hypothesis or look for a version using the right derivative. The calculations above are ordinary proofs. Check the proposed expressions in the target Lean project.

## Example of an incomplete card

**Claim.** Given a nonempty compact Riemannian manifold without boundary, a smooth real function attains a maximum.

**Proposed conclusion.** There is a point of the manifold at which the function is at least as large as at every other point. A real upper bound alone would omit the maximizing point.

**Proof plan.** Smoothness implies continuity. The continuous image of a compact nonempty space in the real line is compact and nonempty, so it has a greatest element. By membership in the image, that value is attained.

**Generality.** The proof only needs a continuous function on a nonempty compact topological space. Look for that statement before introducing the special case.

**Open check.** The exact library declaration and Lean type still need to be identified in the selected checkout. This card gives an ordinary mathematical proof.
