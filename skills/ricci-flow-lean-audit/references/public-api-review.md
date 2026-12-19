# Can the next proof use this theorem?

A public declaration is a definition or theorem other files can use. Together these declarations form the public interface of a library, often called its API. Test a declaration by trying to use it in a short proof outside the file where it was introduced. For a full review, see the [verification checklist](acceptance-gate.md).

## Recover the intended object

Suppose $i:A\to X$ and $j:A\to Y$ are the given inclusions of a common subspace. A homeomorphism $h:X\to Y$ respecting the inclusions must satisfy $h\circ i=j$. If a structure lets the proof choose its own target map, the choice $h\circ i$ makes the equation automatic. Check that the result actually refers to the given $j$.

Try the same test for the flow with given initial metric, the chart centered at a prescribed point and the restriction of a map to the boundary. Look for the equation, parameter or membership condition that links the output to the data. Check that a later proof can use that relation.

## Test the assumptions

Identify the mathematical role of each parameter. Can the proof derive a continuity or regularity hypothesis from earlier inputs? If so, state that implication explicitly. Check whether an ostensibly free parameter is determined by a convention. When Lean defines an operation outside the customary mathematical domain, check the value there before dropping a positivity or membership assumption.

## Can both estimates use the same radius?

Consider two balls with the same center and radii $r_1,r_2>0$. Suppose we have one estimate on the first ball and another on the second. A later proof uses both at $r=\min(r_1,r_2)$. Check each estimate at the smaller radius.

For example, an upper bound on a function throughout a ball persists on a smaller ball by inclusion. A lower bound on the volume of the ball need not persist with the same constant. On the real line $B(0,1)=(-1,1)$ has length $2$, while $B(0,1/2)=(-1/2,1/2)$ has length $1$. The lower bound $2$ fails on the smaller ball.

Look for a conclusion valid at every sufficiently small radius, or a lemma that gives the required estimate after shrinking. Record any change in the constant before using the two estimates together.

## Check maps together

List the inclusions, projections, restrictions, identifications and inverses that appear in the proof. Write the two composites in each required commutative diagram. Verify the equality, including on boundaries and in degenerate dimensions. Check the direction of each inverse law.

Look for an existing representation in the project or Mathlib. If extra structure is needed, identify the additional laws and how to recover the original object. Mark a rewriting rule for automatic simplification only when it consistently simplifies the intended expressions and avoids loops.

## Separate a construction from its application

A construction may give a vector field, its flow and a formula showing how the flow transports sublevel sets. The classical application may only assert that two sublevel sets are diffeomorphic. Give the construction its own statement if other proofs use it, and derive the shorter assertion as a corollary. A proof that only needs the diffeomorphism should be able to use it directly.

## Choose names by reading the statements

- For `compactSupport`, locate the assertion about the support itself.
- For `global`, identify the domain covered. For `uniform`, identify the parameters over which one bound works.
- For `embedding`, `homeomorph` or `diffeomorph`, check the corresponding laws.
- For `canonical`, ask which choices remain and whether the answer depends on them.

Read the type without the file name. A general theorem on integral curves may belong with ordinary differential equations even if it first arose in a geometric application. Keep a rearrangement used by only one proof local unless it states a useful fact in its own right.

## After a correction

Return to the example that exposed the defect. Recheck it against the final declaration, including any renamed versions and the results that use it. Explain which uses are affected and why.
