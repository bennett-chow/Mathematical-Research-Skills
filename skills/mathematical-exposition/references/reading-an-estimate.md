# What did the estimate prove?

A reader who has followed the algebra may still wonder why we chose that particular estimate. One sentence after the display can answer the question.

## When can we say that two terms cancel?

Suppose a differentiable function $E(t)$ satisfies

$$
E'(t)=-a(t)^2+2a(t)b(t)-b(t)^2
$$

for real functions $a$ and $b$ on an interval. We want to show that $E$ is nonincreasing.

**A tempting shortcut.** “The middle term cancels the other two.”

That would give $E'(t)=0$. At a time when $a=1$ and $b=0$, the right side is $-1$.

**A revision.** Completing the square gives

$$
E'(t)=-\bigl(a(t)-b(t)\bigr)^2\leq 0.
$$

Thus $E$ is nonincreasing by the mean value theorem. Its derivative vanishes precisely at the times when $a(t)=b(t)$.

Here the identity explains both the sign and the equality case. If all we knew were $E'(t)\leq -(a(t)-b(t))^2$, we could still deduce monotonicity. Equality of $a(t)$ and $b(t)$ alone would no longer imply $E'(t)=0$. Take $a=b=0$ and $E(t)=-t$.

## When is an equation linear?

Let $g(t)$ be a prescribed smooth family of Riemannian metrics on a manifold $M$. Write $\Delta_{g(t)}$ for the Laplacian at time $t$ and set

$$
Lw=\partial_t w-\Delta_{g(t)}w
$$

for a smooth function $w$ on space and time. For any real constants $a,b$ and smooth functions $u,v$,

$$
L(au+bv)=aLu+bLv.
$$

The metric varies with time, but **the same metric** is used for $u$, $v$ and $au+bv$. This is why $L$ is linear in $w$. If the metric itself depends on the unknown function, this calculation would need a new justification.

A reader who already knows the linearity of the Laplacian may need only one sentence after an estimate $Lw\leq0$.

> Thus $w$ is a subsolution of the heat equation for the prescribed family of metrics $g(t)$.

Choose the shorter explanation when the reader can reproduce the calculation. Keep the calculation nearby when the dependence on the unknown is the point at issue.

## Where does the exponent end?

A lesson asks for a solution of the heat equation $u_t=u_{xx}$ for real $x$ and $t>0$, with initial value $u(x,0)=\cos x$. The page displays the first formula below, but copying it gives the second. Which one solves the stated problem?

$$
u(x,t)=e^{-t}\cos x,\qquad v(x,t)=e^{-t\cos x}.
$$

Both formulas are valid TeX. Both give $e^{-t}$ at $x=0$. To see whether the cosine belongs in the exponent, take $x=\pi/2$ instead. The initial value must be zero, but $v(\pi/2,0)=e^0=1$.

The first formula gives $u(x,0)=e^0\cos x=\cos x$. Differentiating once in $t$ and twice in $x$ gives

$$
u_t=-e^{-t}\cos x=u_{xx}.
$$

**Would checking the initial value alone suffice?** The function $w(x,t)=e^{-2t}\cos x$ has the same initial value as $u$. Yet $w_t=-2w$ and $w_{xx}=-w$, which differ at $x=0$ for every $t>0$.

When two versions disagree, use the defining equation and the data to decide which to correct. Then read the display again and copy the formula from the revised page. In this example the closing brace in `e^{-t}\cos x` belongs immediately after `t`.

## Which step did Lean check?

A fixed point of a map $f:X\to X$ is a point $a$ with $f(a)=a$. Here is a misleading description of a proof.

> The map $f(x)=x/2$ on $[0,1]$ has exactly one fixed point. Lean verifies this.

The mathematical claim is true. Does the Lean proof below establish existence as well as uniqueness? Remove $0$ from the interval. The same formula still maps $(0,1]$ into itself and still halves every distance. But $x/2=x$ forces $x=0$, so now there is no fixed point.

**A revision.** Put the link at the inference that survives the change of domain.

