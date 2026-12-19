# Checking a family of Lean statements

Read the main statements before beginning a long proof. Repeat the relevant tests when a hypothesis, domain or conclusion changes.

## Are we supplying something we meant to construct?

Expand each structure and typeclass that carries mathematical data. If the theorem promises to construct a flow, find the existence assertion and the equation for its initial value. Supplying that very flow as an input changes the assertion. Distinguish hypotheses needed for a particular proof from those of the intended theorem.

Read the quantifiers in order. In $\forall x\,\exists y$, the choice of $y$ may use $x$. In $\exists y\,\forall x$ one choice must work for every $x$. For a derivative bound, ask whether the constant depends on the point, time, derivative order or dimension.

## Does the type rule out unintended solutions?

Try zero, the identity, an empty set and a constant witness. An easy witness is fine if it answers the original question. Check the conditions together too. Each may have a solution even when no single witness satisfies all of them.

## Have we kept the strength of the result?

- A sum may vanish by cancellation. Check before asserting that each summand vanishes.
- A bound on an integral and a pointwise bound are different assertions. Identify the estimate the next argument actually uses.
- Separate continuity alone does not give joint continuity. Identify which variables move together.
- An evolution on a closed time interval gives access to only one side at each endpoint. State any extension used to take a two-sided derivative.
- A section can be smooth while its coordinate formulas jump when the chosen chart changes abruptly. Check the transition maps or state the result intrinsically.
- Test scaling, signs, units, zero values and low-dimensional cases.

## What is the evidence?

Try applying each lemma to the intended goal before building further results on it. Inspect its type, its proof and the transitive axioms separately. An unfinished supporting lemma leaves the application conditional.

A numerical observation may suggest a counterexample. Verify the decisive inequality or calculation rigorously. When a proposed route fails, say exactly which assertion failed and which other parts remain valid.
