# Checking a geometric theorem

Use these questions when proposing a statement and when its hypotheses, domain or conclusion change.

## Binders and dependencies

- If a hypothesis already supplies the conclusion, check whether the theorem still makes the intended assertion.
- Data that mathematics should construct must not become an unconstrained caller input.
- Check quantifier order, especially point-dependent versus uniform witnesses.
- Remove unused assumptions and typeclasses unless they are semantically part of the theorem.
- Check whether the choice of chart, cutoff or subsequence is needed in the statement or only in the proof.
- Classify every binder as primary input, stable public dependency, derived fact, or proof scaffolding.

## Witnesses and non-vacuity

- State the equation that relates each constructed object to the input data.
- Try identity, constant, zero, empty, arbitrary, and projection witnesses.
- For relative or inverse structures, constrain both canonical sides and expose required commuting laws.
- Inspect the final constructor or existential package: facts proved privately vanish if absent from the
  public type.

Audit compatibility conditions jointly: individually satisfiable conjuncts may together require an impossible witness. Distinguish a summed or whole-object cancellation from stronger componentwise assertions.

## Strength and domains

- Do not replace integrated by pointwise, joint by separate, or non-strict by strict claims.
- Check whether constants are pointwise, local-uniform, global-uniform, order-dependent, or dimensional.
- Check signs, units, scaling, zero cases, and low-dimensional cases.
- Keep conclusion domains inside domains controlled by the hypotheses.
- One-sided time intervals do not give two-sided endpoint derivatives.
- Separate continuity is not joint continuity; pointwise estimates are not automatically uniform.
- Finite regularity does not imply all-order regularity without a smoothing theorem.

## Natural API

- Use canonical existing objects unless a wrapper supplies genuine stable structure.
- Bundle continuity, smoothness, embeddings, equivalences, or maps when later proofs need their laws.
- Put a reusable fact at its lowest natural mathematical layer, not merely its first use site.
- Keep one-proof helpers private.
- Ensure words such as `global`, `uniform`, `canonical`, `relative`, `embedding`, and `diffeomorph` are
  witnessed by the type.
- State a useful construction separately and derive the classical theorem as a corollary.

## Geometry-specific checks

- Do not treat raw coordinates in a moving chart as an intrinsic field.
- Make metric, connection, measure, and time dependence explicit.
- Distinguish geodesic, unit-speed, and minimizing hypotheses.
- State cut-locus, exceptional-set, endpoint, boundary, and completeness conditions.
- Do not cross topological, PL, smooth, and Riemannian categories without a named bridge.

## Which matrix are we tracing?

Let $H$ be the Hessian of a smooth function $u$ at a point of a Riemannian manifold with metric $g$. Use the convention $\Delta u=\operatorname{tr}_g H$. In a basis $(v_i)$, write $B_{ij}=H(v_i,v_j)$ and $G_{ij}=g(v_i,v_j)$. Define the linear map $A$ by $g(v,Aw)=H(v,w)$. If $M$ is its matrix, then $Av_j=\sum_k M_{kj}v_k$. Substitution gives

$$
B_{ij}=g(v_i,Av_j)=\sum_k G_{ik}M_{kj},
\qquad M=G^{-1}B.
$$

Thus $\Delta u=\operatorname{tr} A=\operatorname{tr}(G^{-1}B)$. In an orthonormal basis $G$ is the identity, so summing the diagonal of $B$ gives the Laplacian.

**Change the basis and keep the metric fixed.** On the Euclidean plane take $u(x,y)=x^2/2-y^2$ at the origin. In the standard basis $(e_1,e_2)$ the second derivatives give $B=\operatorname{diag}(1,-2)$, so $\Delta u=-1$. In the basis $(2e_1,e_2)$, bilinearity multiplies the first diagonal entries of $B$ and $G$ by four. Now $B=\operatorname{diag}(4,-2)$ and $G=\operatorname{diag}(4,1)$. Omitting the inverse metric reverses the sign.

$$
\operatorname{tr} B=4-2=2,
\qquad
\operatorname{tr}(G^{-1}B)=\tfrac14\cdot 4-2=-1.
$$

**Why might a test at a maximum miss the error?** At an interior maximum, $H(v,v)\leq 0$ for every vector $v$, so the diagonal sum is nonpositive in every basis. Taking an orthonormal basis gives $\Delta u\leq 0$. For $u(x,y)=-x^2/2-y^2$ at the origin, the same rescaled basis gives $-4-2=-6$ for the diagonal sum and $-1-2=-3$ for the Laplacian.

Before applying a matrix trace lemma in Lean, check which matrix the declaration uses. If it sums the diagonal of $B$, supply the orthonormality proof or justify that sum separately. If it takes the trace of $A$, the inverse metric has already entered the calculation. Record where the proof identifies that trace with $\Delta u$.

## Is the point fixed or the label?

At time $s$, a mark with label $a$ lies at the point $x=a+s$ on the real line. Let $u(s,x)$ be a smooth real function on $\mathbb R^2$ with time variable $s$ and position $x$. In terms of the labels, its value is $v(s,a)=u(s,a+s)$. Which function of time should we differentiate to find $\partial_s u(t,x)$ at time $t$ and fixed position $x$?