> On $[0,1]$, the map $f(x)=x/2$ fixes $0$. For distinct $x,y$ we have
> $|f(x)-f(y)|=|x-y|/2<|x-y|$. Under this hypothesis [Lean proves that any two fixed points agree](#any-two-fixed-points-agree). Hence $0$ is the only fixed point.

The opening sentence gives existence. The calculation supplies the strict inequality. Lean proves that this inequality implies there is **at most one** fixed point.

### Any two fixed points agree

Let $f$ map a metric space $X$ into itself. Write $d$ for the distance on $X$ and suppose $f$ strictly decreases the distance between every pair of distinct points. If $a$ and $b$ were distinct fixed points, we would have

$$
d(a,b)=d(f(a),f(b))<d(a,b).
$$

Once we have the strict inequality, the only fact about the order we need is that no value is strictly less than itself. In Lean, $D$ is the type of these values, `irrefl` states this property of $<$, and `shrinks` supplies the strict inequality. The hypotheses `ha` and `hb` say that the two given points are fixed.

```lean
theorem fixedPointsAgree {X D : Type} [LT D] (d : X → X → D) (f : X → X)
    (irrefl : ∀ r : D, ¬ r < r)
    (shrinks : ∀ x y, x ≠ y → d (f x) (f y) < d x y)
    {a b : X} (ha : f a = a) (hb : f b = b) : a = b := by
  apply Classical.byContradiction
  intro h
  have smaller := shrinks a b h
  rw [ha, hb] at smaller
  exact irrefl (d a b) smaller
```

This proof uses only Lean’s core library. We checked it with Lean 4.29.0 and 4.33.1.

## Choosing a time weight

A thin circular wire starts at temperatures between $-1$ and $1$. Can we bound the slope at a positive time using just that information? On the unit circle the initial data $\sin(N\theta)$ have slope $N$ at zero for every positive integer $N$. Thus a bound that needs the initial slope will be of little use.

Fix $T>0$. Let $u$ be a smooth solution of $u_t=u_{\theta\theta}$ on the unit circle for $0\le t\le T$ with $|u(\theta,0)|\le 1$. Write $L=\partial_t-\partial_{\theta}^2$. For a smooth function $v$ the product rule gives

$$
L(v^2)=2vLv-2v_\theta^2.
$$

Both $u$ and $u_\theta$ solve the heat equation. Thus

$$
L(u_\theta^2)=-2u_{\theta\theta}^2,\qquad L(u^2)=-2u_\theta^2.
$$

The [maximum principle](maximum-principle.md#proof-of-the-upper-bound) applied to the first identity bounds the slope by its initial maximum in absolute value. We need to make that initial contribution disappear. Try multiplying $u_\theta^2$ by a function $a(t)$ with $a(0)=0$. This costs us a term $a'(t)u_\theta^2$. The second identity supplies exactly the kind of term we need.

$$
L\big(u^2+a(t)u_\theta^2\big)
=(a'(t)-2)u_\theta^2-2a(t)u_{\theta\theta}^2.
$$

Which nonnegative weight starting at zero cancels the first term?

<details>
<summary>The weight and the resulting bound</summary>

Take $a'=2$, so $a(t)=2t$. The right side is nonpositive. At time zero the expression inside $L$ is just the initial temperature squared. The maximum principle therefore gives

$$
u^2+2t u_\theta^2\le 1,\qquad |u_\theta|\le \frac{1}{\sqrt{2t}}\quad (0<t\le T).
$$

The bound works for every frequency $N$.

</details>

**Try the method again.** On the same circle and time interval, let $E$ and $D$ be smooth nonnegative functions satisfying $LE\le -cD$ and $LD\le 0$ for a constant $c>0$. If initially only $E$ is controlled, what should multiply $D$?

<details>
<summary>Check a proposed weight</summary>

For $a\ge 0$ we have $L(E+a(t)D)\le(a'-c)D$. The choice $a(t)=ct$ gives $E+ctD\le\max_\theta E(\theta,0)$. For $t>0$ we can drop $E$ and divide by $ct$ to bound $D$.

</details>

Compare the [circle experiment](https://ricciflow.org/threetheorems/geometric-analysis/harmonic-functions/slope.html#find) and the [argument on a manifold](https://ricciflow.org/threetheorems/geometric-analysis/harmonic-functions/bernstein.html#proof).
