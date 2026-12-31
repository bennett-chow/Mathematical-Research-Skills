# What does an existence theorem give us?

A witness for $\exists x,\ P(x)$ is a particular $x$ satisfying $P$. If the intended theorem singles out a construction, look for the equation that relates the witness to the original data.

## Which map is fixed?

Let $i:A\to X$ and $j:A\to Y$ be **given** maps. Suppose the theorem asks for a bijection $e:X\to Y$ with $e\circ i=j$.

What if a formal statement lets the proof choose $j$ along with $e$? For any bijection $e$, take $j=e\circ i$. The equation now holds by definition. It tells us nothing about the prescribed map $j$.

Take $A=X=Y=\{0,1\}$, let $i$ be the identity and let $j$ be constant. Then $e\circ i=e$ cannot be constant for a bijection $e$. The weakened assertion holds, while the intended one fails in this example.

Check where Lean introduces $i$ and $j$ and which maps occur in the final equation. An equation established inside the proof is useful in a later theorem only if one can recover it from the stated conclusion and available definitions.

### Does the failure of one map rule out every map?

On the natural numbers starting at zero, prescribe $i(n)=n+1$ and $j(n)=n+k$, where $k$ is $1$ or $2$. We want a bijection $e$ of the natural numbers with $e\circ i=j$. This fixes $e(n+1)=n+k$ for every $n$ and leaves only $e(0)$ to choose.

Try $e(0)=1$. In both cases the map misses $0$. Have we disproved existence?

- **For $k=1$**, changing $e(0)$ to $0$ gives the identity map. Only the proposed choice failed.
- **For $k=2$**, every positive input has image at least $2$. To be onto, the map would have to take both values $0$ and $1$ at the single input $0$. No choice works.

```lean
theorem noOntoExtension (e : Nat → Nat)
    (agree : ∀ n, e (n + 1) = n + 2) :
    ¬ (∀ y, ∃ x, e x = y) := by
  intro onto
  have small (y : Nat) (hy : y < 2) : e 0 = y := by
    obtain ⟨x, hx⟩ := onto y
    cases x with
    | zero => exact hx
    | succ n =>
      rw [agree n] at hx
      omega
  exact Nat.zero_ne_one ((small 0 (by decide)).symm.trans (small 1 (by decide)))
```

The parameter `e` is arbitrary. For $y<2$, `onto y` gives a preimage $x$ with $e(x)=y$. If $x=n+1$, rewriting with `agree n` gives $n+2=y$, contradicting $y<2$. Thus $x=0$. Applying `small` to $0$ and $1$ gives $0=e(0)=1$. Lean rules out every surjection satisfying the equation for $k=2$ without using injectivity.

## Do the two equations hold at the same point?

Suppose we need a common zero of two functions $f,g \colon \mathbb{R} \to \mathbb{R}$. Write $P(x)$ for $f(x)=0$ and $Q(x)$ for $g(x)=0$. Compare the two Lean statements.

| Lean | What can we conclude? |
| --- | --- |
| `(∃ x, P x) ∧ (∃ x, Q x)` | Each function has a zero. |
| `∃ x, P x ∧ Q x` | Both functions vanish at the same point. |

For $f(x)=x$ and $g(x)=x-1$, the only zeros are $0$ and $1$, respectively. The first statement holds and the second fails. Each `∃` in the first statement introduces its own variable. We could equally well write `(∃ x, P x) ∧ (∃ y, Q y)`.

Now take $g(x)=f(x)^2$. Every zero of $f$ is a zero of $g$ because $0^2=0$. Here is the logical step in Lean.

```lean
example {X : Type} (P Q : X → Prop) (h : ∃ x, P x)
    (step : ∀ x, P x → Q x) : ∃ x, P x ∧ Q x := by
  obtain ⟨x, hx⟩ := h
  exact ⟨x, hx, step x hx⟩
```