The label of $x$ at time $t$ is $x-t$. Keeping that label gives the right value at $t$, but at time $t+h$ we get

$$
v(t+h,x-t)=u(t+h,x+h).
$$

To keep the point fixed, change the label with time. Since $(x-s)+s=x$, we have $v(s,x-s)=u(s,x)$. The chain rule at $s=t$ gives

$$
\partial_s u(t,x)
=\partial_s v(t,x-t)-\partial_a v(t,x-t).
$$

The minus sign comes from the derivative of $x-s$.

- For $u(s,x)=x$, we have $v(s,a)=a+s$. At a fixed label the derivative is $1$. At a fixed point it is $1-1=0$.
- For $u(s,x)=x-s$, we have $v(s,a)=a$. At a fixed label the derivative is $0$. At a fixed point it is $0-1=-1$.

**In Lean, compare the functions before differentiating.** Write `label s` for the label of the fixed point at time `s`. Compare `fun s => v s (label s)` with `fun s => v s (label t)`. Both give `v t (label t)` at `t`, yet their derivatives differ in both examples. To transfer a derivative from one function to another, equality on a neighborhood of `t` suffices. The difference quotients then agree for all sufficiently small nonzero increments.

Let `T`, `X`, `A` and `Y` be the types of times, positions, labels and values. The value `p s b` is the position of label `b` at time `s`, and `inLabels u p` plays the role of `v`. The hypothesis `h` says that the chosen labels track the same point `x`.

```lean
def inLabels {T X A Y : Type} (u : T → X → Y) (p : T → A → X)
    (s : T) (b : A) : Y :=
  u s (p s b)

theorem inLabelsAtFixedPosition {T X A Y : Type} (u : T → X → Y) (p : T → A → X)
    (x : X) (label : T → A) (h : ∀ s, p s (label s) = x) :
    (fun s => inLabels u p s (label s)) = (fun s => u s x) := by
  funext s
  unfold inLabels
  rw [h s]
```

The step `funext s` reduces equality of functions to equality at an arbitrary time `s`. After expanding `inLabels`, the proof replaces `p s (label s)` by `x` using `h s`.

For the translation, `h` is the identity $(x-s)+s=x$. Given this hypothesis, the lemma identifies $s\mapsto v(s,x-s)$ with $s\mapsto u(s,x)$. Differentiability and the chain rule are separate steps. We tested the lemma with the core library of Lean 4.29.0 and 4.33.1.

## Does the upper bound hold at the final time?

At a fixed spatial point, let $u(t)$ be a real quantity defined for $t\in[0,T]$, with $T>0$. Suppose $u(t)\le K$ for a constant $K$ and all $0\le t<T$. To conclude $u(T)\le K$, it suffices that $u$ be **lower semicontinuous from the left** at $T$. This means that for each $b<u(T)$ there is an $a<T$ such that $u(t)>b$ whenever $0\le t<T$ and $a<t$.

**Proof.** If $K<u(T)$, take $b=K$. Since $0<T$ and $a<T$, we can choose a time

$$
t=\frac{\max(0,a)+T}{2},\qquad \max(0,a)<t<T.
$$

Then $u(t)>K$ by lower semicontinuity and $u(t)\le K$ by the earlier bound.

**Check the direction and the endpoint.**

- Upper semicontinuity from the left says that for every $b>u(T)$ the earlier values sufficiently near $T$ are below $b$. Take $u(t)=0$ for $t<1$ and $u(1)=1$. This condition holds, yet the upper bound $0$ fails at $1$.
- A strict inequality can become equality even for a continuous function. On $[0,1]$ take $u(t)=t$. Then $u(t)<1$ before time $1$ and $u(1)=1$.
- If $T=0$, there is no earlier time to test. For $u(0)=1$ and $K=0$, the bound holds on the empty interval $[0,0)$ but fails at $0$.

**In Lean, find the earlier time.** Save this block as `Endpoint.lean` and run `lean Endpoint.lean`. It uses only Lean’s core library and was checked with Lean 4.29.0 and 4.33.1.

```lean
theorem boundAtEnd (u : Rat → Rat) (T K : Rat) (pos : 0 < T)
    (before : ∀ t, 0 ≤ t → t < T → u t ≤ K)
    (lower : ∀ b, b < u T → ∃ a, a < T ∧
      ∀ t, 0 ≤ t → a < t → t < T → b < u t) :
    u T ≤ K := by
  apply Classical.byContradiction
  intro bad
  obtain ⟨a, ha, near⟩ := lower K (by grind)
  let t := (max 0 a + T) / 2
  obtain ⟨h0, hat, ht⟩ : 0 ≤ t ∧ a < t ∧ t < T := by
    unfold t
    grind
  have small := before t h0 ht
  have big := near t h0 hat ht
  grind
```

The hypothesis `lower` supplies `a` and the estimate `near`. The proof uses `pos` and `ha` to place the midpoint in the required interval, then applies `before` and `near` at that same time. Lean checks the implication for rational times and values. For Ricci flow, look for the real version and a proof of lower semicontinuity for the quantity being bounded.

## Evidence limits

A theorem name, source hit, numerical example, compiled parent, or clean axiom list cannot by itself
establish the intended statement. Attempt the proof and compare the exact elaborated type to the approved
mathematics.
