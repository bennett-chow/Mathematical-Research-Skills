# Lean diagnostic classes

Classify the first causal failure. Later errors often disappear after it is fixed.

## Syntax or command

Symptoms include parser errors, unexpected tokens, malformed attributes, or unsupported command syntax.
Confirm the pinned Lean version and local syntax. Do not import a module to repair a parser error unless
the syntax is genuinely provided by that module.

## Unknown name or import

The declaration may be absent, renamed, unqualified, not exported, or defined under a narrower import.
Search the exact checkout, inspect its signature, and choose the proper stable import. A similarly named
declaration from another revision is not a repair.

## Elaboration and unification

Expose implicit arguments, coercions, expected types, universe levels, and reducible wrappers. Compare
the elaborated goal with the candidate theorem binder by binder. Avoid random type annotations; add only
ones that resolve a demonstrated ambiguity.

### When does subtraction happen?

Let $b$ be the old count and $a$ the new count, both natural numbers. To measure the signed change, convert both counts to integers before subtracting. In Lean this gives `(a : Int) - (b : Int)`. In `((a - b : Nat) : Int)`, subtraction takes place in the natural numbers, where every decrease gives zero. A rise from $2$ to $5$ gives $3$ either way. A fall from $5$ to $2$ gives $-3$ in the first expression and $0$ in the second.

If you try to prove the two expressions equal by `rw [Int.ofNat_sub]`, Lean leaves the goal `b ≤ a`. Why is this hypothesis necessary? The natural number difference remains nonnegative after conversion. If it equals the signed change, then the signed change is nonnegative, so $b\le a$. Conversely, when $b\le a$, the subtraction in the natural numbers gives the full difference.

```lean
example : ((5 - 2 : Nat) : Int) = (5 : Int) - (2 : Int) := by decide
example : ((2 - 5 : Nat) : Int) ≠ (2 : Int) - (5 : Int) := by decide

theorem castDiffIff (a b : Nat) :
    ((a - b : Nat) : Int) = (a : Int) - (b : Int) ↔ b ≤ a := by
  constructor
  · intro h
    have hnonneg : 0 ≤ (a : Int) - (b : Int) := by
      rw [← h]
      exact Int.natCast_nonneg _
    exact Int.ofNat_le.mp (Int.sub_nonneg.mp hnonneg)
  · intro h
    exact Int.ofNat_sub h
```

If the counts can decrease, check which quantity the statement calls for. Keep the natural number subtraction to count only the increase. For a signed change, explain the discrepancy before revising the formula and check each use that relied on nonnegativity.

## Typeclass synthesis

Use a local synthesis probe and inspect competing or missing instances. Determine whether the required
instance should follow from existing ambient data, be passed explicitly, or signals the wrong
representation. Avoid globally installing a one-proof instance.

## Definitional equality, rewriting, or simplification

Determine whether the sides are definitionally equal, propositionally equal, equal after unfolding a
stable definition, or merely equivalent. Use targeted rewriting or conversion. Do not expand large
implementation details into public proofs or add global simp lemmas that can loop or rewrite in both
directions.

## Tactic or automation failure

Inspect the actual remaining goal. Automation failure can mean missing local facts, an unsuitable normal
form, a timeout, or a false statement. Reduce the search space and supply the mathematical step rather
than escalating resource limits blindly.

## Mathematical or API failure

The library may lack a lemma, an application may need stronger hypotheses, or the statement may be false. Test standard models and special cases. If the statement must change, explain why and revisit the proof plan.

## Which results need the new hypotheses?

For natural numbers $a$ and $L$, cutting off $a$ at height $L$ gives $\min(a,L)$. Suppose two values $a,b$ agree after this operation. Can we conclude that $a=b$? At height $4$, both $5$ and $7$ give $4$. The corrected lemma `recoverBelow` gives $a=b$ if $a\le L$ and $b\le L$, since then neither value changes.

Now suppose a later proof used $a=b$ to deduce $\min(a,K)=\min(b,K)$ for $K\le L$. Let `h` denote the hypothesis $\min(a,L)=\min(b,L)$. The line `have eq : a = b := recoverBelow a b L h` fails because `recoverBelow a b L h` still expects two proofs. Lean reports its type as

```text
a ≤ L → b ≤ L → a = b
```

The later result needs neither new bound. Apply $t\mapsto\min(t,K)$ to both sides of `h`. On the left we get

$$
\min(\min(a,L),K)=\min(a,\min(L,K))=\min(a,K)
$$

because $\min(L,K)=K$. The same calculation with $b$ gives the right side. In `lowerCutoff`, `congrArg` applies this operation to both sides and `simpa` performs the two simplifications.

```lean
theorem recoverBelow (a b L : Nat) (h : min a L = min b L)
    (ha : a ≤ L) (hb : b ≤ L) : a = b := by
  rw [Nat.min_eq_left ha, Nat.min_eq_left hb] at h
  exact h

theorem lowerCutoff (a b L K : Nat) (h : min a L = min b L)
    (hK : K ≤ L) : min a K = min b K := by
  have e := congrArg (fun t => min t K) h
  simpa only [Nat.min_assoc, Nat.min_eq_right hK] using e

example : min 5 4 = min 7 4 ∧ min 5 6 ≠ min 7 6 := by decide
```

**What if we raise the cutoff?** For any $K>L$, take $a=L$ and $b=K$. Both give $L$ at the original height, but at height $K$ we get $L$ and $K$. This disproves the general claim for a higher cutoff. The last Lean example checks a particular failure, where the original values $5$ and $7$ give $5$ and $6$ at height $6$.

We reproduced the type mismatch and checked the repaired proofs with Lean 4.29.0 and 4.33.1 using only the core library.

## Performance failure

Locate the expensive elaboration or tactic. Prefer smaller lemmas, narrower simp sets, explicit key
arguments, and better imports. Scope any necessary resource option to the smallest command and remove it
if the final proof no longer needs it.