The line `step x hx` gives the proof of `Q x` at the very point where `hx` proves `P x`. Lean takes `step` as a hypothesis. In a review, find the argument that supplies `step` or another reason the two conditions hold together. If the application only needs two separate zeros, the first statement suffices.

## Must the witness be positive?

Given a natural number $k$, we want a positive integer $n$ with $2n=k$. In Lean, `Nat` includes zero. Compare the two conclusions.

| Lean | What must the proof supply? |
| --- | --- |
| `∃ n : Nat, 0 < n → 2 * n = k` | A number $n$ and a proof that if $n>0$, then $2n=k$. |
| `∃ n : Nat, 0 < n ∧ 2 * n = k` | A number $n$, a proof that $n>0$ and a proof that $2n=k$. |

**Try a value outside the intended domain.** In the first row choose $n=0$. The premise $0<0$ is false, so the implication holds for every $k$. The second row fails for $k=1$ since $n>0$ gives $2n\ge 2$. Testing only $k=6$ would miss the error since $n=3$ works in both rows.

Save this block as `Positive.lean` and run `lean Positive.lean`. It uses only Lean’s core library and was checked with Lean 4.29.0 and 4.33.1.

```lean
theorem conditionalDouble (k : Nat) :
    ∃ n : Nat, 0 < n → 2 * n = k :=
  ⟨0, fun h => (Nat.lt_irrefl 0 h).elim⟩

theorem noPositiveHalfOfOne :
    ¬ (∃ n : Nat, 0 < n ∧ 2 * n = 1) := by
  rintro ⟨n, hn, eq⟩
  omega

theorem positiveHalfOfSix :
    ∃ n : Nat, 0 < n ∧ 2 * n = 6 :=
  ⟨3, by decide, rfl⟩
```

Add `#print axioms conditionalDouble` below the proof. Lean reports no axioms. In `fun h => ...`, the proof assumes $0<0$ temporarily to prove the implication. The term `Nat.lt_irrefl 0 h` yields a contradiction, from which `.elim` gives the equation. No proof of $0<0$ is supplied.

**When is the arrow appropriate?** To prove `∀ n : Nat, 0 < n → 2 ≤ 2 * n`, we may assume the given $n$ is positive. Then $n\ge 1$, so $2n\ge 2$. When we choose a positive witness ourselves, we must prove its positivity.

## Does the proof still cover the revised statement?

Suppose the first version of a theorem says that a map $f\colon X\to X$ with a left inverse is injective. A left inverse is a map $g\colon X\to X$ with $g(f(x))=x$ for every $x$. If $f(a)=f(b)$, applying $g$ gives

$$
a=g(f(a))=g(f(b))=b.
$$

Here is the full implication in Lean. The line `congrArg g h` applies $g$ to both sides of the equality `h`.

```lean
theorem injectiveOfLeftInverse {X : Type} (f g : X → X)
    (left : ∀ x, g (f x) = x) (a b : X) (h : f a = f b) : a = b := by
  calc
    a = g (f a) := (left a).symm
    _ = g (f b) := congrArg g h
    _ = b := left b
```

Suppose the next version says that **if $X$ is finite**, a map $f\colon X\to X$ with a left inverse is **bijective**. The same Lean proof still compiles. Which part of the new result does it establish?

A short note beside the theorem can answer that question.

> The Lean proof above establishes injectivity for any $X$. Surjectivity follows by counting. If $X$ has $n$ elements, their images are $n$ distinct elements of $X$, so every element occurs.

**Where does finiteness enter?** On the natural numbers starting at zero, take $f(n)=n+1$ and $g(n)=\max(n-1,0)$. Then $g(f(n))=n$, but $0$ has no preimage under $f$. This rules out deriving surjectivity from the original hypotheses alone. The revised theorem uses finiteness precisely in the counting argument.

When a claim changes, compare the current hypotheses and conclusion with the declaration again. A dated copy of the first statement documents the injectivity claim. To cite the bijectivity claim, find a version that includes both finiteness and the new conclusion.

