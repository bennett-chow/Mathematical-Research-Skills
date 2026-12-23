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

## What survives when we add the equations?

Two rooms in a row have a shared doorway and one outside door at each end. Suppose the number of people in each room changes only by crossings through these doors. Over one minute, let $u,v,w$ be the net numbers of people crossing the left, middle and right doorways, respectively. Count a crossing to the right as $+1$ and a crossing to the left as $-1$.

Let $a$ and $b$ be the changes in the numbers of people in the left and right rooms. The left room gains $u$ and loses $v$, while the right room gains $v$ and loses $w$, with all counts signed. Thus $a=u-v$ and $b=v-w$. Adding gives

$$
a+b=(u-v)+(v-w)=((u-v)+v)-w=u-w.
$$

The same $v$ appears with opposite signs because each person leaving one room through the shared doorway enters the other. The total at the end of the minute equals the initial total exactly when $u=w$. The total may change in between.

- If $(u,v,w)=(3,1,3)$, the changes are $2$ and $-2$. The total is unchanged even though people cross both outside doors.
- If $(u,v,w)=(3,1,0)$, the changes are $2$ and $1$. Both balance equations hold and the total increases by $3$.

In Lean, keep the formula for the total change as a lemma. The conservation criterion then follows by rewriting the total and applying the criterion for an integer difference to vanish.

```lean
theorem totalChange (a b u v w : Int)
    (left : a = u - v) (right : b = v - w) :
    a + b = u - w := by
  rw [left, right, ← Int.add_sub_assoc, Int.sub_add_cancel]

theorem conservedIff (a b u v w : Int)
    (left : a = u - v) (right : b = v - w) :
    a + b = 0 ↔ u = w := by
  rw [totalChange a b u v w left right, Int.sub_eq_zero]
```

Lean proves the formula and the equivalence assuming the two balance equations. A model of individual crossings still has to supply those equations with the same count at the shared doorway. If two local lemmas use different counts there, prove that they agree before canceling them.

## Does the equality case give a maximum?

Fix a nonnegative integer $n$. Among the integers $k$ from $0$ to $n$, how far can $k$ be from the nearer endpoint? Write $d(k)=\min(k,n-k)$ for this distance. Its maximum is $\lfloor n/2\rfloor$, the greatest integer at most $n/2$.

**Try the review.** A proof gives $2d(k)\le n$ with equality exactly when $2k=n$. Does that settle the maximum for every $n$? Compare $n=6$ and $n=7$.

The two distances add to $n$. Twice the smaller is at most their sum, with equality exactly when the distances agree. This proves the inequality and the equality criterion. For $n=6$, the point $k=3$ gives equality. For $n=7$, the even integer $2d(k)$ cannot equal $7$, so $d(k)\le 3$. Both $d(3)$ and $d(4)$ equal $3$.

To finish for every $n$, put $m=\lfloor n/2\rfloor$. Since $d(k)$ is an integer, the bound gives $d(k)\le m$. Now take $k=m$. The inequality $2m\le n$ gives $n-m\ge m$, so $d(m)=m$.

In Lean, `n / 2` for `n : Nat` already denotes this integer quotient. Use `2 * nearEnd n k = n` to ask about equality before rounding. Save the following block as `Distance.lean` and run `lean Distance.lean`. It uses only Lean’s core library and was checked with Lean 4.29.0 and 4.33.1.

```lean
def nearEnd (n k : Nat) : Nat := min k (n - k)

theorem doubleBound (n k : Nat) (hk : k ≤ n) :
    2 * nearEnd n k ≤ n := by
  unfold nearEnd
  omega

theorem doubleEq (n k : Nat) (hk : k ≤ n) :
    2 * nearEnd n k = n ↔ 2 * k = n := by
  unfold nearEnd
  omega

theorem greatestDistance (n : Nat) :
    (∀ k : Nat, k ≤ n → nearEnd n k ≤ n / 2) ∧
    (∃ k : Nat, k ≤ n ∧ nearEnd n k = n / 2) := by
  constructor
  · intro k hk
    have h := doubleBound n k hk
    omega
  · refine ⟨n / 2, by omega, ?_⟩
    unfold nearEnd
    omega
```

The first half of `greatestDistance` uses `doubleBound`. The second half exhibits a maximizer for every $n$. The separate theorem `doubleEq` characterizes equality in the doubled bound. For odd $n$ that equality is impossible.

## What is the evidence?

Try applying each lemma to the intended goal before building further results on it. Inspect its type, its proof and the transitive axioms separately. An unfinished supporting lemma leaves the application conditional.

A numerical observation may suggest a counterexample. Verify the decisive inequality or calculation rigorously. When a proposed route fails, say exactly which assertion failed and which other parts remain valid.
