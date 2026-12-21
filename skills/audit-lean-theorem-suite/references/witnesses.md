# What does an existence theorem give us?

A witness for $\exists x,\ P(x)$ is a particular $x$ satisfying $P$. If the intended theorem singles out a construction, look for the equation that relates the witness to the original data.

## Which map is fixed?

Let $i:A\to X$ and $j:A\to Y$ be **given** maps. Suppose the theorem asks for a bijection $e:X\to Y$ with $e\circ i=j$.

What if a formal statement lets the proof choose $j$ along with $e$? For any bijection $e$, take $j=e\circ i$. The equation now holds by definition. It tells us nothing about the prescribed map $j$.

Take $A=X=Y=\{0,1\}$, let $i$ be the identity and let $j$ be constant. Then $e\circ i=e$ cannot be constant for a bijection $e$. The weakened assertion holds, while the intended one fails in this example.

Check where Lean introduces $i$ and $j$ and which maps occur in the final equation. An equation established inside the proof is useful in a later theorem only if one can recover it from the stated conclusion and available definitions.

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

## What else can go wrong?

- Try a zero function, a constant sequence, an empty set or an identity map. Does the result become automatic because a needed condition disappeared?
- Read the quantifiers out loud. Does each point have a neighborhood, or does one neighborhood have to work for every point?
- Expand the hypotheses of an existence claim. Does one input already contain the object we were meant to construct?
- If an assumption goes unused, inspect the definitions outside their usual domain. For instance, the expression for division may be defined at zero even though an argument cancelling a factor requires it to be nonzero.
- Check that a later application can recover the required continuity, smoothness or inverse law from the public statement. Try writing that application using only the intended imports.

An unexpected witness is a reason to compare the two statements. If the original assertion genuinely allows it, a simple witness may be the best proof.
