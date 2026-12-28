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

### Does a lower bound proportional to the radius persist?

For $r>0$ let $V(r)=\int_{-r}^r w(x)\,dx$ be the mass of the ball $(-r,r)$ for a continuous nonnegative density $w$ on the real line. If $V(1)\ge 4$, must $V(r)\ge 4r$ for $0<r<1$?

- For $w(x)=2$ we have $V(r)=4r$ at every radius.
- For $w(x)=1+3x^2$ we have $V(r)=[x+x^3]_{-r}^r=2r+2r^3$. Again $V(1)=4$, but $V(1/2)=1+1/4=5/4<2$.

**Which estimate would suffice?** For $0<r<R$, inclusion gives $V(r)\le V(R)$. Suppose $V(R)\ge KR$ for a constant $K$. To obtain $V(r)\ge Kr$, it suffices to know that $V(R)/R\le V(r)/r$. Multiplying by $rR>0$ gives the last inequality in

$$
(Kr)R=(KR)r\le V(R)r\le V(r)R.
$$

Divide by $R>0$ to get $Kr\le V(r)$. For the second density, the needed comparison fails because $V(r)/r=2+2r^2$ increases with $r$.

**What did Lean check?** Save this block as `Radius.lean` and run `lean Radius.lean`. It uses only Lean’s core library and was checked with Lean 4.29.0 and 4.33.1.

```lean
theorem transferBound (V : Rat → Rat) (r R K : Rat)
    (hr : 0 ≤ r) (hR : 0 < R)
    (large : K * R ≤ V R) (compare : V R * r ≤ V r * R) :
    K * r ≤ V r := by
  apply Rat.le_of_mul_le_mul_right _ hR
  calc
    K * r * R = K * R * r := by
      rw [Rat.mul_assoc, Rat.mul_comm r R, ← Rat.mul_assoc]
    _ ≤ V R * r := Rat.mul_le_mul_of_nonneg_right large hr
    _ ≤ V r * R := compare

def mass (r : Rat) := 2 * r + 2 * r * r * r

theorem massAtTwoRadii : 4 * 1 ≤ mass 1 ∧ mass (1 / 2) < 4 * (1 / 2) := by
  decide +kernel
```

For rational inputs, `transferBound` assumes the lower bound `large` and the comparison `compare`. The only restrictions on the radii needed for the algebra are $r\ge 0$ and $R>0$. The theorem `massAtTwoRadii` checks the two values against the proposed bound using the polynomial formula. The integral was evaluated on paper. In a geometric application, find the proof of `compare` for the actual measure and normalization before using the bound at the smaller radius.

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
