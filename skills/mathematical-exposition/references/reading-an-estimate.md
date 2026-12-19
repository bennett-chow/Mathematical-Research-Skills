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