We checked the proof of `injectiveOfLeftInverse` with Lean 4.29.0 and 4.33.1 using only the core library.

## Can any function meet the hypothesis?

A function $f\colon\mathbb N\to\mathbb N$ is **strictly increasing** if $m<n$ implies $f(m)<f(n)$. Here $\mathbb N$ includes zero. We want to prove that $f$ is injective, meaning that $f(m)=f(n)$ implies $m=n$.

Suppose the Lean proof compiles with the hypothesis `h : ∀ m n, m ≤ n → f m < f n`. Can we apply the theorem to the identity function?

Set $m=n=0$. The premise $0\le 0$ holds, so `h` gives $f(0)<f(0)$. No function satisfies this hypothesis. An implication with this hypothesis is true even if we replace its conclusion by `False`.

**Which inequality should change?**

| Hypothesis for all natural numbers $m,n$ | What happens? |
| --- | --- |
| $m\le n\implies f(m)<f(n)$ | The case $m=n$ gives a contradiction. |
| $m<n\implies f(m)<f(n)$ | This is strict increase. The identity function satisfies it. |
| $m\le n\implies f(m)\le f(n)$ | A constant function satisfies this but takes the same value at $0$ and $1$. |

For the middle row, suppose $f(m)=f(n)$. If $m<n$, strict increase gives $f(m)<f(n)$, contradicting equality. If $n<m$, we get $f(n)<f(m)$ instead. This leaves $m=n$.

The first Lean proof uses `Nat.le_refl 0` to supply $0\le 0$. The second proves injectivity under strict increase. `Nat.lt_trichotomy` gives the three cases above, and `Nat.ne_of_lt` turns a strict inequality into a proof that the two values differ. The last proof takes $f$ identically zero.

```lean
theorem impossiblePremise (f : Nat → Nat)
    (h : ∀ m n, m ≤ n → f m < f n) : False :=
  Nat.lt_irrefl (f 0) (h 0 0 (Nat.le_refl 0))

theorem injectiveOfStrictIncrease (f : Nat → Nat)
    (h : ∀ m n, m < n → f m < f n)
    {m n : Nat} (same : f m = f n) : m = n := by
  rcases Nat.lt_trichotomy m n with lt | eq | gt
  · exact (Nat.ne_of_lt (h m n lt) same).elim
  · exact eq
  · exact (Nat.ne_of_lt (h n m gt) same.symm).elim

theorem nondecreasingWithEqualValues :
    ∃ f : Nat → Nat, (∀ m n, m ≤ n → f m ≤ f n) ∧ f 0 = f 1 :=
  ⟨fun _ => 0, fun _ _ _ => Nat.le_refl 0, rfl⟩
```

All three proofs use only Lean’s core library. We checked them with Lean 4.29.0 and 4.33.1. Each axiom report is empty. In `impossiblePremise`, the contradiction comes from the argument `h` supplied by the caller.

**If the hypotheses look inconsistent**, try to derive `False` from them alone in a scratch file. Leave out any negation of the goal introduced for a proof by contradiction. A failed attempt leaves the question open. A single example satisfying all the hypotheses settles it. Check separately that the intended application supplies those hypotheses.

## What else can go wrong?

- Try a zero function, a constant sequence, an empty set or an identity map. Does the result become automatic because a needed condition disappeared?
- Read the quantifiers out loud. Does each point have a neighborhood, or does one neighborhood have to work for every point?
- Expand the hypotheses of an existence claim. Does one input already contain the object we were meant to construct?
- If an assumption goes unused, inspect the definitions outside their usual domain. For instance, the expression for division may be defined at zero even though an argument cancelling a factor requires it to be nonzero.
- Check that a later application can recover the required continuity, smoothness or inverse law from the public statement. Try writing that application using only the intended imports.

An unexpected witness is a reason to compare the two statements. If the original assertion genuinely allows it, a simple witness may be the best proof.
